#!/usr/bin/env python3
"""Extract compact per-cell data for the atlas page from bench/eval_cells.csv and the reference."""
import csv, json, re, math, collections, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bench")
TS = [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256]
WS = [1, 2, 4, 8, 16]; RS = [0, 3, 10]
def sig(x, n=3):
    if x is None: return None
    if x == 0: return 0
    return float(f"{x:.{n-1}e}")
prim = {}
for l in open(os.path.join(B, "EVAL.md")):
    if l.startswith("Primary variants"):
        prim = dict(re.findall(r"(M\d+)=`([^`]*)`", l))
# reference
ref = {}
for r in csv.DictReader(open(os.path.join(B, "reference", "reference.csv"))):
    if r["init"].strip() != "A" or (r.get("dist") or "uniform").strip() != "uniform": continue
    try: k = (float(r["W"]), int(float(r["R"])), float(r["t"]))
    except ValueError: continue
    ref[k] = (float(r["P_esc"]), float(r["lo"]), float(r["hi"]))
def grid(): return {f"{W}|{R}": [None] * len(TS) for W in WS for R in RS}
out = {"ts": TS, "ws": WS, "rs": RS, "ref": {"p": grid(), "lo": grid(), "hi": grid()}, "m": {}}
for (W, R, t), (P, lo, hi) in ref.items():
    if t in TS and W in WS and R in RS:
        j = TS.index(t); k = f"{int(W)}|{R}"
        out["ref"]["p"][k][j] = round(P, 5); out["ref"]["lo"][k][j] = round(max(lo, 0), 5); out["ref"]["hi"][k][j] = round(min(hi, 1), 5)
cells = [c for c in csv.DictReader(open(os.path.join(B, "eval_cells.csv"))) if c["init"] == "A"]
by = collections.defaultdict(list)
for c in cells: by[c["method"][:3]].append(c)
for m, cs in sorted(by.items()):
    d = {"variant": prim.get(m) if prim.get(m) != "None" else None, "p": grid(), "e": grid(), "cd": grid(), "cp": grid()}
    for c in cs:
        W, R, t = float(c["W"]), int(c["R"]), float(c["t"])
        if t not in TS or W not in WS or R not in RS: continue
        j = TS.index(t); k = f"{int(W)}|{R}"
        if c["variant"] == prim.get(m) and c["P"] not in ("", None):
            P = float(c["P"])
            d["p"][k][j] = round(P, 4) if abs(P) < 1e4 else sig(P, 3)
            d["e"][k][j] = sig(float(c["err"]), 2)
        if c["cert"] == "True" and c["cert_ok"] == "True":
            lo, hi = float(c["lo"]), float(c["hi"]); w = max(hi - lo, 0.0)
            key = "cd" if c["bound_type"].strip() == "rigorous" else ("cp" if c["bound_type"].startswith("rigorous-prob") else None)
            if key and (d[key][k][j] is None or w < d[key][k][j][1]):
                d[key][k][j] = [round(max(min((lo + hi) / 2, 1), 0), 5), sig(min(w, 1.0), 3)]
    # drop empty grids
    for key in ("p", "e", "cd", "cp"):
        d[key] = {k: v for k, v in d[key].items() if any(x is not None for x in v)}
    out["m"][m] = d
# M01 = the reference itself
d = {"variant": "reference", "p": {}, "e": {}, "cd": {}, "cp": {}}
for k in out["ref"]["p"]:
    P, lo, hi = out["ref"]["p"][k], out["ref"]["lo"][k], out["ref"]["hi"][k]
    d["p"][k] = P; d["cp"][k] = [None if p is None else [round((l + h) / 2, 5), sig(h - l, 3)] for p, l, h in zip(P, lo, hi)]
out["m"]["M01"] = d
s = json.dumps(out, separators=(",", ":"))
open("data.json", "w").write(s)
print(len(s), "bytes;", sorted(out["m"].keys()))
print({m: (len(d["p"]), len(d["cd"]), len(d["cp"])) for m, d in out["m"].items()})
