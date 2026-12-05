"""Fit Bernstein barriers optionally; check each frozen barrier in rational arithmetic."""
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import sys,json,os
here=Path(__file__).resolve().parent
old=here.parent/'scratch30'
sys.path.insert(0,str(old))
from barrier import Barrier
from complete import check
wide=os.environ.get('R38_TAG')=='wide'
closure=wide or os.environ.get('R38_CLOSURE')=='1'
large=closure or os.environ.get('R38_LARGE')=='1'
tag='wide' if wide else ('closure' if closure else 'large')
stop=Q(17,8) if closure else (Q(2) if large else Q(15,8))
raw=json.loads((here/('prefix_'+tag+'.json' if large else 'prefix.json')).read_text())
q,lo,hi,err=([Q(x) for x in raw[k]] for k in ('q','lower','upper','errors'))
cross=Q(raw['cross'])
end=[('I' if i==0 else str(i),list(map(Q,v)),e) for i,(v,e) in enumerate(zip(raw['metrics'],err))]
lines=[tuple(map(Q,r.split())) for r in (old/'currentpoly.out').read_text().splitlines()]
lines.extend((Q(int(a),10**12),Q(int(b),10**12)) for _,_,a,b in (s.split() for s in (here/'current.out').read_text().splitlines()))
sinc_costs=[tuple(map(Q,line.split())) for line in (here/'sinc.out').read_text().splitlines()]
original=lines.copy()
lines.extend((A*u,B*v/12) for A,B in sinc_costs for u,v in original)
def cap(m):return min(a*m+b for a,b in lines)
def charge(g,T):
    h=g.T/g.N
    cost=Q(g.penalty,g.S)*cap(T*T)
    for k,l in enumerate(g.lam):
        a=T-(k+1)*h;b=a+h
        cost+=h*Q(l,g.S)*cap((a*a+a*b+b*b)/3)
    return cost
def name(T):return here/(('wide_' if wide else ('closed_' if closure else ('big_' if large else 'row_')))+str(T).replace('/','_')+'.json')
def fitrow(T):
    from complete import fit
    s=stop;dt=T-s
    # Reuse the published joint convex programme, replacing only its objective budget
    # and destination. Floating coefficients in this step select a witness.
    src=(old/'jointfit.py').read_text()
    src=src[src.index('import sys,json,time'):]
    src=src.replace('from analyze import read','')
    target=name(T)
    previous=json.loads(target.read_text()) if target.exists() else None
    ids=list(range(0,len(end),4))
    if os.environ.get('R38_ALL'):
        ids=list(range(len(end)))
    if os.environ.get('R38_ACTIVE'):
        ids=sorted({0,*[i for i,x in enumerate(previous[3]) if Q(x)>Q(1,10**9)]}) if previous else list(range(len(end)))
    src=src.replace('np.array(fitdata["V"])[::4]',f'np.array(fitdata["V"])[{ids!r}]')
    local={'__file__':str(here/'curve.py'),'cap':lambda m:float(cap(Q(m)))}
    sys.argv=['jointfit.py',str(dt),os.environ.get('R38_N',('45' if wide else ('46' if closure else ('47' if large else '48')))),'4',str(here/(tag+'.out')) if large else str(old/'refined.out')]
    exec(compile(src,str(old/'jointfit.py'),'exec'),local)
    file=local['file']
    g=Barrier(file);G=g.at(dt)
    c,lam,xx=fit(G,q,hi,cross,end)
    def record(c,lam,xx):
        return [file.name,str(c),str(lam),[str(x) for x in xx]]
    options=[record(c,lam,xx)]
    v=local['sol'].x;xx=[Q(0)]*len(end)
    for i,k in enumerate(ids):xx[k]=max(Q(0),Q(round(v[local['xbase']+i]*10**12),10**15))
    options.append(record(Q(round(v[local['centre']]*10**12),10**14),max(Q(0),Q(round(v[local['mu']]*10**12),10**12)),xx))
    if previous and previous[0]!=file.name:options.append(previous)
    def score(p):
        fn,c,l,x=p;b=Barrier(here/fn)
        return charge(b,T)+check(b.at(b.T),q,hi,lo,cross,end,(Q(c),Q(l),list(map(Q,x))))
    target.write_text(json.dumps(min(options,key=score),separators=(',',':'))+chr(10))
def verify(T):
    f,c,l,x=json.loads(name(T).read_text());g=Barrier(here/f);assert g.T==T-stop
    cost=charge(g,T);whole=2*(cost+check(g.at(g.T),q,hi,lo,cross,end,(Q(c),Q(l),list(map(Q,x)))))
    print(str(T),ceil(max(Q('0.00002956604256144'),whole)*10**9),ceil(2*cost*10**9),flush=True)
if __name__=='__main__':
    mode=sys.argv[1]
    for T in list(map(Q,sys.argv[2:])):
        if mode=='fit':fitrow(T)
        verify(T)
