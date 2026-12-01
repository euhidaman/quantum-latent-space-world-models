"""Independent difference-kernel, saved-output and metric audit; no fitting choice."""
import json
import os
import resource
import sys
import time
import traceback
from pathlib import Path
import torch
from kernel import sha


def gauss(x, y, ell):
    return torch.exp(-torch.cdist(x, y, compute_mode='donot_use_mm_for_euclid_dist').square() / (2 * ell**2))


def verify_metrics(pred, target, rows, recorded):
    assert [{k: v[k] for k in ('episode', 'start', 'split')} for v in recorded['per_window']] == rows
    trajectory_ids = list(dict.fromkeys(row['episode'] for row in rows))
    assert [v['episode'] for v in recorded['per_trajectory']] == trajectory_ids
    for key, label, axes in [('features', 'feature_mse', (-1, -2)), ('proprio', 'proprio_mse', (-1,))]:
        error = (pred[key].double() - target[key].double()).square().mean(axes)
        torch.testing.assert_close(error, torch.tensor([v[label] for v in recorded['per_window']], dtype=torch.float64), atol=1e-10, rtol=1e-10)
        torch.testing.assert_close(error.mean(0), torch.tensor(recorded[label], dtype=torch.float64), atol=1e-10, rtol=1e-10)
        for entry in recorded['per_trajectory']:
            indices = [i for i, row in enumerate(rows) if row['episode'] == entry['episode']]
            assert entry['split'] == rows[indices[0]]['split']
            torch.testing.assert_close(error[indices].mean(0), torch.tensor(entry[label], dtype=torch.float64), atol=1e-10, rtol=1e-10)


def main():
    assert os.environ.get('SLURM_JOB_ID')
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    run = Path(__file__).resolve().parent
    manifest = json.loads((run / 'manifest.json').read_text())
    out = Path(sys.argv[1])
    assert out.resolve() == out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
    producer = Path(manifest['target']['run'])
    assert sha(producer / 'manifest.json') == manifest['target']['manifest_sha256']
    pm = json.loads((producer / 'manifest.json').read_text())
    report = json.loads((producer / 'report.json').read_text())
    assert sha(producer / 'report.json') == manifest['target']['report_sha256'] and report['status'] == 'passed'
    assert report['manifest_sha256'] == manifest['target']['manifest_sha256']
    ledger = json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
    job = next(j for j in ledger['jobs'] if j['job_id'] == report['job_id'])
    assert job['status'] == 'accounted' and job['scheduler_state'] == 'COMPLETED' and job['exit_code'] == '0:0'
    assert job['run_directory'] == str(producer)
    assert sha(producer / 'allocation_check.json') == manifest['target']['allocation_sha256']
    for name, digest in pm['sha256'].items():
        assert sha(producer / name) == digest
    files = {Path(a['path']).name: a for a in report['created_files']}
    assert len(files) == len(report['created_files']) == 16 and len(report['runs']) == 12
    allowed = {a['path'] for a in pm['assets']} | {a['path'] for a in files.values()}
    def guard(event, args):
        if event in ('socket.connect', 'socket.getaddrinfo'):
            raise RuntimeError('network forbidden')
        if event == 'open' and isinstance(args[0], (str, bytes)):
            p = Path(os.fsdecode(args[0])).resolve()
            if p.suffix in ('.pt', '.pth', '.ckpt', '.safetensors', '.zip'):
                assert str(p) in allowed, str(p)
    sys.addaudithook(guard)
    def load(name):
        asset = files[name]
        p = Path(asset['path'])
        assert p.resolve() == p and p.parent == Path(pm['output_directory']) and sha(p) == asset['sha256']
        return torch.load(p, weights_only=True, map_location='cpu')
    begin = time.monotonic()
    for a in pm['assets']:
        assert sha(a['path']) == a['sha256']
    data = torch.load(pm['data']['path'], weights_only=True, map_location='cpu')
    rows, x, y = data['rows'], data['inputs'], data['targets']
    assert len(rows) == 48 and [r['split'] for r in rows] == ['train'] * 36 + ['validation'] * 12
    details, summaries = [], []
    gates = {'tiny': True, 'development': True, 'action_information': True}
    for phase, train, evaluation in [('tiny', [0, 1, 2], [0, 1, 2]), ('development', list(range(36)), list(range(48)))]:
        renderer = load(phase + '_renderer.pt')
        assert renderer['training_indices'] == train
        frames = {}
        pairs = []
        for i in train:
            row = rows[i]
            initial_id = (row['episode'], row['start'])
            records = [(initial_id, x['initial_proprio'][i], x['initial_features'][i])]
            for h in range(3):
                target_id = (row['episode'], row['start'] + 5 * (h + 1))
                records.append((target_id, y['proprio'][i, h], y['features'][i, h]))
                pairs.append((initial_id, target_id))
            for key, state, feature in records:
                if key in frames:
                    assert torch.equal(frames[key][0], state) and torch.equal(frames[key][1], feature)
                frames[key] = (state, feature)
        frame_ids = sorted(frames)
        states = torch.stack([frames[key][0] for key in frame_ids]).double()
        assert frame_ids == renderer['metadata']['frame_ids'] and torch.equal(states, renderer['frame_states'])
        distances = torch.cdist(states, states, compute_mode='donot_use_mm_for_euclid_dist')
        nearest = distances.masked_fill(distances == 0, float('inf')).amin(1)
        assert torch.isfinite(nearest).all() and nearest.min() > 0
        ell = nearest.median()
        torch.testing.assert_close(ell, renderer['ell'], atol=1e-12, rtol=1e-12)
        groups = {}
        for key, state in zip(frame_ids, states):
            groups.setdefault(tuple(state.tolist()), []).append(key)
        duplicates = []
        for group in groups.values():
            if len(group) > 1:
                values = torch.stack([frames[key][1] for key in group]).double()
                duplicates.append({'frame_ids': group, 'feature_variance': float((values - values.mean(0)).square().mean())})
        for recorded_duplicates in (renderer['metadata']['duplicate_state_groups'], report['phases'][phase]['fit']['duplicate_state_groups']):
            assert [[tuple(key) for key in v['frame_ids']] for v in duplicates] == [[tuple(key) for key in v['frame_ids']] for v in recorded_duplicates]
            torch.testing.assert_close(torch.tensor([v['feature_variance'] for v in duplicates], dtype=torch.float64), torch.tensor([v['feature_variance'] for v in recorded_duplicates], dtype=torch.float64), atol=1e-10, rtol=1e-10)
        incidence = torch.zeros(len(pairs), len(frame_ids), dtype=torch.float64)
        for i, (initial_id, target_id) in enumerate(pairs):
            incidence[i, frame_ids.index(target_id)] += 1
            incidence[i, frame_ids.index(initial_id)] -= 1
        target_features = torch.stack([frames[key][1] for key in frame_ids]).double().flatten(1)
        delta = incidence @ target_features
        gram = incidence @ gauss(states, states, ell) @ incidence.T
        torch.testing.assert_close(gram, renderer['gram'], atol=1e-12, rtol=1e-12)
        system = gram + .001 * torch.eye(len(gram), dtype=torch.float64)
        residual = float(torch.linalg.vector_norm(system @ renderer['alpha'] - delta) / torch.linalg.vector_norm(delta))
        assert residual <= 1e-10
        independent_alpha = torch.linalg.solve(system, delta)
        torch.testing.assert_close(independent_alpha, renderer['alpha'], atol=1e-8, rtol=1e-8)
        phase_rows = [rows[i] for i in evaluation]
        targets = {k: v[evaluation] for k, v in y.items()}
        initial_features = x['initial_features'][evaluation].double()
        initial_states = x['initial_proprio'][evaluation].double()
        def replay(queries, ids=evaluation):
            initial = x['initial_proprio'][ids].double().repeat_interleave(3, 0)
            matrix = (gauss(queries.double().reshape(-1, 2), states, ell) - gauss(initial, states, ell)) @ incidence.T
            return x['initial_features'][ids].double()[:, None] + (matrix @ renderer['alpha']).reshape(len(ids), 3, 256, 384)
        oracle = load(phase + '_oracle.pt')
        assert oracle['rows'] == phase_rows and oracle['label'] == 'future_state_oracle_only'
        torch.testing.assert_close(replay(targets['proprio']), oracle['features'], atol=1e-8, rtol=1e-8)
        phase_record = report['phases'][phase]
        def check_coverage(query, saved):
            distances = torch.cdist(query.double().reshape(-1, 2), states, compute_mode='donot_use_mm_for_euclid_dist').amin(1).reshape(query.shape[:-1])
            torch.testing.assert_close(distances, torch.tensor(saved, dtype=torch.float64), atol=1e-10, rtol=1e-10)
        check_coverage(targets['proprio'], phase_record['oracle_coverage'])
        check_coverage(initial_states[:, None], phase_record['initial_coverage'])
        verify_metrics({'features': oracle['features'], 'proprio': targets['proprio']}, targets, phase_rows, phase_record['oracle'])
        persistence = initial_features[:, None].expand_as(targets['features'])
        assert torch.equal(replay(initial_states[:, None].expand(-1, 3, -1)), persistence)
        verify_metrics({'features': persistence, 'proprio': initial_states[:, None].expand(-1, 3, -1)}, targets, phase_rows, phase_record['persistence'])
        phase_results = {}
        for arm in ('residual', 'residual_blind'):
            for seed in (17, 29, 43):
                name = f'{phase}_{arm}_{seed}.pt'
                artifact = load(name)
                assert artifact['rows'] == phase_rows and artifact['label'] == 'causal_frozen_state_anchored_readout'
                source = artifact['source']
                assert source in pm['assets'] and sha(source['path']) == source['sha256']
                old = torch.load(source['path'], weights_only=True, map_location='cpu')
                assert torch.equal(artifact['proprio'], old['predictions']['proprio']) and old['rows'] == phase_rows
                fresh = replay(old['predictions']['proprio'])
                torch.testing.assert_close(fresh, artifact['features'], atol=1e-8, rtol=1e-8)
                rec = next(v for v in report['runs'] if v['phase'] == phase and v['arm'] == arm and v['seed'] == seed)
                check_coverage(artifact['proprio'], rec['coverage'])
                verify_metrics(artifact, targets, phase_rows, rec['causal'])
                verify_metrics(old['predictions'], targets, phase_rows, rec['saved_head'])
                verify_metrics({'features': artifact['fp32_features'], 'proprio': artifact['proprio']}, targets, phase_rows, rec['fp32']['metric'])
                difference = (artifact['features'] - artifact['fp32_features'].double()).abs()
                assert abs(float(difference.max()) - rec['fp32']['max_abs']) < 1e-12
                assert abs(float(difference.mean()) - rec['fp32']['mean_abs']) < 1e-12
                if phase == 'development':
                    assert set(artifact['variants']) == {'physical_zero', 'time_reversed'}
                    for mode, values in artifact['variants'].items():
                        assert torch.equal(values['proprio'], old['variants'][mode]['proprio'])
                        torch.testing.assert_close(replay(values['proprio'], list(range(36, 48))), values['features'], atol=1e-8, rtol=1e-8)
                        verify_metrics(values, {k: v[36:] for k, v in y.items()}, rows[36:], rec[mode])
                        if arm == 'residual_blind':
                            assert torch.equal(values['features'], artifact['features'][36:])
                else:
                    assert not artifact['variants']
                selected = list(range(3)) if phase == 'tiny' else list(range(36, 48))
                means = {}
                for key, label, axes in [('features', 'feature', (-1, -2)), ('proprio', 'proprio', (-1,))]:
                    mse = (artifact[key][selected].double() - targets[key][selected].double()).square().mean(axes).mean(0)
                    persist_pred = persistence if key == 'features' else initial_states[:, None].expand(-1, 3, -1)
                    base = (persist_pred[selected] - targets[key][selected].double()).square().mean(axes).mean(0)
                    assert (base > 0).all()
                    means[label] = {'mse': mse.tolist(), 'persistence': base.tolist(), 'ratio': (mse / base).tolist()}
                phase_results[(arm, seed)] = means
                details.append({'phase': phase, 'arm': arm, 'seed': seed, 'replay_max_abs': float((fresh - artifact['features']).abs().max())})
                del old, artifact, fresh
        for seed in (17, 29, 43):
            a, b = phase_results[('residual', seed)], phase_results[('residual_blind', seed)]
            for label in ('feature', 'proprio'):
                limit = .1 if phase == 'tiny' else (.9 if label == 'feature' else 1.)
                gates[phase] &= all(a[label]['ratio'][h] <= limit for h in (0, 2))
                if phase == 'development':
                    gates['action_information'] &= all(a[label]['mse'][h] < b[label]['mse'][h] for h in (0, 2))
            summaries.append({'phase': phase, 'seed': seed, 'recorded': a, 'blind': b})
    for asset in pm['assets']:
        assert sha(asset['path']) == asset['sha256']
    result = {'status': 'passed', 'job_id': os.environ['SLURM_JOB_ID'], 'manifest_sha256': sha(run / 'manifest.json'),
              'audited_runs': details, 'summary': summaries, 'scientific_gates': gates,
              'saved_metrics_verified': True, 'source_integrity': True, 'primary_fp64_independent_replay': True,
              'fp32_saved_metric_and_drift_verification_only': True, 'fp32_independent_operator_replay': False,
              'elapsed_seconds': time.monotonic() - begin, 'peak_process_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    with (out / 'report.json').open('x') as f:
        json.dump(result, f, indent=2)
    print(json.dumps({'status': 'passed', 'scientific_gates': gates}), flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        out = Path(sys.argv[1])
        if out.resolve() == out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and not (out / 'report.json').exists():
            with (out / 'report.json').open('x') as f:
                json.dump({'status': 'failed', 'job_id': os.environ.get('SLURM_JOB_ID'), 'error': repr(exc), 'traceback': traceback.format_exc()}, f, indent=2)
        raise
