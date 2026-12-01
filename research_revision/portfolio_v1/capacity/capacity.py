"""Exact population information diagnostic; only execute inside reviewed Slurm job."""
import collections
import decimal
import hashlib
import json
import os
from pathlib import Path
import resource
import sys
import time

import numpy as np

START = time.monotonic()


def deadline():
    if time.monotonic() - START > 50:
        raise RuntimeError("Frozen 50 second runner deadline")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Intervals:
    """Endpoints use explicit contexts; no implicit default-context arithmetic."""
    def __init__(self, precision):
        self.near = decimal.Context(prec=precision, rounding=decimal.ROUND_HALF_EVEN)
        self.down = decimal.Context(prec=precision, rounding=decimal.ROUND_FLOOR)
        self.up = decimal.Context(prec=precision, rounding=decimal.ROUND_CEILING)
        self.cache = {}

    def log(self, n):
        assert isinstance(n, int) and n > 0
        if n == 1:
            return (decimal.Decimal(0),) * 2
        if n not in self.cache:
            # Decimal ln is correctly rounded to nearest, irrespective of context
            # rounding. Adjacent representables enclose its exact real value.
            x = self.near.ln(decimal.Decimal(n))
            self.cache[n] = self.near.next_minus(x), self.near.next_plus(x)
        return self.cache[n]

    def add(self, a, b):
        return self.down.add(a[0], b[0]), self.up.add(a[1], b[1])

    def sub(self, a, b):
        return self.down.subtract(a[0], b[1]), self.up.subtract(a[1], b[0])

    def scale(self, a, positive_integer):
        assert positive_integer >= 0
        n = decimal.Decimal(positive_integer)
        return self.down.multiply(a[0], n), self.up.multiply(a[1], n)

    def divide(self, a, positive_integer):
        assert positive_integer > 0
        n = decimal.Decimal(positive_integer)
        return self.down.divide(a[0], n), self.up.divide(a[1], n)

    def entropy(self, counts, denominator):
        assert sum(counts) == denominator
        total = (decimal.Decimal(0),) * 2
        for n, multiplicity in collections.Counter(counts).items():
            if n:
                total = self.add(total, self.scale(self.log(n), n * multiplicity))
        return self.sub(self.log(denominator), self.divide(total, denominator))


def margins(counts, side):
    assert len(counts) == side * side
    rows = [sum(counts[i * side:(i + 1) * side]) for i in range(side)]
    cols = [sum(counts[i::side]) for i in range(side)]
    return rows, cols


def entropy_mi(counts, side, denominator, iv):
    rows, cols = margins(counts, side)
    return iv.sub(iv.add(iv.entropy(rows, denominator),
                         iv.entropy(cols, denominator)),
                  iv.entropy(counts, denominator))


def ratio_mi(counts, side, denominator, iv):
    # Separate reduction: sum p(h,f) log[p(h,f)/(p(h)p(f))].
    rows, cols = margins(counts, side)
    patterns = collections.Counter((n, rows[k // side], cols[k % side])
                                   for k, n in enumerate(counts) if n)
    result = (decimal.Decimal(0),) * 2
    for (n, row, col), multiplicity in patterns.items():
        log_ratio = iv.sub(iv.add(iv.log(n), iv.log(denominator)),
                           iv.add(iv.log(row), iv.log(col)))
        result = iv.add(result, iv.scale(log_ratio, n * multiplicity))
    return iv.divide(result, denominator)


def integer_distribution(length, noisy=True):
    # Eight-state quotient, transition followed by emission, lexicographic words.
    den_step = 800 if noisy else 10
    vectors = [[1] * 8]
    for _ in range(length):
        following = []
        for b in vectors:
            moved = [0] * 8
            for x in range(4):
                for v in range(2):
                    for vv, weight in ((v, 9), (1 - v, 1)):
                        xx = (x + 2 * vv - 1) % 4
                        moved[2 * xx + vv] += weight * b[2 * x + v]
            for y in range(4):
                following.append([n * ((77 if y == j // 2 else 1) if noisy
                                        else int(y == j // 2))
                                  for j, n in enumerate(moved)])
        vectors = following
        deadline()
    counts = [sum(v) for v in vectors]
    denominator = 8 * den_step ** length
    assert all(isinstance(n, int) and n >= 0 for n in counts)
    assert sum(counts) == denominator
    return counts, denominator


def float_distribution(length):
    # Independent physical 16-state model with dense NumPy row-vector algebra.
    states = [(x, velocity) for x in range(8) for velocity in (-1, 1)]
    transition = np.zeros((16, 16))
    for old, (x, velocity) in enumerate(states):
        for new, (xx, vv) in enumerate(states):
            if xx == (x + vv) % 8:
                transition[old, new] = .9 if velocity == vv else .1
    emission = np.array([[.95 * (y == x % 4) + .05 / 4
                          for x, _ in states] for y in range(4)])
    np.testing.assert_allclose(transition.sum(1), 1, atol=1e-15, rtol=0)
    np.testing.assert_allclose(np.full(16, 1 / 16) @ transition,
                               1 / 16, atol=1e-15, rtol=0)
    b = np.full((1, 16), 1 / 16)
    for _ in range(length):
        b = ((b @ transition)[:, None, :] * emission[None, :, :]).reshape(-1, 16)
        deadline()
    return b.sum(1)


def physical_integer_distribution(length):
    """Independent 16-state physical model, exact dense outcome matrices."""
    states = [(x, v) for x in range(8) for v in (-1, 1)]
    matrices = []
    for symbol in range(4):
        matrix = [[0] * 16 for _ in states]
        for old, (x, v) in enumerate(states):
            for new, (xx, vv) in enumerate(states):
                if xx == (x + vv) % 8:
                    matrix[old][new] = (9 if v == vv else 1) * (77 if symbol == xx % 4 else 1)
        matrices.append(matrix)
    # Sparse edges derived from dense physical matrices, not quotient formulas.
    edges = [[(old, new, n) for old, row in enumerate(matrix)
              for new, n in enumerate(row) if n] for matrix in matrices]
    vectors = [[1] * 16]
    for _ in range(length):
        following = []
        for b in vectors:
            for edge in edges:
                next_b = [0] * 16
                for old, new, weight in edge:
                    next_b[new] += b[old] * weight
                following.append(next_b)
        vectors = following
        deadline()
    return [sum(v) for v in vectors], 16 * 800 ** length


def fixture_checks(iv):
    zero = decimal.Decimal(0)
    for counts, expected in (([1, 1, 1, 1], (zero, zero)),
                              ([2, 0, 0, 2], iv.log(2)),
                              ([4, 0, 0, 0], (zero, zero))):
        for reduce in (entropy_mi, ratio_mi):
            value = reduce(counts, 2, 4, iv)
            assert value[0] <= expected[1] and value[1] >= expected[0]
    assert iv.log(1) == (zero, zero)
    assert iv.log(3)[0] < iv.log(3)[1]
    counts, denominator = integer_distribution(4, noisy=False)
    fixture = entropy_mi(counts, 16, denominator, iv)
    binary_entropy = iv.entropy([9, 1], 10)
    expected = iv.sub(iv.log(8), iv.scale(binary_entropy, 2))
    assert fixture[0] <= expected[1] and fixture[1] >= expected[0]
    return True


def serialize(interval):
    return [str(x) for x in interval]


def summarize(interval, iv):
    # Strict comparisons use Decimal endpoints, never float conversion.
    excluded = [d for d in (2, 3, 4, 8) if interval[0] > iv.log(d)[1]]
    return {"mi_interval_nats": serialize(interval),
            "interval_width_upper": str(iv.up.subtract(interval[1], interval[0])),
            "exact_d3_excluded": interval[0] > iv.log(3)[1],
            "dimension_lower_bound": max([1] + [d + 1 for d in excluded]),
            "tested_excluded_dimensions": excluded}


def produce(out):
    iv = Intervals(80)
    fixture_checks(iv)
    rows, saved = [], {}
    last = decimal.Decimal(0)
    for length in (1, 2, 3, 4):
        counts, denominator = integer_distribution(2 * length)
        single, single_den = integer_distribution(length)
        r, c = margins(counts, 4 ** length)
        assert r == c == [n * (denominator // single_den) for n in single]
        assert min(counts) > 0
        value = entropy_mi(counts, 4 ** length, denominator, iv)
        assert value[1] >= last and value[1] >= 0 and value[0] <= iv.log(8)[1]
        last = value[0]
        saved[str(length)] = {"counts": counts, "denominator": denominator}
        rows.append({"L": length, **summarize(value, iv)})
        deadline()
    path = out / "exact_words.json"
    path.write_text(json.dumps(saved, separators=(",", ":")))
    return {"rows": rows, "primary_L": 4,
            "primary": rows[-1],
            "threshold_intervals": {str(d): serialize(iv.log(d)) for d in (2, 3, 4, 8)},
            "exact_words": {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size},
            "checks": {"fixtures": True, "exact_mass": True, "exact_marginal_stationarity": True}}


def audit(m):
    target = m["target"]
    for key in ("manifest", "report", "allocation", "accounting"):
        assert sha(target[key]["path"]) == target[key]["sha256"]
    report = json.loads(Path(target["report"]["path"]).read_text())
    assert report["job_id"] == target["job_id"] and report["status"] == "passed"
    assert report["manifest_sha256"] == target["manifest"]["sha256"]
    allocation = json.loads(Path(target["allocation"]["path"]).read_text())
    assert allocation["status"] == "passed"
    assert str(allocation["job_id"]) == target["job_id"]
    assert allocation["manifest_sha256"] == target["manifest"]["sha256"]
    fields = json.loads(Path(target["accounting"]["path"]).read_text())["sacct_stdout"].strip().split("|")
    assert fields[0] == target["job_id"] and fields[1] == "euhid"
    assert fields[2] == "rrg-lajoiepy_cpu" and fields[3] in ("cpubase_bycore_b1", "cpubackfill")
    assert fields[4] == "COMPLETED" and fields[6] == "1" and fields[8] == "0:0"
    producer_manifest = json.loads(Path(target["manifest"]["path"]).read_text())
    expected_out = Path(producer_manifest["output_directory"])
    assert expected_out.resolve() == expected_out
    assert {a["path"] for a in report["created_files"]} == {
        str(expected_out / "dependencies.json"), str(expected_out / "exact_words.json")}
    assert len(report["created_files"]) == 2
    for asset in report["created_files"]:
        assert sha(asset["path"]) == asset["sha256"] and Path(asset["path"]).stat().st_size == asset["bytes"]
    result = report["analysis"]
    asset = result["exact_words"]
    assert sha(asset["path"]) == asset["sha256"]
    assert Path(asset["path"]).stat().st_size == asset["bytes"]
    saved = json.loads(Path(asset["path"]).read_text())
    assert asset["path"] == str(expected_out / "exact_words.json")
    assert set(saved) == {"1", "2", "3", "4"}
    assert len(result["rows"]) == 4
    iv = Intervals(100)
    fixture_checks(iv)
    max_p, max_mi, rows = 0, 0, []
    for length, original in zip((1, 2, 3, 4), result["rows"]):
        item = saved[str(length)]
        counts, denominator = item["counts"], item["denominator"]
        assert original["L"] == length and denominator == 8 * 800 ** (2 * length)
        assert sum(counts) == denominator and min(counts) > 0
        side = 4 ** length
        r, c = margins(counts, side)
        single, single_den = integer_distribution(length)
        assert r == c == [n * (denominator // single_den) for n in single]
        physical_counts, physical_denominator = physical_integer_distribution(2 * length)
        assert physical_denominator == 2 * denominator
        assert physical_counts == [2 * n for n in counts]
        probability = float_distribution(2 * length).reshape(side, side)
        exact_float = np.array(counts, dtype=np.float64).reshape(side, side) / float(denominator)
        difference = float(np.max(abs(probability - exact_float)))
        assert difference < 1e-13
        max_p = max(max_p, difference)
        pr, pc = probability.sum(1), probability.sum(0)
        mi_float = float(np.sum(probability * np.log(probability / (pr[:, None] * pc[None, :]))))
        interval = ratio_mi(counts, side, denominator, iv)
        old = tuple(decimal.Decimal(v) for v in original["mi_interval_nats"])
        assert interval[0] <= old[1] and interval[1] >= old[0]
        assert iv.up.subtract(interval[1], interval[0]) < decimal.Decimal("1e-90")
        diff_mi = abs(mi_float - float(interval[0]))
        assert diff_mi < 1e-11
        max_mi = max(max_mi, diff_mi)
        value = summarize(interval, iv)
        assert value["exact_d3_excluded"] == original["exact_d3_excluded"]
        assert value["dimension_lower_bound"] == original["dimension_lower_bound"]
        rows.append({"L": length, **value, "float_mi": mi_float})
        deadline()
    assert result["primary_L"] == 4 and result["primary"] == result["rows"][-1]
    for d in (2, 3, 4, 8):
        old = [decimal.Decimal(v) for v in result["threshold_intervals"][str(d)]]
        new = iv.log(d)
        assert old[0] <= new[1] and old[1] >= new[0]
    return {"rows": rows, "maximum_probability_difference": max_p,
            "maximum_float_information_difference": max_mi,
            "independent_physical_states": 16, "direct_ratio_precision": 100,
            "primary_d3_excluded": rows[-1]["exact_d3_excluded"],
            "checks": {"fixtures": True, "exact_mass": True, "exact_physical_integer_replay": True,
                       "independent_probability_replay": True,
                       "overlapping_directed_intervals": True, "same_primary_verdict": True}}


def main():
    root = Path(__file__).resolve().parent
    m = json.loads((root / "manifest.json").read_text())
    out = Path(m["output_directory"])
    assert out.resolve() == out and out.is_relative_to(Path("/scratch/euhid/qiwm_nibi"))
    for filename, digest in m["sha256"].items():
        assert sha(root / filename) == digest
    assert sha(m["declared_process"]["path"]) == m["declared_process"]["sha256"]
    analysis = produce(out) if m["task"] == "produce" else audit(m)
    report = {"status": "passed", "job_id": os.environ["SLURM_JOB_ID"],
              "manifest_sha256": sha(root / "manifest.json"), "analysis": analysis,
              "elapsed_seconds": time.monotonic() - START,
              "max_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "arithmetic": {"python": sys.version, "decimal": decimal.__version__,
                             "libmpdec": decimal.__libmpdec_version__, "numpy": np.__version__}}
    report["created_files"] = [{"path": str(p), "sha256": sha(p), "bytes": p.stat().st_size}
                               for p in out.iterdir() if p.is_file()]
    (out / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False))
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
