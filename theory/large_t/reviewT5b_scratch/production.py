"""Run the production command, retaining each node of the energy quadrature."""
import sys
import runpy
from pathlib import Path

src = Path(__file__).resolve().parents[1] / "scratch32"
sys.path.insert(0, str(src))
path = src / "riccati32.py"

def log_return(frame, event, result):
    if (event == "return" and frame.f_code.co_filename == str(path)
        and frame.f_code.co_name == "density" and result is not None):
        print(f"energy {frame.f_locals['E']:.15g} log_mass {result[0]:.15g}", flush=True)

sys.setprofile(log_return)
runpy.run_path(str(path), run_name="__main__")
