"""Small correctness and CPU profile gate, including four encoder references."""
import time
print("V2 import numpy", time.monotonic(), flush=True)
import numpy as np
print("V2 import torch", time.monotonic(), flush=True)
import torch
print("V2 import core/audit", time.monotonic(), flush=True)
import core
import audit_math
from runtime import main, ROOT, OUT, deadline


def run():
    print("V2 stage: imports complete", time.monotonic(), flush=True)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    print("V2 stage: generating images", time.monotonic(), flush=True)
    data = core.data(ROOT/"official_wall_source.py")
    print("V2 stage: images generated", time.monotonic(), flush=True)
    assert data["images"].shape == (84, 9, 3, 65, 65)
    assert data["images"].dtype == np.uint8
    assert data["states"].dtype == data["actions"].dtype == np.float64
    x = data["states"]
    a = data["actions"]
    assert np.max(abs(np.diff(x, axis=1)-2*a)) < 1e-12
    ids, independent_states, independent_actions = audit_math.generate()
    assert np.max(abs(independent_states-x)) < 1e-12
    assert np.array_equal(independent_actions, a)
    render_error = 0
    for row in (0, 16, 48, 60, 83):
        for frame in (0, 8):
            rebuilt = audit_math.render(x[row, frame])
            render_error = max(render_error, int(np.max(abs(
                rebuilt.astype(int)-data["images"][row, frame].astype(int)))))
    assert render_error <= 1
    # Fixed nonresearch algebra fixture for the ridge implementation.
    rng = np.random.default_rng(90191)
    z = rng.normal(size=(12, 9))
    y = rng.normal(size=(12, 2))
    fitted = core.fit_probe(z, y, "cpu")
    centered = z-z.mean(0)
    scale = np.sqrt(np.mean(centered**2))
    normalized = centered/scale
    k = normalized@normalized.T/9
    alpha = np.linalg.solve(k+.001*np.trace(k)/12*np.eye(12), y-y.mean(0))
    expected = normalized@normalized.T@alpha/9+y.mean(0)
    error = np.max(abs(core.predict_probe(z, fitted)-expected))
    assert error < 1e-8
    initial = core.centroid(data["images"][:, 0])
    zero = core.rollout(initial, np.zeros_like(a), 2.)
    assert np.array_equal(zero[:, -1], initial)
    changed = a.copy()
    changed[:, -1] += .1
    original = core.rollout(initial, a, 2.)
    intervention = core.rollout(initial, changed, 2.)
    assert np.array_equal(original[:, :-1], intervention[:, :-1])
    assert np.max(abs(intervention[:, -1]-original[:, -1]-.2)) < 1e-12
    deadline()
    start = time.monotonic()
    print("V2 stage: loading encoder", time.monotonic(), flush=True)
    model, loading = core.load_encoder("cpu")
    loaded = time.monotonic()-start
    print("V2 stage: encoder loaded", time.monotonic(), flush=True)
    before = core.digest(model)
    indices = np.array([0, 48*9, 60*9, 83*9])
    images = data["images"].reshape(-1, 3, 65, 65)
    start = time.monotonic()
    reference = core.encode(model, images[indices], batch=1, on_batch=deadline)
    encoder_time = time.monotonic()-start
    print("V2 stage: four frames encoded", time.monotonic(), flush=True)
    repeated = core.encode(model, images[indices[:1]], batch=1, on_batch=deadline)
    assert np.array_equal(reference[:1], repeated)
    assert before == core.digest(model)
    assert np.isfinite(reference).all()
    np.savez(OUT/"cpu_reference.npz", indices=indices, features=reference)
    # Concrete CPU Gram workload to admit the later saved-output audit.
    start = time.monotonic()
    small = np.tile(reference.reshape(4, -1), (16, 1)).astype(np.float64)
    small -= small.mean(0)
    gram = small@small.T/small.shape[1]
    gram_time = time.monotonic()-start
    print("V2 stage: Gram profiled", time.monotonic(), flush=True)
    assert np.isfinite(gram).all()
    projected_audit = 2*(loaded+encoder_time+gram_time*(432/64)**2)+20
    return dict(loading=loading, weight_sha256=before,
                independent_render_max_uint8=render_error,
                ridge_fixture_error=float(error),
                source_methods=data["methods"],
                cpu_load_seconds=loaded, cpu_encoder_four_seconds=encoder_time,
                gram64_seconds=gram_time,
                projected_audit_seconds=projected_audit,
                admission=projected_audit < 100,
                scope="Correctness and profile; no development probe fit")


if __name__ == "__main__":
    main(run)
