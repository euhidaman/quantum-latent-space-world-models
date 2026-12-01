"""Anchored Gaussian RKHS readout; pure CPU, no asset discovery."""
import hashlib
from pathlib import Path
import torch


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def kernel(x, y, ell):
    return torch.exp(-(x[:, None] - y[None]).square().sum(-1) / (2 * ell**2))


def difference_kernel(q, initial, target_centers, initial_centers, ell):
    # This grouping makes the initial-state control exactly zero.
    return ((kernel(q, target_centers, ell) - kernel(initial, target_centers, ell))
            - (kernel(q, initial_centers, ell) - kernel(initial, initial_centers, ell)))


def frame_table(data, indices):
    frames = {}
    for i in indices:
        row = data['rows'][i]
        records = [(row['start'], data['inputs']['initial_proprio'][i],
                    data['inputs']['initial_features'][i])]
        records += [(row['start'] + 5 * (h + 1), data['targets']['proprio'][i, h],
                     data['targets']['features'][i, h]) for h in range(3)]
        for time, state, feature in records:
            key = (row['episode'], time)
            if key in frames:
                assert torch.equal(frames[key][0], state)
                assert torch.equal(frames[key][1], feature)
            else:
                frames[key] = (state, feature)
    keys = sorted(frames)
    return keys, torch.stack([frames[k][0] for k in keys]).double(), frames


def fit(data, indices, regularization):
    keys, states, frames = frame_table(data, indices)
    distances = (states[:, None] - states[None]).square().sum(-1).sqrt()
    positive = distances.masked_fill(distances == 0, float('inf')).min(1).values
    assert torch.isfinite(positive).all() and (positive > 0).all()
    ell = positive.median()
    assert torch.isfinite(ell) and ell > 0
    initial = data['inputs']['initial_proprio'][indices].double().repeat_interleave(3, 0)
    target = data['targets']['proprio'][indices].double().reshape(-1, 2)
    delta = (data['targets']['features'][indices].double()
             - data['inputs']['initial_features'][indices, None].double()).flatten(0, 1).flatten(1)
    gram = difference_kernel(target, initial, target, initial, ell)
    symmetry = float((gram - gram.T).abs().max())
    assert symmetry < 1e-12
    gram = (gram + gram.T) / 2
    eig = torch.linalg.eigvalsh(gram)
    assert float(eig.min()) >= -1e-8
    system = gram + regularization * torch.eye(len(gram), dtype=torch.float64)
    alpha = torch.cholesky_solve(delta, torch.linalg.cholesky(system))
    residual = float(torch.linalg.vector_norm(system @ alpha - delta) / torch.linalg.vector_norm(delta))
    assert residual <= 1e-10 and torch.isfinite(alpha).all()
    groups = {}
    for key, state in zip(keys, states):
        groups.setdefault(tuple(state.tolist()), []).append(key)
    duplicate_groups = []
    for group in groups.values():
        if len(group) > 1:
            values = torch.stack([frames[k][1] for k in group]).double()
            variance = (values - values.mean(0)).square().mean()
            duplicate_groups.append({'frame_ids': group, 'feature_variance': float(variance)})
    metadata = {'frame_ids': keys, 'frame_count': len(keys), 'pairs': len(target),
                'bandwidth': float(ell), 'lambda': regularization,
                'gram_min_eigenvalue': float(eig.min()), 'gram_max_eigenvalue': float(eig.max()),
                'gram_numerical_rank': int(torch.linalg.matrix_rank(gram)),
                'system_condition': float((eig.max() + regularization) / (eig.min() + regularization)),
                'symmetry_max_error': symmetry, 'relative_solve_residual': residual,
                'duplicate_state_groups': duplicate_groups,
                'positive_nearest_distances': positive.tolist()}
    model = {'initial_centers': initial, 'target_centers': target, 'ell': ell,
             'alpha': alpha, 'frame_states': states, 'gram': gram,
             'training_indices': indices, 'metadata': metadata}
    return model


def render(model, initial_features, initial_states, query_states, dtype=torch.float64):
    pieces = []
    # Fixed three-window GEMMs keep batch-dependent BLAS choices identical
    # for full48-row and development12-row queries.
    for offset in range(0, len(query_states), 3):
        queries = query_states[offset:offset + 3]
        b, horizon, _ = queries.shape
        initial = initial_states[offset:offset + 3].to(dtype).repeat_interleave(horizon, 0)
        q = queries.to(dtype).reshape(-1, 2)
        matrix = difference_kernel(q, initial, model['target_centers'].to(dtype),
                                   model['initial_centers'].to(dtype), model['ell'].to(dtype))
        prediction = (initial_features[offset:offset + 3].to(dtype)[:, None]
                      + (matrix @ model['alpha'].to(dtype)).reshape(b, horizon, 256, 384))
        assert torch.isfinite(prediction).all()
        pieces.append(prediction)
    return torch.cat(pieces)


def coverage(model, queries):
    distances = (queries.double().reshape(-1, 2)[:, None]
                 - model['frame_states'][None]).square().sum(-1).sqrt().min(1).values
    return distances.reshape(queries.shape[:-1]).tolist()


def synthetic_checks():
    points = torch.tensor([[0., 0.], [1., 0.], [0., 1.], [1., 1.]], dtype=torch.float64)
    a, b = points[:3], points[1:]
    ell = torch.tensor(.7, dtype=torch.float64)
    gram = difference_kernel(b, a, b, a, ell)
    full = kernel(points, points, ell)
    incidence = torch.zeros(3, 4, dtype=torch.float64)
    for i in range(3):
        incidence[i, i] = -1
        incidence[i, i + 1] = 1
    torch.testing.assert_close(gram, incidence @ full @ incidence.T, atol=1e-12, rtol=1e-12)
    assert torch.linalg.eigvalsh(gram).min() >= -1e-12
    assert torch.equal(difference_kernel(a, a, b, a, ell), torch.zeros(3, 3, dtype=torch.float64))
    return {'difference_gram_identity': True, 'psd': True, 'initial_query_exact_zero': True}
