"""V2 common visual interface. No files, assets or computations on import."""
import ast
import hashlib
import math
import types
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

METHODS = ("_render_walls", "_render_dot", "channels_to_img",
           "_generate_transition")
SPLITS = {
    "train": ((11021, 11023, 11027), 16),
    "calibration": ((22031, 22037, 22039), 4),
    "development": ((33041, 33043, 33047), 8),
}
CONFIG = dict(img_size=65, dot_std=1.3, border_wall_loc=5,
              wall_width=3, door_space=4)


def reference_adapter(source):
    """Execute only four inspected unchanged methods from the pinned source."""
    tree = ast.parse(Path(source).read_text())
    cls = next(n for n in tree.body
               if isinstance(n, ast.ClassDef) and n.name == "DotWall")
    selected = [n for n in cls.body
                if isinstance(n, ast.FunctionDef) and n.name in METHODS]
    assert {n.name for n in selected} == set(METHODS)
    namespace = {"torch": torch, "math": math}
    exec(compile(ast.Module(body=selected, type_ignores=[]),
                 str(source), "exec"), namespace)
    obj = types.SimpleNamespace(
        device="cpu", img_size=65, dot_std=1.3,
        wall_config=types.SimpleNamespace(**CONFIG))
    for name in METHODS:
        setattr(obj, name, types.MethodType(namespace[name], obj))
    return obj, {
        n.name: hashlib.sha256(ast.dump(n).encode()).hexdigest()
        for n in selected
    }


def data(source):
    obj, methods = reference_adapter(source)
    wall = obj._render_walls(torch.tensor(32), torch.tensor(32))
    images, states, actions, ids = [], [], [], []
    for split, (seeds, count) in SPLITS.items():
        for seed in seeds:
            rng = np.random.default_rng(seed)
            for episode in range(count):
                side = int(rng.random() >= .5)
                start = np.array([rng.uniform(12, 22) + 30*side,
                                  rng.uniform(12, 52)])
                action = rng.uniform(-.25, .25, size=2)
                positions = [torch.tensor(start, dtype=torch.float64)]
                aa = torch.tensor(action, dtype=torch.float64)
                for _ in range(8):
                    positions.append(obj._generate_transition(positions[-1], aa))
                xx = torch.stack(positions)
                assert torch.all((xx >= 8) & (xx <= 56))
                assert torch.all((xx[:, 0] <= 26) | (xx[:, 0] >= 38))
                rgb = torch.stack([
                    obj.channels_to_img(wall, obj._render_dot(x)) for x in xx
                ])
                images.append(rgb.numpy())
                states.append(xx.numpy())
                actions.append(np.tile(action, (8, 1)))
                ids.append((split, seed, episode))
    return dict(images=np.stack(images), states=np.stack(states),
                actions=np.stack(actions), ids=ids, methods=methods)


def preprocess(images):
    x = images.to(torch.float32)/255
    x = F.interpolate(x, size=(224, 224), mode="bilinear",
                      align_corners=False, antialias=True)
    mean = torch.tensor([.485, .456, .406], device=x.device)[None, :, None, None]
    std = torch.tensor([.229, .224, .225], device=x.device)[None, :, None, None]
    return (x-mean)/std


def load_encoder(device):
    import offline_wall
    from safetensors.torch import load_file
    offline_wall.install_offline_guard()
    print("V2 encoder: source verification", time.monotonic(), flush=True)
    sources = offline_wall.verify_sources()
    from dinov2.hub.backbones import dinov2_vits14
    print("V2 encoder: checkpoint verification", time.monotonic(), flush=True)
    path, receipt = offline_wall.asset(
        offline_wall.ENCODER/"model.safetensors.receipt.json")
    print("V2 encoder: conversion", time.monotonic(), flush=True)
    state, conversion = offline_wall.convert_encoder(load_file(str(path)))
    print("V2 encoder: construct", time.monotonic(), flush=True)
    model = dinov2_vits14(pretrained=False)
    print("V2 encoder: strict load", time.monotonic(), flush=True)
    msg = model.load_state_dict(state, strict=True)
    assert not msg.missing_keys and not msg.unexpected_keys
    model = model.eval().requires_grad_(False).to(device)
    return model, dict(sources=sources, conversion=conversion,
                       asset_sha256=receipt["actual_sha256"],
                       trainable_parameters=0)


def digest(model):
    h = hashlib.sha256()
    for name, value in model.state_dict().items():
        h.update(name.encode())
        h.update(value.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()


def encode(model, images, batch=16, on_batch=None):
    device = next(model.parameters()).device
    output = []
    with torch.inference_mode():
        for start in range(0, len(images), batch):
            if on_batch is not None:
                on_batch()
            print("V2 forward", start, time.monotonic(), flush=True)
            x = torch.as_tensor(images[start:start+batch], device=device)
            features = model.forward_features(preprocess(x))["x_norm_patchtokens"]
            assert features.shape[1:] == (256, 384)
            output.append(features.cpu().numpy())
    return np.concatenate(output)


def fit_probe(features, target, device):
    x = torch.as_tensor(features, dtype=torch.float64, device=device)
    y = torch.as_tensor(target, dtype=torch.float64, device=device)
    mu = x.mean(0)
    scale = ((x-mu).square().mean()).sqrt()
    assert scale > 1e-12
    z = (x-mu)/scale
    kernel = z@z.T/x.shape[1]
    ridge = .001*torch.trace(kernel)/len(x)
    bias = y.mean(0)
    system = kernel+ridge*torch.eye(len(x), dtype=x.dtype, device=device)
    alpha = torch.linalg.solve(system, y-bias)
    weight = z.T@alpha/x.shape[1]
    residual = torch.linalg.vector_norm(system@alpha-(y-bias))
    residual /= torch.linalg.vector_norm(y-bias)
    assert residual < 1e-8
    result = {k: v.detach().cpu().numpy() for k, v in
              dict(mu=mu, scale=scale, bias=bias, alpha=alpha,
                   weight=weight, ridge=ridge).items()}
    eig = torch.linalg.eigvalsh(kernel)
    threshold = max(kernel.shape)*torch.finfo(kernel.dtype).eps*eig.abs().max()
    result["rank"] = int((eig > threshold).sum())
    result["condition"] = float(torch.linalg.cond(system))
    result["relative_residual"] = float(residual)
    return result


def predict_probe(features, probe):
    return ((features.astype(np.float64)-probe["mu"])/probe["scale"]
            @probe["weight"]+probe["bias"])


def centroid(images):
    x = images.astype(np.float64)
    weights = np.maximum(x[..., 0, :, :]-(x[..., 1, :, :]+x[..., 2, :, :])/2, 0)
    mass = weights.sum(axis=(-2, -1))
    assert (mass > 0).all()
    yy, xx = np.indices((65, 65))
    return np.stack(((weights*xx).sum(axis=(-2, -1))/mass,
                     (weights*yy).sum(axis=(-2, -1))/mass), -1)


def rollout(initial, actions, gain):
    # Deliberately accepts neither future images nor labels.
    return initial[:, None, :]+gain*np.cumsum(actions, axis=1)
