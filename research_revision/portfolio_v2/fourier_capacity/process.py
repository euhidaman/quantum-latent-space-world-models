"""Independent classical angle process and FP64 grid reference. No I/O on import."""
import numpy as np
from scipy.special import ndtr

CONDITIONS = ((.15, 0), (.15, 8), (.35, 0), (.35, 8))
SPLITS = {"train": ((41011,), 64), "calibration": ((42013,), 16),
          "development": ((43019, 43037, 43051), 12)}


def norm(p):
    p = np.maximum(p, 1e-12)
    return p / p.sum(axis=-1, keepdims=True)


def basis(n=256, degree=3):
    theta = (np.arange(n)+.5)*2*np.pi/n
    return np.stack([f(k*theta)*np.sqrt(2) for k in range(1, degree+1)
                     for f in (np.cos, np.sin)], axis=-1)


def operators(n=256):
    x = (np.arange(n)+.5)*2*np.pi/n
    ts = []
    for a in (-1, 0, 1):
        d = (x[:, None]-(x+.18*a+.20*np.sin(2*x))[None, :]+np.pi)%(2*np.pi)-np.pi
        t = np.exp(-.5*(d/.08)**2)
        ts.append(t/t.sum(0, keepdims=True))
    edges = np.r_[-np.inf, np.linspace(-1.2, 1.2, 16), np.inf]
    es = []
    for sigma, _ in CONDITIONS:
        cdf = ndtr((edges[:, None]-np.cos(x)[None, :])/sigma)
        e = np.diff(cdf, axis=0)
        assert e.min() >= 0 and np.max(abs(e.sum(0)-1)) < 1e-14
        es.append(e)
    return np.array(ts), np.array(es)


def plans(training=False):
    if training:
        return [[s]*h for h in (1, 4) for s in (1, -1)]
    return [[s*(1, 0, -1, 0)[i % 4] for i in range(h)]
            for h in (1, 4, 8) for s in (1, -1)]


def query_operators(t, e, training=False):
    out = []
    for plan in plans(training):
        # E T_(h-1) ... T_0: construct from rightmost action in time.
        q = e.copy()
        for a in reversed(plan):
            q = q @ t[a+1]
        out.append(q)
    return np.stack(out, axis=1)  # condition,query,outcome,state


def generate(split):
    seeds, count = SPLITS[split]
    items = []
    for ci, (sigma, gap) in enumerate(CONDITIONS):
        for block, seed in enumerate(seeds):
            rng = np.random.default_rng(seed+(100*ci if split == "development" else ci))
            for unit in range(count):
                # Separate draws are intentional and bound by the protocol source.
                states = np.empty(25)
                states[0] = rng.uniform(0, 2*np.pi)
                actions = rng.choice([-1, 0, 1], 24)
                noise = rng.normal(0, .08, 24)
                for j in range(24):
                    states[j+1] = (states[j]+.18*actions[j]+.20*np.sin(2*states[j])
                                   +noise[j]) % (2*np.pi)
                sensor = np.cos(states)+rng.normal(0, sigma, 25)
                obs = np.searchsorted(np.linspace(-1.2, 1.2, 16), sensor, side="right")
                mask = np.ones(25, dtype=bool) if gap == 0 else np.arange(25) % 12 < 4
                items.append((states, actions, obs, mask, ci, block, unit))
    names = ("states", "actions", "obs", "mask", "condition", "block", "unit")
    return {name: np.array([row[i] for row in items]) for i, name in enumerate(names)}


def filter_grid(data, t, e, compressor=None):
    batch = len(data["obs"])
    q = np.full((batch, t.shape[-1]), 1/t.shape[-1])
    result = []
    ci = data["condition"]
    for j in range(25):
        if j:
            q = np.einsum("bij,bj->bi", t[data["actions"][:, j-1]+1], q)
        likelihood = e[ci, data["obs"][:, j]]
        q = norm(q*np.where(data["mask"][:, j, None], likelihood, 1))
        if compressor is not None:
            q = compressor(q)
        result.append(q.copy())
    return np.stack(result, axis=1)


def decode(c, kind="amplitude", b=None):
    b = basis() if b is None else b
    u = c@b.T
    if kind == "amplitude":
        q = (1+u)**2
    else:
        q = np.exp(u-u.max(axis=-1, keepdims=True))
    q = q/q.sum(axis=-1, keepdims=True)
    return (1-1e-8)*q+1e-8/q.shape[-1]


def project(q, kind="amplitude", degree=3):
    b = basis(q.shape[-1], degree)
    if kind == "amplitude":
        root = np.sqrt(q)
        return (root@b/q.shape[-1])/root.mean(axis=-1, keepdims=True)
    return np.log(np.maximum(q, 1e-12))@b/q.shape[-1]


def forecasts(q, ci, query):
    return norm(np.einsum("btj,bkoj->btko", q, query[ci]))


def kl(target, pred):
    return np.sum(target*(np.log(target)-np.log(pred)), axis=-1)


def scores(reference, prediction, ci, query):
    target = forecasts(reference[:, 4:], ci, query)
    forecast = forecasts(prediction[:, 4:], ci, query)
    return {
        "kl": kl(target, forecast),
        "tv": .5*np.sum(abs(reference-prediction), axis=-1),
        "hellinger2": .5*np.sum((np.sqrt(reference)-np.sqrt(prediction))**2, axis=-1),
        "forecasts": forecast,
    }
