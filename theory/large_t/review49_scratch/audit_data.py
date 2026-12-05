"""Read-only audit of Report 49 raw data and logical billing."""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
S = HERE.parent / "scratch49"
OLD = HERE.parent / "scratch47"
sys.path.insert(0, str(S))
import numpy as np
from common import analytic, obs
from cheb import propagate
from envtree import initial
from fasted import field
from fast32 import grid

TIMES = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16)
HEIGHTS = (0.3, 0.1, 0.03)
MODES = ("bulk", "surface", "response")


def stats(values):
    return values.mean(axis=0), values.std(axis=0, ddof=1) / np.sqrt(len(values))


def radial():
    parts = [np.load(S / f"fulltime{s}.npy") for s in range(4)]
    for s, values in enumerate(parts):
        assert values.shape == (1024, 2, 11)
        v = 2.309 * np.random.default_rng(49300 + s).normal(size=(25, 25))
        np.testing.assert_allclose(values[0], field(v, "evd"), atol=1e-13)
    draws = np.concatenate(parts)
    ref, se = stats(draws[:, 1])
    vol = np.load(S / "fulltime9.npy")
    assert vol.shape == (96, 2, 11)
    rng = np.random.default_rng(49309)
    v = 2.309 * rng.normal(size=(33, 33))
    np.testing.assert_allclose(vol[0], field(v, "evd") - field(v[4:-4, 4:-4], "evd"),
                               atol=1e-13)
    for name, values in (("25 ED P10", draws[:, 1]), ("25 ED P1", draws[:, 0]),
                         ("paired 33 minus 25", vol[:, 1])):
        print(name, len(values), *stats(values))
    ed = sum(float((S / name).read_text().split()[-1]) for name in
             ("fulltime0.log", "fulltime1.log", "timed2.log", "timed3.log")) / len(draws)
    cheb = float((S / "cheb.log").read_text().splitlines()[0].split()[-1]) / 512
    print("seconds per ED and Chebyshev field, and factor", ed, cheb, ed / cheb)
    with (S / "radial_comparisons.csv").open() as f:
        rows = list(csv.DictReader(f))
    hitsets = []
    wins, small, cheaper_wins, cheaper_small = [], [], [], []
    for j, t in enumerate(TIMES):
        hits = {}
        for r in rows:
            if float(r["t"]) != t:
                continue
            key = (r["scheme"], int(r["cap"]))
            marked = (t, *key)
            p, norm, prep, read = (float(r[k]) for k in ("estimate", "norm", "prep", "read"))
            err = p - ref[j]
            n = int((prep + read) / ed)
            assert abs(err - float(r["err"])) < 1e-12
            assert abs(n - float(r["EDfields"])) < 1
            holdout = draws[n:, 1, j].mean()
            prefix = draws[:n, 1, j].mean()
            if abs(p - holdout) < abs(prefix - holdout):
                wins.append(marked)
            if abs(err) < draws[:, 1, j].std(ddof=1) / np.sqrt(n):
                small.append(marked)
            n_cheb = int((prep + read) / cheb)
            if n_cheb < len(draws):
                holdout = draws[n_cheb:, 1, j].mean()
                prefix = draws[:n_cheb, 1, j].mean()
                if abs(p - holdout) < abs(prefix - holdout):
                    cheaper_wins.append(marked)
            if abs(err) < draws[:, 1, j].std(ddof=1) / np.sqrt(n_cheb):
                cheaper_small.append(marked)
            margin = abs(err) + 2 * se[j]
            if p >= 0 and norm > 0 and margin < 0.01:
                hits[key] = (prep + read, margin)
            if marked in ((8, "C", 16), (16, "F", 32)):
                print("key radial cell", marked, p, norm, r["P1"], margin,
                      (prep + read) / ed, (prep + read) / cheb)
        hitsets.append({k for k, v in hits.items() if v[1] < 0.001})
        print("passing 1e-3", t, sorted(hitsets[-1]), "cheapest 1e-2",
              min(hits, key=hits.get, default=None), "cheapest 1e-3",
              min(hitsets[-1], key=hits.get, default=None))
    print("common passing profile repeated at times 1–8", set.intersection(*hitsets[:8]))
    print("ED-priced", len(rows), "cells, wins", wins, "below field SD scale", small)
    print("Chebyshev-priced ED-outcome illustration", cheaper_wins, cheaper_small)
    controls = np.load(S / "controls.npy")
    assert controls.shape == (5, 512, 2, 11)
    for j in (7, 10):
        c = controls[:, :, 1, j]
        print("untruncated controls", TIMES[j], *stats(c.T))
        print("step, clip, Hermite at C", *stats(np.diff(c[:4], axis=0).T))
    v = 2.309 * np.random.default_rng(49752).normal(size=(105, 105))
    pairs = np.load(S / "large.npy")
    assert pairs.shape == (256, 2, 2, 11)
    for sample, potential in zip(pairs[0], (v, v[40:-40, 40:-40])):
        np.testing.assert_allclose(sample, propagate(potential), atol=1e-13)
    change, change_se = stats(pairs[:, 0, 1, :] - pairs[:, 1, 1, :])
    for j in (7, 8, 9, 10):
        print("large paired", TIMES[j], change[j], change_se[j])
    print("large combined time 16", ref[-1] + change[-1], np.hypot(se[-1], change_se[-1]))


def record(path):
    return json.loads(path.read_text())


def tree():
    ref16 = np.load(OLD / "ref.npy")[:, 1, :]
    assert len(ref16) == 4096
    v = 2.309 * np.random.default_rng(47001).normal(size=(16, 16))
    np.testing.assert_allclose(ref16[0], analytic(v, HEIGHTS), atol=1e-13)
    direct = np.load(S / "ref32.npy")
    pair = np.load(S / "cv9.npy")
    reduced = np.concatenate([np.load(S / f"cv{i}.npy") for i in range(4)])
    assert direct.shape == pair.shape == (256, 3) and reduced.shape == (4096, 3)
    v = 2.309 * np.random.default_rng(49732).normal(size=(32, 32))
    np.testing.assert_allclose(direct[0], analytic(v, HEIGHTS), atol=1e-13)
    np.testing.assert_allclose(pair[0], [grid(v, b) for b in HEIGHTS], atol=1e-13)
    v = 2.309 * np.random.default_rng(49832).normal(size=(32, 32))
    np.testing.assert_allclose(reduced[0], [grid(v, b) for b in HEIGHTS], atol=1e-13)
    coarse, coarse_se = stats(reduced)
    delta, delta_se = stats(direct - pair)
    print("16 direct", *stats(ref16))
    print("32 direct", *stats(direct))
    print("32 correction", delta, delta_se)
    print("32 composite", coarse + delta, np.hypot(coarse_se, delta_se))
    old_response = {(int(r[0]), r[1]): r[6] for r in np.loadtxt(OLD / "pilot.log")}
    unsafeguarded = [record(f) for f in S.glob("env_16_*.json")]
    assert len(unsafeguarded) == 27
    unprotected_wins = []
    for row in unsafeguarded:
        mean = ref16[:, HEIGHTS.index(row["b"])].mean()
        if abs(row["data"][-1]["est"] - mean) < abs(row["plain"] - mean):
            unprotected_wins.append((row["mode"], row["n"], row["b"]))
    print("unprotected wins", sorted(unprotected_wins))
    for N, ref in ((16, stats(ref16)[0]), (32, coarse + delta)):
        wins, direct_wins, improved, one_sd = [], [], [], []
        max_test_residual = 0
        for n in (4, 8, 16):
            for j, b in enumerate(HEIGHTS):
                m = int(np.ceil(64 / b))
                for mode in MODES:
                    key = (mode, n, b)
                    row = record(S / f"safe_{N}_{n}_{b}_{mode}.json")
                    target_values = np.load(S / f"design_{N}_{b}.npy")
                    assert len(target_values) == 32
                    np.testing.assert_allclose(row["target"], target_values.mean(), atol=1e-13)
                    proposals = row["data"]
                    seeded, charge = initial(n, b, mode, 2 * (N.bit_length() - 1))
                    expected_seed = sum(len(rule[0])**2 for rule in seeded[:-1]) if mode == "response" else 0
                    assert expected_seed == charge
                    for prop in proposals:
                        counts = [n] + [stage[1] for stage in prop["local"]]
                        assert len(counts) == len(seeded)
                        assert [w**2 for w in counts[:-1]] == [a[0] for a in prop["local"]]
                        assert counts[-1]**2 == prop["root"]
                        assert all(len(stage[3]["E"]) == len(stage[3]["sib"]) == n
                                   for stage in prop["local"])
                        train = n * sum(w**2 for w in counts[:-1])
                        charge += train + m * counts[-1]**2
                        assert charge == prop["charge"] and train == prop["pilots"]
                        max_test_residual = max(max_test_residual,
                                                max(stage[2] for stage in prop["local"]))
                    assert charge + len(target_values) * m == row["q"]
                    scores = [abs(p["est"] - row["target"]) for p in proposals]
                    assert all(new < old - 0.001 for old, new in zip(scores[:-2], scores[1:-1]))
                    assert scores[-1] >= scores[-2] - 0.001 and row["est"] == proposals[-2]["est"]
                    complete, tail = divmod(row["q"], m)
                    values = np.load(S / f"safeplain_{N}_{n}_{b}_{mode}.npy")
                    assert len(values) == complete
                    if tail:
                        rng = np.random.default_rng(47909 + n + round(100 * b))
                        rng.normal(size=(complete, N, N))
                        indices = (np.arange(tail) * m // tail + rng.integers(m)) % m
                        tail_value = obs(2.309 * rng.normal(size=(N, N)), b, indices)
                        assert abs(row["tail"] - tail_value) < 2e-10
                    else:
                        tail_value = 0
                    plain = (values.sum() + tail_value * tail / m) / (complete + tail / m)
                    assert abs(plain - row["plain"]) < 2e-10
                    if abs(row["est"] - ref[j]) < abs(plain - ref[j]):
                        wins.append(key)
                    if N == 32:
                        if abs(row["est"] - direct.mean(0)[j]) < abs(plain - direct.mean(0)[j]):
                            direct_wins.append(key)
                        continue
                    if abs(row["est"] - ref[j]) < ref16[:, j].std(ddof=1) / np.sqrt(row["q"] / m):
                        one_sd.append(key)
                    old = (old_response[n, b] if mode == "response" else
                           np.load(OLD / f"patch_{mode}_{n}.npz")["tree"][j])
                    ratio = abs((row["est"] - ref[j]) / (old - ref[j]))
                    if ratio < 1:
                        improved.append(key)
                    if mode == "response" and n == 16:
                        print("response cap 16", b, ratio, row["q"])
        print("wins, direct-only wins, one-SD, improved, max local residual", N,
              wins, direct_wins, one_sd, len(improved), max_test_residual)
    for n in (4, 8):
        rows = [json.loads(line) for line in (S / f"repeat_{n}.jsonl").read_text().splitlines()]
        assert len(rows) == 8
        tree_vals, plain_vals = [], []
        for r in rows:
            scores = [abs(x - r["design"]) for x in r["sweeps"]]
            assert all(new < old - 0.001 for old, new in zip(scores[:-2], scores[1:-1]))
            assert scores[-1] >= scores[-2] - 0.001 and r["best"] == r["sweeps"][-2]
            m = int(np.ceil(64 / 0.03))
            complete, partial = divmod(r["charge"], m)
            plain = np.load(S / f"repeatplain_{n}_{r['rep']}.npy")
            assert len(plain) == complete
            np.testing.assert_allclose(r["plain"], (plain.sum() + partial / m * r["tail"]) /
                                       (complete + partial / m), atol=1e-13)
            tree_vals.append(r["best"])
            plain_vals.append(r["plain"])
        err = np.array([tree_vals, plain_vals]) - ref16[:, 2].mean()
        rms = np.sqrt((err**2).mean(axis=1))
        print("repeat cap", n, "RMS", rms, "ratio", rms[0] / rms[1],
              "wins", sum(abs(err[0]) < abs(err[1])))


def edges():
    for prof in ("C", "F"):
        first = "angular_C_16_0.25" if prof == "C" else "stable_F_20_0.25"
        baseline = [json.loads(line) for fname in (first, f"later_{prof}")
                    for line in (S / f"{fname}.jsonl").read_text().splitlines()]
        rows = [json.loads(line) for line in (S / f"edges_{prof}.jsonl").read_text().splitlines()]
        for row in rows:
            original = next(r for r in baseline if r["t"] == row["t"] and r["cap"] == 16)
            np.testing.assert_allclose(row["ratio"], original["P10"], atol=1e-13)
            for r in (3, 6, 9, 11):
                d = row["det"][r - 1]
                e = row["normal"][r - 1]
                print("edge", prof, row["t"], r, *(
                    tuple(d[k][tag]["max"] for tag in ("edge", "corner")) for k in ("D", "chi")),
                    "norm chi", tuple(e["chi"][tag]["max"] for tag in ("edge", "corner")))
            if row["t"] == 8:
                print("edge fractions", prof, row["edge_fraction"]["6"])
    for row in map(json.loads, (HERE / "tie_C.jsonl").read_text().splitlines()):
        old = next(r for r in map(json.loads, (S / "tie_C.jsonl").read_text().splitlines())
                   if (r["t"], r["start"]) == (row["t"], row["start"]))
        np.testing.assert_allclose(row["P10"], old["P10"], atol=1e-13)


if __name__ == "__main__":
    np.set_printoptions(precision=12)
    radial()
    tree()
    edges()
