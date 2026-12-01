"""Single fixed readout fit/evaluation, exclusively in a costed CPU allocation."""
import json
import os
import resource
import sys
import time
import traceback
from pathlib import Path
import torch
from kernel import sha, fit, render, coverage, synthetic_checks
from common import metrics, subset


def main():
    assert os.environ.get('SLURM_JOB_ID')
    torch.set_num_threads(2)
    torch.use_deterministic_algorithms(True)
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / 'manifest.json').read_text())
    config = json.loads((root / 'config.json').read_text())
    output = Path(sys.argv[1])
    assert output.resolve() == output and output.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
    allowed = {a['path'] for a in manifest['assets']}
    def guard(event, args):
        if event in ('socket.connect', 'socket.getaddrinfo'):
            raise RuntimeError('network forbidden')
        if event == 'open' and isinstance(args[0], (str, bytes)):
            p = Path(os.fsdecode(args[0])).resolve()
            if p.suffix in ('.pt', '.pth', '.ckpt', '.safetensors', '.zip'):
                assert str(p) in allowed or p.is_relative_to(output), str(p)
    sys.addaudithook(guard)
    report = {'status': 'started', 'job_id': os.environ['SLURM_JOB_ID'],
              'manifest_sha256': sha(root / 'manifest.json'), 'phases': {}, 'runs': [],
              'created_files': [], 'runtime': {'torch': str(torch.__version__), 'threads': 2,
                                              'dtype': 'float64', 'device': 'cpu'}}
    begin = time.monotonic()
    def save(name, obj):
        path = output / name
        storages = {}
        def inspect(value):
            if isinstance(value, torch.Tensor):
                storage = value.untyped_storage()
                storages[storage.data_ptr()] = storage.nbytes()
            elif isinstance(value, dict):
                for item in value.values(): inspect(item)
            elif isinstance(value, (list, tuple)):
                for item in value: inspect(item)
        inspect(obj)
        prior_bytes = sum(a['bytes'] for a in report['created_files'])
        estimated_bytes = sum(storages.values()) + 1024**2
        assert prior_bytes + estimated_bytes <= 3 * 1024**3, 'output cap before write'
        with path.open('xb') as f:
            torch.save(obj, f)
        report['created_files'].append({'path': str(path), 'sha256': sha(path), 'bytes': path.stat().st_size, 'estimated_upper_bytes': estimated_bytes})
        assert path.stat().st_size <= estimated_bytes and sum(a['bytes'] for a in report['created_files']) <= 3 * 1024**3
    try:
        for a in manifest['assets']:
            assert sha(a['path']) == a['sha256']
        report['synthetic_checks'] = synthetic_checks()
        data = torch.load(manifest['data']['path'], weights_only=True, map_location='cpu')
        rows, x, y = data['rows'], data['inputs'], data['targets']
        train = [i for i, row in enumerate(rows) if row['split'] == 'train']
        dev = [i for i, row in enumerate(rows) if row['split'] == 'validation']
        tiny = [i for i, row in enumerate(rows) if row['episode'] == 0]
        assert train == list(range(36)) and dev == list(range(36, 48)) and tiny == [0, 1, 2]
        assert set(rows[i]['episode'] for i in train).isdisjoint(rows[i]['episode'] for i in dev)
        for phase, indices, evaluation in [('tiny', tiny, tiny), ('development', train, list(range(48)))]:
            started = time.monotonic()
            model = fit(data, indices, config['lambda'])
            assert model['metadata']['frame_count'] == (10 if phase == 'tiny' else 120)
            assert model['metadata']['pairs'] == (9 if phase == 'tiny' else 108)
            save(phase + '_renderer.pt', model)
            initial_features = x['initial_features'][evaluation]
            initial_states = x['initial_proprio'][evaluation]
            targets = subset(y, evaluation)
            phase_rows = [rows[i] for i in evaluation]
            persistence = initial_features.double()[:, None].expand_as(targets['features'])
            unchanged = render(model, initial_features, initial_states, initial_states[:, None].expand(-1, 3, -1))
            assert torch.equal(unchanged, persistence)
            oracle = render(model, initial_features, initial_states, targets['proprio'])
            save(phase + '_oracle.pt', {'features': oracle, 'rows': phase_rows, 'label': 'future_state_oracle_only'})
            phase_record = {'fit': model['metadata'], 'fit_and_oracle_seconds': time.monotonic() - started,
                            'initial_query_bit_exact_persistence': True,
                            'oracle': metrics({'features': oracle, 'proprio': targets['proprio']}, targets, phase_rows),
                            'persistence': metrics({'features': persistence, 'proprio': initial_states[:, None].expand(-1, 3, -1)}, targets, phase_rows),
                            'oracle_coverage': coverage(model, targets['proprio']),
                            'initial_coverage': coverage(model, initial_states[:, None]),
                            'coefficient_bytes': model['alpha'].numel() * model['alpha'].element_size()}
            report['phases'][phase] = phase_record
            for arm in ('residual', 'residual_blind'):
                source_report = manifest['producer_reports'][arm]
                original = json.loads(Path(source_report['path']).read_text())
                assert sha(source_report['path']) == source_report['sha256']
                for seed in config['seeds']:
                    name = f'{phase}_{arm}_{seed}.pt'
                    asset = next(a for a in manifest['assets'] if Path(a['path']).name == name)
                    checkpoint = torch.load(asset['path'], weights_only=True, map_location='cpu')
                    assert checkpoint['rows'] == phase_rows
                    original_rec = next(v for v in original['runs'] if v['phase'] == phase and v['seed'] == seed)
                    query = checkpoint['predictions']['proprio']
                    started = time.monotonic()
                    features = render(model, initial_features, initial_states, query)
                    replay32 = render(model, initial_features, initial_states, query, torch.float32)
                    record = {'phase': phase, 'arm': arm, 'seed': seed, 'source': asset,
                              'saved_head': original_rec['final'],
                              'causal': metrics({'features': features, 'proprio': query}, targets, phase_rows),
                              'coverage': coverage(model, query), 'unchanged_proprio': True,
                              'render_and_fp32_seconds': time.monotonic() - started,
                              'fp32': {'max_abs': float((features - replay32.double()).abs().max()),
                                       'mean_abs': float((features - replay32.double()).abs().mean()),
                                       'metric': metrics({'features': replay32, 'proprio': query}, targets, phase_rows)}}
                    assert record['causal']['proprio_mse'] == original_rec['final']['proprio_mse']
                    variants = {}
                    if phase == 'development':
                        for mode in ('physical_zero', 'time_reversed'):
                            q = checkpoint['variants'][mode]['proprio']
                            f = render(model, x['initial_features'][dev], x['initial_proprio'][dev], q)
                            variants[mode] = {'features': f, 'proprio': q.clone()}
                            record[mode] = metrics(variants[mode], subset(y, dev), [rows[i] for i in dev])
                            if arm == 'residual_blind':
                                assert torch.equal(f, features[dev]) and torch.equal(q, query[dev])
                    save(name, {'features': features, 'fp32_features': replay32, 'proprio': query.clone(), 'variants': variants,
                                'rows': phase_rows, 'source': asset, 'label': 'causal_frozen_state_anchored_readout'})
                    report['runs'].append(record)
                    print(json.dumps({'phase': phase, 'arm': arm, 'seed': seed, 'saved': name}), flush=True)
                    del checkpoint, features, replay32, variants
        for a in manifest['assets']:
            assert sha(a['path']) == a['sha256']
        assert len(report['runs']) == 12 and len(report['created_files']) == 16
        assert sum(a['bytes'] for a in report['created_files']) < 3 * 1024**3
        report['status'] = 'passed'
    except Exception as exc:
        report.update(status='failed', error=repr(exc), traceback=traceback.format_exc())
        raise
    finally:
        report['elapsed_seconds'] = time.monotonic() - begin
        report['peak_process_rss_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        with (output / 'report.json').open('x') as f:
            json.dump(report, f, indent=2)
        print(json.dumps({'status': report['status'], 'seconds': report['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
