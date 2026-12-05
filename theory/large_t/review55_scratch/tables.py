"""Regenerate all reported summary CSVs from the indexed archived field arrays."""
from pathlib import Path
import tempfile
import os
import sys
import csv
root = Path(__file__).resolve().parent
src = root.parent / "scratch55"
sys.path.insert(0,str(src))
import analyze
loader = analyze.load
analyze.load = lambda folder,key,count=None: loader(src / folder,key,count)
with tempfile.TemporaryDirectory(dir=root) as temp:
    os.chdir(temp)
    with open(os.devnull, "w") as quiet:
        from contextlib import redirect_stdout
        with redirect_stdout(quiet):
            analyze.benchmark((48,32,24))
            analyze.bands(12,6)
            analyze.continuum(32)
            analyze.fixed_energy(12,8)
    for path in sorted(Path.cwd().glob("*.csv")):
        with path.open() as actual,(src/path.name).open() as reference:
            delta=0.
            for i,(left,right) in enumerate(zip(csv.reader(actual),csv.reader(reference),strict=True)):
                for a,b in zip(left,right,strict=True):
                    if a!=b:
                        delta=max(delta,abs(float(a)-float(b)))
            print(path.name,i,"rows, max numerical difference",delta)
    os.chdir(root)
