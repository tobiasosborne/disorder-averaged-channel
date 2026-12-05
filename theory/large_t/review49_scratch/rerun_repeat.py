"""Rerun the first archived fresh cap-4 design in the referee directory."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
S = HERE.parent / "scratch49"
sys.path.insert(0, str(S))
import repeat

repeat.D = HERE
result = repeat.run(4, 1)
archive = json.loads((S / "repeat_4.jsonl").read_text().splitlines()[0])
assert archive["charge"] == result["charge"]
assert all(abs(archive[name] - result[name]) < 1e-10
           for name in ("best", "design", "plain", "tail"))
assert len(archive["sweeps"]) == len(result["sweeps"])
assert all(abs(a - b) < 1e-10 for a, b in zip(archive["sweeps"], result["sweeps"]))
print(json.dumps(result), flush=True)
