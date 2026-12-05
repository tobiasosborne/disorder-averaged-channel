"""Audit archive, replays and presentation tables. All spectrum/sample tests are float."""
from pathlib import Path
import csv
import json
from statistics import mean, stdev
from math import sqrt,isclose
from hashlib import sha256
d=Path(__file__).resolve().parent
s=d.parent/'scratch48'
def rows(f):
    with f.open() as inp:
        return list(csv.DictReader(inp))
def close(a,b):
    return isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-25)
def samefields(trial,archive,keys):
    for x,y in zip(trial,archive):
        assert all(close(x[k],y[k]) for k in keys)
def streamhash(files):
    h=sha256()
    for f in files:
        with f.open('rb') as inp:
            for block in iter(lambda:inp.read(65536),b''):
                h.update(block)
    return h.hexdigest()
assert (d/'exact_replay.txt').read_bytes()==(s/'exact_cutoffs.out').read_bytes()
assert (d/'check_replay.txt').read_bytes()==(s/'check_tt.out').read_bytes()
for t in ('6','12'):
    def chunks(path,stem):
        return [path/(stem+'_'+t+'.txt'),*sorted(path.glob(stem+'_'+t+'.part*.txt'))]
    h=streamhash(chunks(d,'compact_refined'))
    assert h==streamhash(chunks(s,'orb_refined7'))
    print('Snapshot',t,h)
for name in ('radial4_quick','radial15_stable'):
    r1,r2=rows(d/(name+'.csv')),rows(s/(name+'.csv'))
    assert len(r1)>=len(r2)
    samefields(r1,r2,[k for k in r2[0] if k not in ('seconds','rss_kib')])
    print('archived rows matched',name,len(r2))
for r,suffix in [(7,''),(4,'_clip')]:
    name=f'orb_refined7_{r}_radial{suffix}_sparse.jsonl'
    def unpack(folder):
        return [a for line in (folder/name).read_text().splitlines() if (a:=json.loads(line))['time']==.5]
    x,y=unpack(d),unpack(s)
    assert len(x)==len(y)==2*r
    for a,b in zip(x,y):
        assert a['ranks']==b['ranks'] and a['cut']==b['cut']
        assert all(isclose(v,w,rel_tol=2e-6,abs_tol=2e-10) for v,w in zip(a['entropy'],b['entropy']))
    print('all snapshot ranks matched for',name)
for rad,n in [(15,32),(21,48)]:
    sample=rows(s/f'diag{rad}.csv')
    rs=rows(d/f'diag{rad}.csv')
    assert len(rs)==len(sample)==n
    samefields(rs,sample,sample[0].keys())
    cur=rows(s/'curve.csv')
    for t in cur:
        z=f"{float(t['z']):g}"
        a=[float(row[z]) for row in sample]
        assert close(mean(a),t[f'sample_B{rad}_mean'])
        assert close(stdev(a)/sqrt(n),t[f'sample_B{rad}_SE'])
    print('sample rows and all summary columns agree',rad,n)
for run,record,skip in [('adapt','radial4_quick_adapt',set()),
                        ('snake','plane21_filter',{'escape','projected_bound'})]:
    a=rows(d/(run+'.csv'))
    b=rows(s/(record+'.csv'))
    assert len(a)==len(b)
    samefields(a,b,set(b[0])-{'rss_kib','seconds'}-skip)
    print('matched archived evolution',run,len(a),'final charge-one escape',a[-1]['escape'])
