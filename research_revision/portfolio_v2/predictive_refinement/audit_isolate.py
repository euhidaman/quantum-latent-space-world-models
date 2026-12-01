"""Final bounded replay factor isolation; not new research fitting or acceptance."""
import json
import os
import platform
import time
import numpy as np
import torch
import refine
import replay
from audit_process import transition
from io_guard import main, OUT, deadline, validate_target, sha


def run():
    torch.set_num_threads(1)
    pm, pr = validate_target()
    artifact = pr["artifact"]
    assert sha(artifact["path"]) == artifact["sha256"]
    with np.load(artifact["path"], allow_pickle=False) as f:
        data = {k: f[k] for k in f.files}
    output, comparisons = {}, []
    log = (OUT/"factor_events.jsonl").open("x")

    def emit(item):
        log.write(json.dumps(item, allow_nan=False)+"\n")
        log.flush()
        os.fsync(log.fileno())

    emit(dict(event="environment", platform=platform.platform(),
              torch_version=torch.__version__, numpy_version=np.__version__,
              torch_configuration=torch.__config__.show(),
              threads=torch.get_num_threads()))
    bits = np.array([[(x//2**(7-j)) % 2 for j in range(8)]
                     for x in range(256)])
    for t in (4, 5):
        deadline()
        initial = [data[f"generic_initial_{k}"][t] for k in range(8)]
        saved_pre = data["generic_pre"][t]
        rebuilt_pre, adjoint, forward = [], [], []
        for row, (seed, episode, gap) in enumerate(data["case_ids"]):
            i, j = data["actions"][row, t]
            sensor = bits[:, i] if t % 2 == 0 else bits[:, i] ^ bits[:, j]
            like = (np.where(sensor == data["observed"][row, t], .9, .1)
                    if data["mask"][row, t] else np.ones(256))
            pre = transition(data["generic_posterior"][row, t-1],
                             8, (i, j), .8)*like
            rebuilt_pre.append(pre/pre.sum())
            plans = refine.probe_plans(8, int(seed), int(episode), t)
            assert np.array_equal(plans, data["probe_plans"][t, row])
            adjoint.append(refine.query_operators(8, plans))
            forward.append(replay.operators_from_forward(8, plans))
        rebuilt_pre = np.stack(rebuilt_pre)
        adjoint, forward = np.stack(adjoint), np.stack(forward)
        for label, value in (("saved_pre", saved_pre), ("rebuilt_pre", rebuilt_pre),
                             ("adjoint", adjoint), ("forward", forward)):
            output[f"t{t}_{label}"] = value
        emit(dict(event="inputs", t=t,
                  pre_max=float(np.max(abs(saved_pre-rebuilt_pre))),
                  operator_max=float(np.max(abs(adjoint-forward)))))
        for inputs, pre, ops in (("saved", saved_pre, adjoint),
                                 ("independent", rebuilt_pre, forward)):
            for solver, method in (("producer", refine.run),
                                   ("manual", replay.run)):
                deadline()
                result = method(initial, pre, ops, "generic")
                prefix = f"t{t}_{inputs}_{solver}"
                for name in ("q", "curves", "gradient_norms",
                             "best_step", "frozen_at"):
                    output[prefix+"_"+name] = result[name]
                for k, core in enumerate(result["cores"]):
                    output[prefix+f"_core{k}"] = core
                item = dict(
                    event="comparison", t=t, inputs=inputs, solver=solver,
                    q_max=float(np.max(abs(result["q"]-
                                          data["generic_posterior"][:, t]))),
                    curve_max=float(np.max(abs(result["curves"]-
                                              data["generic_curves"][t]))),
                    norm_max=float(np.max(abs(result["gradient_norms"]-
                                             data["generic_gradient_norms"][t]))),
                    best_step_disagreements=int(np.count_nonzero(
                        result["best_step"] != data["generic_best_step"][t])),
                    freeze_disagreements=int(np.count_nonzero(
                        result["frozen_at"] != data["generic_frozen_at"][t])),
                    seconds=result["elapsed_seconds"])
                comparisons.append(item)
                emit(item)
    path = OUT/"factor_isolation.npz"
    np.savez(path, **output)
    emit(dict(event="artifact", path=str(path), sha256=sha(path)))
    log.close()
    return dict(comparisons=comparisons,
                research_correctness_gate_remains_failed=True,
                scope="Two fixed local batches; no threshold change, new research "
                      "trajectory, optimizer tuning or automatic acceptance",
                artifact=dict(path=str(path), sha256=sha(path)))


if __name__ == "__main__":
    main(run)
