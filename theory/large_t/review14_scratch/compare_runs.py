"""Compare proof data with the original logs, ignoring elapsed wall time."""
import json
import re
from ast import literal_eval
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent
original = here.parent / "scratch14"


def lines(path):
    return [s for s in path.read_text().splitlines() if not s.startswith("seconds")]


def untimed(line):
    return re.sub(r"\s+[Ss]econds\s+[\d.]+\s*$", "", line)


def clean(path):
    result = []
    for line in lines(path):
        prefix, marker, bins = untimed(line).partition(" bins ")
        # The fit prints tuple syntax, and the frozen JSON check prints lists.
        result.append(prefix + marker + json.dumps(literal_eval(bins)) if marker else prefix)
    return result


for name in ("walk14", "pivot14", "threshold14", "obstruction14", "rank14",
             "floor14", "bands14", "boole14", "matrix14", "dos14",
             "front14", "checks14", "window14", "far14"):
    saved = clean(original / f"{name}.out")
    assert clean(here / f"{name}.fresh") == saved, name
    print(name, "match")

for name, saved in [("boole14", "boole14_recheck"), ("matrix14", "matrix_check")]:
    assert clean(here / f"{name}.fresh") == clean(original / f"{saved}.out"), name

assert (here / "author" / "bands14.json").read_bytes() == (original / "bands14.json").read_bytes()
print("bands14.json identical")

returns = [clean(here / f"return_{w}.fresh")[0] for w in ["2309","4","6","8","10"]]
assert returns == clean(original / "verify_return.out")
(here / "author" / "verify_return.out").write_text("\n".join(returns) + "\n")
print("return witnesses match")

currents = [line for w in ["2.309","4","6","8","10"] for line in clean(here / f"current_{w}.fresh")]
assert currents == clean(original / "verify_current.out")
(here / "author" / "verify_current.out").write_text("\n".join(currents) + "\n")
print("current witnesses match")

barrier_reports = [original / f"barrier_{name}.out" for name in ("poly","edge")]
checks = [line for fn in barrier_reports for line in clean(fn) if line.startswith("time ")]
expected = {Fraction(t.split()[1]):t for t in checks}
for path in sorted(here.glob("barrier_*.fresh")):
    t = Fraction(path.stem.removeprefix("barrier_"))
    assert clean(path) == [expected[t]], t
assert len(list(here.glob("barrier_*.fresh"))) == len(expected)
print("all barrier certificates match")

for name in ("walk14", "pivot14", "threshold14", "floor14", "boole14",
             "matrix14", "front14", "far14"):
    (here / "author" / f"{name}.out").write_bytes((here / f"{name}.fresh").read_bytes())

for group, path in zip(("poly","edge"), barrier_reports):
    fresh = {Fraction(p.stem.removeprefix("barrier_")):clean(p)[0]
             for p in here.glob("barrier_*.fresh")}
    source = [line for line in clean(path) if line.startswith("time ")]
    output = [fresh[Fraction(line.split()[1])] for line in source]
    (here / "author" / f"barrier_{group}.out").write_text("\n".join(output) + "\n")
