"""Local I/O adapter around pinned, unmodified official Wall inference classes.

No neural equation, trained tensor or rollout implementation is changed.
Optional visualization decoders are omitted: this is a latent-rollout baseline.
"""
from __future__ import annotations
import ast
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace
import zipfile

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
SCRATCH = Path('/scratch/euhid/qiwm_nibi')
JEPA = ROOT / 'sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0'
DINO = ROOT / 'sources/dinov2-7764ea0f912e53c92e82eb78a2a1631e92725fc8'
CONVERSION = ROOT / 'sources/transformers-conversion-41aef33758ae166291d72bc381477f2db84159cf'
ASSETS = ROOT / 'runs/assets_20261019T100016Z_865c8837'
ENCODER = ROOT / 'runs/encoder_assets_20261019T102219Z_be247d04'
CONFIG = JEPA / 'configs/evals/simu_env_planning/wall/jepa-wm/wall_L2_cem_sourcerandstate_H6_nas6_ctxt2_r224_alpha0.1_ep96_decode.yaml'


def hash_file(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024**2), b''):
            h.update(chunk)
    return h.hexdigest()


def install_offline_guard():
    os.environ.update(HF_HUB_OFFLINE='1', HF_DATASETS_OFFLINE='1', WANDB_MODE='disabled',
                      HF_HUB_DISABLE_TELEMETRY='1', XFORMERS_DISABLED='1')
    def audit(event, args):
        if event in ('socket.connect', 'socket.getaddrinfo'):
            raise RuntimeError('network disabled during baseline execution')
    sys.addaudithook(audit)


def verify_sources():
    report = {}
    for source in (JEPA, DINO, CONVERSION):
        manifest = json.loads((source / 'SOURCE_MANIFEST.json').read_text())
        for entry in manifest['files']:
            path = source / entry['path']
            if not path.resolve().is_relative_to(source) or hash_file(path) != entry['sha256']:
                raise RuntimeError('source changed after inspection: ' + str(path))
        report[source.name] = {'commit': manifest['commit'], 'files_verified': len(manifest['files']),
                               'manifest_sha256': hash_file(source / 'SOURCE_MANIFEST.json')}
    sys.path[:0] = [str(JEPA), str(DINO)]
    return report


def asset(receipt_path):
    receipt = json.loads(Path(receipt_path).read_text())
    path = Path(receipt['destination']).resolve(strict=True)
    if not path.is_relative_to(SCRATCH) or path.stat().st_uid != os.getuid():
        raise RuntimeError('asset outside owned scratch')
    if receipt['status'] != 'verified' or path.stat().st_size != receipt['actual_bytes']:
        raise RuntimeError('asset receipt mismatch')
    if hash_file(path) != receipt['actual_sha256']:
        raise RuntimeError('asset hash mismatch')
    return path, receipt


def convert_encoder(hf_state):
    """Invert the official HF renames/QKV split, then verify exact round trip.

    Execute only two inspected pure conversion helpers, not the converter's
    image download, torch.hub loading or upload entry point.
    """
    import torch
    path = CONVERSION / 'src/transformers/models/dinov2/convert_dinov2_to_hf.py'
    tree = ast.parse(path.read_text())
    names = {'create_rename_keys', 'read_in_q_k_v'}
    selected = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    if {node.name for node in selected} != names:
        raise RuntimeError('official conversion helpers missing')
    namespace = {'torch': torch}
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), namespace)
    cfg = SimpleNamespace(num_hidden_layers=12, hidden_size=384, use_swiglu_ffn=False)
    mapping = namespace['create_rename_keys'](cfg)
    remaining = dict(hf_state)
    original = {old: remaining.pop(new) for old, new in mapping}
    for i in range(12):
        for kind in ('weight', 'bias'):
            parts = [remaining.pop(f'encoder.layer.{i}.attention.attention.{q}.{kind}')
                     for q in ('query', 'key', 'value')]
            original[f'blocks.{i}.attn.qkv.{kind}'] = torch.cat(parts, dim=0)
    if remaining:
        raise RuntimeError('unmapped encoder keys: ' + repr(sorted(remaining)))
    roundtrip = dict(original)
    for old, new in mapping:
        roundtrip[new] = roundtrip.pop(old)
    namespace['read_in_q_k_v'](roundtrip, cfg)
    if set(roundtrip) != set(hf_state) or any(not torch.equal(roundtrip[k], hf_state[k]) for k in hf_state):
        raise RuntimeError('encoder conversion round trip is not bit exact')
    return original, {'source_keys': len(hf_state), 'original_keys': len(original),
                      'roundtrip_bit_exact': True, 'official_conversion_sha256': hash_file(path)}


def load_wall(device='cpu'):
    import torch
    import yaml
    from safetensors.torch import load_file
    import logging
    logging.getLogger().setLevel(logging.WARNING)
    # Import official classes unchanged; only their resource-loading callbacks
    # are scoped to local verified files for this construction.
    saved_validator = torch.hub._validate_not_a_forked_repo
    from app.vjepa_wm.modelcustom.simu_env_planning import vit_enc_preds as reference
    torch.hub._validate_not_a_forked_repo = saved_validator
    from app.plan_common.datasets import get_data_stats
    from app.plan_common.datasets.preprocessor import Preprocessor
    from app.plan_common.datasets.transforms import make_transforms, make_inverse_transforms
    from dinov2.hub.backbones import dinov2_vits14
    checkpoint_path, _ = asset(ASSETS / 'M1.json')
    encoder_path, _ = asset(ENCODER / 'model.safetensors.receipt.json')
    state, conversion_report = convert_encoder(load_file(str(encoder_path), device='cpu'))
    base = dinov2_vits14(pretrained=False)
    encoder_msg = base.load_state_dict(state, strict=True)
    base.eval().requires_grad_(False)
    del state
    config = yaml.safe_load(CONFIG.read_text())
    model_kwargs = copy.deepcopy(config['model_kwargs']['pretrain_kwargs'])
    omitted_heads = model_kwargs.pop('heads_cfg')
    # No decoder is used by encode()/unroll(). Their separate assets are unapproved.
    model_kwargs['heads_cfg'] = {}
    stats = get_data_stats('wall')
    aug = config['model_kwargs']['data_aug']
    transform = make_transforms(img_size=224, **aug)
    preprocessor = Preprocessor(**{k: torch.tensor(stats[k]) for k in
                                 ('action_mean', 'action_std', 'state_mean', 'state_std', 'proprio_mean', 'proprio_std')},
                                transform=transform, inverse_transform=make_inverse_transforms(img_size=224, **aug))
    strict_report = {}
    def local_hub(repo, name, *args, **kwargs):
        if repo != 'facebookresearch/dinov2' or name != 'dinov2_vits14' or args or kwargs:
            raise RuntimeError('unapproved hub request')
        return base
    def local_fetch(source, device='cpu'):
        if Path(source).resolve() != checkpoint_path:
            raise RuntimeError('unexpected checkpoint path')
        return torch.load(checkpoint_path, map_location='cpu', weights_only=True)
    def strict_load(checkpoint, predictor, action_encoder, proprio_encoder, **kwargs):
        if action_encoder is not None:
            raise RuntimeError('Wall config unexpectedly has separate action encoder')
        for key, module in [('predictor', predictor), ('proprio_encoder', proprio_encoder)]:
            state = {k.removeprefix('module.'): v for k, v in checkpoint[key].items()}
            renames = {'state_encoder.weight':'proprio_encoder.weight','state_encoder.bias':'proprio_encoder.bias'}
            state = {renames.get(k, k): v for k, v in state.items()}
            msg = module.load_state_dict(state, strict=True)
            strict_report[key] = {'keys':len(state),'missing':msg.missing_keys,'unexpected':msg.unexpected_keys}
        return predictor, action_encoder, proprio_encoder, None, None, checkpoint.get('epoch', -1)
    old_hub, old_fetch, old_load = torch.hub.load, reference.fetch_checkpoint, reference.load_checkpoint_state_dict
    try:
        torch.hub.load = local_hub
        reference.fetch_checkpoint = local_fetch
        reference.load_checkpoint_state_dict = strict_load
        model = reference.init_module(folder=str(checkpoint_path.parent), checkpoint=checkpoint_path.name,
                                      model_kwargs=model_kwargs, device=torch.device(device),
                                      action_dim=stats['action_dim'], proprio_dim=stats['proprio_dim'],
                                      preprocessor=preprocessor, cfgs_data=config['model_kwargs']['data'],
                                      wrapper_kwargs=config['model_kwargs']['wrapper_kwargs'])
    finally:
        torch.hub.load, reference.fetch_checkpoint, reference.load_checkpoint_state_dict = old_hub, old_fetch, old_load
    model.eval().requires_grad_(False)
    return model, preprocessor, config, {'encoder_conversion':conversion_report,
         'encoder_missing':encoder_msg.missing_keys,'encoder_unexpected':encoder_msg.unexpected_keys,
         'strict_load':strict_report,'omitted_optional_heads':list(omitted_heads['architectures']),
         'unchanged_reference_classes':['DinoEncoder','VisionTransformerAdaLN','ProprioceptiveEmbedding','VideoWM','EncPredWM'],
         'encoder_interpolation_offset':base.interpolate_offset,'encoder_interpolation_antialias':base.interpolate_antialias,
         'config_sha256':hash_file(CONFIG),'statistics':stats}


def read_episode_zero():
    import torch
    # The archive was hash-verified during download. Recheck its receipt/size;
    # hash each bounded read here, rather than rereading a 1.67 GB archive.
    receipt = json.loads((ASSETS / 'D1.json').read_text())
    path = Path(receipt['destination']).resolve(strict=True)
    if not path.is_relative_to(SCRATCH) or path.stat().st_uid != os.getuid() or path.stat().st_size != receipt['actual_bytes']:
        raise RuntimeError('approved dataset missing/mismatched')
    tensors, hashes = {}, {}
    with zipfile.ZipFile(path) as archive:
        for key, member in {'images':'obses/episode_000.pth','states':'states.pth','actions':'actions.pth',
                            'door_locations':'door_locations.pth','wall_locations':'wall_locations.pth'}.items():
            name = 'wall_single/' + member
            if archive.getinfo(name).file_size > 32*1024**2:
                raise RuntimeError('bounded member limit exceeded')
            payload = archive.read(name)
            tensor = torch.load(io.BytesIO(payload), map_location='cpu', weights_only=True)
            tensors[key] = tensor if key=='images' else tensor[0].clone()
            hashes[name] = hashlib.sha256(payload).hexdigest()
    assert tensors['images'].shape == (51,3,224,224)
    assert tensors['actions'].shape == tensors['states'].shape == (50,2)
    return tensors, hashes
