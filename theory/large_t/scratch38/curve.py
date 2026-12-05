"""Fit Bernstein barriers optionally; check each frozen barrier in rational arithmetic."""
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
old=here.parent/'scratch30'
sys.path.insert(0,str(old))
from barrier import Barrier
from complete import check
raw=json.loads((here/'prefix.json').read_text())
q,lo,hi,err=([Q(x) for x in raw[k]] for k in ('q','lower','upper','errors'))
cross=Q(raw['cross'])
end=[('I' if i==0 else str(i),list(map(Q,v)),e) for i,(v,e) in enumerate(zip(raw['metrics'],err))]
lines=[tuple(map(Q,r.split())) for r in (old/'currentpoly.out').read_text().splitlines()]
lines.extend((Q(int(a),10**12),Q(int(b),10**12)) for _,_,a,b in (s.split() for s in (here/'current.out').read_text().splitlines()))
def cap(m):return min(a*m+b for a,b in lines)
def charge(g,T):
    h=g.T/g.N
    cost=Q(g.penalty,g.S)*cap(T*T)
    for k,l in enumerate(g.lam):
        a=T-(k+1)*h;b=a+h
        cost+=h*Q(l,g.S)*cap((a*a+a*b+b*b)/3)
    return cost
def name(T):return here/('row_'+str(T).replace('/','_')+'.json')
def fitrow(T):
    from complete import fit
    s=Q(15,8);dt=T-s
    # Reuse the published joint convex programme, replacing only its objective budget
    # and destination. Floating coefficients in this step select a witness.
    src=(old/'jointfit.py').read_text()
    src=src[src.index('import sys,json,time'):]
    src=src.replace('from analyze import read','')
    local={'__file__':str(here/'curve.py'),'cap':lambda m:float(cap(Q(m)))}
    sys.argv=['jointfit.py',str(dt),'48','4',str(old/'refined.out')]
    exec(compile(src,str(old/'jointfit.py'),'exec'),local)
    file=local['file']
    g=Barrier(file);G=g.at(dt)
    c,lam,xx=fit(G,q,hi,cross,end)
    name(T).write_text(json.dumps([file.name,str(c),str(lam),[str(x) for x in xx]],separators=(',',':'))+'\n')
def verify(T):
    f,c,l,x=json.loads(name(T).read_text());g=Barrier(here/f);assert g.T==T-Q(15,8)
    cost=charge(g,T);whole=2*(cost+check(g.at(g.T),q,hi,lo,cross,end,(Q(c),Q(l),list(map(Q,x)))))
    print(str(T),ceil(max(Q('0.00002956604256144'),whole)*10**9),ceil(2*cost*10**9),flush=True)
if __name__=='__main__':
    mode=sys.argv[1]
    for T in list(map(Q,sys.argv[2:])):
        if mode=='fit':fitrow(T)
        verify(T)
