"""Independent NumPy data, rendering, regression and metric definitions."""
import numpy as np
import scipy.linalg


def generate():
    rows, positions, actions = [], [], []
    for split, seeds, count in (
        (0, (11021, 11023, 11027), 16),
        (1, (22031, 22037, 22039), 4),
        (2, (33041, 33043, 33047), 8),
    ):
        for seed in seeds:
            random = np.random.default_rng(seed)
            for episode in range(count):
                side = random.random() >= .5
                xy = np.array([random.uniform(12, 22)+30*side,
                               random.uniform(12, 52)], dtype=np.float64)
                action = random.uniform(-.25, .25, 2)
                trajectory = [xy.copy()]
                for step in range(8):
                    xy = np.add(xy, np.multiply(action, 2.))
                    trajectory.append(xy.copy())
                rows.append([split, seed, episode])
                positions.append(trajectory)
                actions.append([action.copy() for step in range(8)])
    return np.array(rows), np.array(positions), np.array(actions)


def render(position):
    y, x = np.indices((65, 65), dtype=np.float64)
    wall = ((x >= 31) & (x <= 33) & ~((y >= 28) & (y <= 36)))
    wall |= (x == 4) | (x == 60) | (y == 4) | (y == 60)
    exponent = -((x-position[0])**2+(y-position[1])**2)/(2*1.3**2)
    intensity = np.exp(exponent)/(2*np.pi*1.3**2)
    intensity /= intensity.max()
    red = (255*intensity).astype(np.uint8)
    image = np.full((3, 65, 65), 255, dtype=np.uint8)
    image[1, ~wall] = 255-red[~wall]
    image[2, ~wall] = 255-red[~wall]
    image[:, wall] = 0
    return image


def probe(train, labels, all_features):
    mean = np.mean(train, axis=0, dtype=np.float64)
    train64 = train.astype(np.float64)-mean
    scale = np.sqrt(np.mean(train64**2))
    assert np.isfinite(scale) and scale > 1e-12
    train64 /= scale
    gram = np.einsum("ij,kj->ik", train64, train64, optimize=True)/train.shape[1]
    penalty = .001*np.sum(np.diag(gram))/len(train)
    assert np.isfinite(penalty) and penalty > 0
    system = gram.copy()
    system[np.diag_indices_from(system)] += penalty
    intercept = labels.mean(0)
    coefficients = scipy.linalg.solve(system, labels-intercept, assume_a="pos")
    weights = np.einsum("ni,nj->ij", train64, coefficients)/train.shape[1]
    predictions = (all_features.astype(np.float64)-mean)/scale@weights+intercept
    eigenvalues = np.linalg.eigvalsh(gram)
    threshold = len(train)*np.finfo(np.float64).eps*np.max(abs(eigenvalues))
    diagnostic = dict(rank=int(np.sum(eigenvalues > threshold)),
                      condition=float(np.linalg.cond(system)),
                      relative_residual=float(np.linalg.norm(system@coefficients-(labels-intercept))/np.linalg.norm(labels-intercept)),
                      parameter_bytes=mean.nbytes+np.asarray(scale).nbytes+intercept.nbytes+weights.nbytes)
    return predictions, diagnostic, dict(mu=mean, scale=scale, bias=intercept,
                             alpha=coefficients, weight=weights, ridge=penalty)


def metrics(ids, states, observation, predictions):
    dev = ids[:, 0] == 2
    true = states[dev]
    initial = observation[dev, 0]
    predicted = predictions[dev]
    error = np.sum((initial-true[:, 0])**2, axis=-1)
    persisted = np.broadcast_to(initial[:, None], predicted.shape)
    horizons = [1, 4, 8]
    horizon_error = np.stack([
        np.sum((predicted[:, h-1]-true[:, h])**2, axis=-1) for h in horizons
    ], axis=-1)
    persistence_error = np.stack([
        np.sum((persisted[:, h-1]-true[:, h])**2, axis=-1) for h in horizons
    ], axis=-1)
    rng = np.random.default_rng(77401)
    resamples = rng.integers(0, len(error), size=(10000, len(error)))
    seed_metrics = {}
    for seed in (33041, 33043, 33047):
        select = ids[dev, 1] == seed
        seed_metrics[str(seed)] = dict(
            initial_rmse=float(np.sqrt(error[select].mean())),
            h8_mse=float(horizon_error[select, -1].mean()),
            h8_persistence_mse=float(persistence_error[select, -1].mean()))
    return dict(
        initial_rmse=float(np.sqrt(error.mean())),
        initial_bootstrap95=np.quantile(
            np.sqrt(error[resamples].mean(1)), [.025, .975]).tolist(),
        all_frame_rmse=float(np.sqrt(np.mean(np.sum(
            (observation[dev]-true)**2, axis=-1)))),
        horizon_rmse=np.sqrt(horizon_error.mean(0)).tolist(),
        persistence_horizon_rmse=np.sqrt(persistence_error.mean(0)).tolist(),
        initial_squared_error=error.tolist(),
        horizon_squared_error=horizon_error.tolist(),
        persistence_squared_error=persistence_error.tolist(),
        seed_blocks=seed_metrics)
