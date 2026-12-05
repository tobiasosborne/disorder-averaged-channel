"""Stop after the archived 0.25 output, keeping the author's full planned step budget."""
import csv
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
src=base.parent/'scratch48'
sys.path.insert(0,str(src))
# This wrapper stops only at the start of the next cell's work.
import tt
adapt="--fixed" not in sys.argv
name="adapt" if adapt else "radial4_quick"
saved=tt.diagnostics
def limited(cores,dims):
    f=base/(name+'.csv')
    if f.exists():
        with f.open() as inp:
            latest=list(csv.DictReader(inp))
        if latest and float(latest[-1]['time'])>=.25:
            raise SystemExit(0)
    return saved(cores,dims)
tt.diagnostics=limited
from argparse import Namespace
args=Namespace(radius=4,cap=10,levels=10,step=.125,degree=3,filter=True,
               zip=False,order='radial',taper=2,spectral_stride=1,horizon=.625,
               output=str(base/name),adapt=adapt,budget=.001 if adapt else .01,normalize=False,
               mpo_bytes=750_000_000)
tt.run(args)
