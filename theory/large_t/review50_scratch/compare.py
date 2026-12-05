"""Check replay outputs without retaining duplicate large artifacts."""
import csv
from filecmp import cmp
from pathlib import Path
import numpy as np
from weighted_count import models

work=Path(__file__).resolve().parent
src=work.parent/'scratch50'
for s in (25,33,41):
    defect=0
    for z in (range(9) if s!=41 else [8]):
        name=f'raw{s}/00-t{z}.npz'
        with np.load(work/'seed_check'/name) as regenerated, np.load(src/name) as saved:
            defect=max(defect,np.max(abs(regenerated['obs'][0]-saved['obs'][0])))
    print("seed-zero maximum absolute defect across six diagnostics",s,defect)
    assert defect<1.e-12
for p in sorted((work/'replay').glob('*.csv')):
    if (src/p.name).exists():
        assert cmp(src/p.name,p,shallow=False),p.name
        print("identical",p.name)
for t in ('4.7','6.0','8.0'):
    with (src/'spectrum.csv').open() as f:
        n=np.array([float(i['eigenvalue']) for i in csv.DictReader(f) if i['time']==t and i['frame']=='squeezed'])
    n[-1]=0
    print("centered-squeezed exact zero imposed",t,models(n))
