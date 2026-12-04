"""Cross-check report endpoint transcriptions with saved exact-check output."""
from ast import literal_eval
from fractions import Fraction as F
from pathlib import Path
import re,time
start=time.monotonic();base=Path(__file__).parent
def lines(name):return (base/name).read_text().splitlines()
report=(base.parent/'REPORT14.md').read_text()
assert not set(ord(c) for c in report if ord(c)<32)-{10}
rows=[r.strip('|').split('|') for r in report.splitlines() if r.startswith('|') and 'e−' in r and '[' in r]
assert len(rows)==5
for ix,(w,esc,ret,sup) in enumerate(rows):
 a,keep,uniform=literal_eval('['+lines('boole14.out')[ix].split('[',1)[1])
 matrix=lines('matrix14.out')[ix].split(' bins')[0].split()
 assert matrix[0]==w
 a=max(a,int(matrix[-1]))
 n,e=literal_eval(lines('floor14.out')[ix].split(' ',1)[1])
 up=int(lines('verify_return.out')[ix].split()[-1])
 def interval(cell):return list(map(F,cell.strip('[]').replace('−','-').split(',')))
 assert interval(esc)==[F(n,10**e),1-F(keep,10**12)],w
 assert interval(ret)==[F(a,10**12),F(up,10**8)],w
 assert F(sup)==1-F(uniform,10**12),w
# Reconstruct the stated finite-time table from the best of its displayed candidate outputs.
vals={}
def put(t,x):vals[t]=min(x,vals.get(t,F(1)))
for row in lines('front14.out'):
 if row.startswith('last'):continue
 k,n,upper=map(int,row.split());put(F(k,n),F(upper,10**17))
for name in ['barrier_poly.out','barrier_edge.out']:
 for row in lines(name):
  if row.startswith('time '):put(F(row.split()[1]),F(int(row.split()[5]),10**9))
current=lines('verify_current.out')
def current_rows(ix):
 parts=current[2*ix+1].split('seconds')[0].split()
 return {int(t):F(int(v),10**6) for t,v in zip(parts[::2],parts[1::2])}
for t,v in current_rows(0).items():put(F(t),v)
for r in report.split('Benchmark upper endpoint |',1)[1].split('|all times|',1)[0].splitlines():
 if not re.match(r'^\|\d',r):continue
 t,v=r.strip('|').split('|');assert F(v.replace('−','-'))==vals[F(t)],r
for ix,row in enumerate(report.split('also hold at the other four disorders.',1)[1].split('⟨1⟩1',1)[0].splitlines()):
 if not re.match(r'^\|\d',row):continue
 w,*v=row.strip('|').split('|');assert list(map(F,v))==[current_rows(['2.309','4','6','8','10'].index(w))[t] for t in range(6,13)],w
for path in re.findall(r'python3 ([\w]+\.py)',report):assert (base/path).exists(),path
print('Plateau and finite-time endpoint tables agree with certificate outputs. Seconds',round(time.monotonic()-start,3))
