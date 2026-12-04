"""Produce the missing W=8, t=256 comparison with M01's compact propagator."""

import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "M01_reference_mc"))
import reference_mc


if __name__ == "__main__":
    # M01's driver writes its output relative to HERE. All writes stay local.
    reference_mc.HERE = HERE
    reference_mc.run_compact(8, [256], 32, 230, 96, 4)
