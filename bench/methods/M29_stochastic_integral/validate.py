from pathlib import Path
import csv,math,re
from decimal import Decimal
import pandas as pd
with open('results.csv') as f:
    reader=csv.DictReader(f)
    assert reader.fieldnames=='method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes'.split(',')
    records=list(reader)
keys=set()
for r in records:
    k=tuple(r[i] for i in ['variant','dist','W','R','init'])+(float(r['t']),)
    assert k not in keys,k
    keys.add(k)
    if r['P_esc']:assert math.isfinite(float(r['P_esc'])),k
    if r['bound_type'].startswith('rigorous'):
        assert Decimal(0)<=Decimal(r['lo'])<=Decimal(r['hi'])<=Decimal(1),k
    else:assert not r['lo'] and not r['hi'],k
assert len([r for r in records if r['variant']=='leading'])==330
assert len([r for r in records if r['variant']=='pairs1'])==180
report=Path('REPORT.md').read_text()
assert len(re.findall(r'^## \d+\.',report,flags=re.M))==10
assert '{{' not in report and Path('hard-cells.png').is_file()
assert pd.read_csv('data/insertcheck.csv').difference.abs().max()<1e-8
assert pd.read_csv('data/checks.csv').error.abs().max()<1e-8
print(f'Validated {len(records)} distinct benchmark rows and ten report sections.')
