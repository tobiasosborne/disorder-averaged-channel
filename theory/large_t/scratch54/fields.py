"""Abel per-field enclosures via REPORT51's Cayley coefficients and cut."""
import csv
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from sample import layer
from finite import cos

GRID=[(q,q,0) for q in (1,2,4,8,16)]+[(q,q,q) for q in (1,2,4,8,16)]
def compute(radius, rate, field):
    points=[p for r in range(radius+1) for p in layer(r)]
    idx={p:i for i,p in enumerate(points)}
    n=len(points)
    row=[]; col=[]; crow=[]; ccol=[]; outside={}
    values=np.array([field[p] for p in points])
    for j,(x,y) in enumerate(points):
        for p in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if p in idx:
                row.append(idx[p]); col.append(j)
            else:
                crow.append(outside.setdefault(p,len(outside))); ccol.append(j)
    C=sparse.csr_matrix((np.ones(len(crow)),(crow,ccol)),shape=(len(outside),n))
    A=sparse.csr_matrix((np.ones(len(row)),(row,col)),shape=(n,n))
    a=4.; b=rate/2
    D=sparse.diags((a+b)+1j*values)-1j*A
    solve=splu(D.tocsc(),permc_spec='MMD_AT_PLUS_A').solve
    D=D.tocsr()
    h=np.zeros(n,complex); h[0]=1
    mass=np.zeros(n)
    residual_budget=flux2=0.
    W=4+max(abs(values))+a+b
    norm=np.linalg.norm
    for k in range(1,6001):
        w=solve(h)
        hn,wn=norm(h),norm(w)
        res=norm(h-D@w)*1.00000001 + 2e-14*(hn+W*wn) + 1e-130
        residual_budget+=(2*a+np.sqrt(4*a*b))*res/(a+b)+3e-15*(hn+2*a*wn)
        ww=w.real*w.real+w.imag*w.imag
        mass+=ww
        cw=C@w
        flux2+=norm(cw)**2
        h=h-2*a*w
        if k%16==0 and norm(h)<1e-8:
            break
    if n>100000 or k>6000 or W>100 or not np.isfinite(residual_budget+flux2+norm(h)):
        raise ArithmeticError('arithmetic budget')
    alpha=np.sqrt(4*a*b)
    err=2*residual_budget+2*norm(h)+1e-10
    flux=1.000001*alpha*np.sqrt(flux2)+4*err+1e-10
    delta=min(1.,err+2*flux/rate+1e-9)
    mass/=sum(mass)
    x,y=np.array(points).T
    assert all(cos(k)[1]-cos(k)[0]<1e-20 for k in range(32))
    modes=np.array([float(sum(cos(k))/2) for k in range(32)])
    obs=[float(mass[0])]+[float(mass@modes[(i*x+j*y)%32]) for _,i,j in GRID]
    collision=float(mass@mass)
    names=['ret']+[f'{i}:{j}' for _,i,j in GRID]+['C']
    centers=obs+[collision]
    # Probabilities of agreement of two independent draws differ by <= 2 TV.
    bounds=[1.]+[2.]*10+[2.]
    rows=[]
    for name,p,B in zip(names,centers,bounds):
        eps=B*delta+1e-8
        lo=max(-1 if ':' in name else 0.,p-eps)
        hi=min(1.,p+eps)
        if name=='C':
            root=np.sqrt(p)
            e=np.sqrt(2)*delta+1e-8
            lo=max(lo,max(0.,root-e)**2-1e-8)
            hi=min(hi,(root+e)**2+1e-8)
        rows.append((name,p,lo,hi))
    tau=min(.1,1/(1+abs(field[(0,0)]-field[(1,0)])))
    rows.append(('Abel(C)',float('nan'),rows[-1][2],1-rate*(1-rate*tau)*tau**3/16+1e-9))
    return (k,err,flux,delta),rows

def main():
    selection=float(sys.argv[1]) if len(sys.argv)>1 else None
    out=csv.writer(sys.stdout)
    out.writerow('seed rate L terms patch_state_error cut_norm TV observable patch_center low high'.split())
    for rate,radius,seeds in [(1.,18,[54501,54502]),(.3,27,[54501,54502]),
                               (.1,42,[54501,54502]),(.03,65,[54501,54502])]:
        if selection is not None and selection != rate:
            continue
        for seed in seeds:
            rng=np.random.default_rng(seed)
            field={}
            for r in range(radius+1):
                points=layer(r)
                field.update(zip(points,2.309*rng.standard_normal(len(points))))
            meta,rows=compute(radius,rate,field)
            for name,p,lo,hi in rows:
                out.writerow([seed,rate,radius,*meta,name,f'{p:.9f}',
                              f'{np.floor(lo*1e8)/1e8:.8f}',f'{np.ceil(hi*1e8)/1e8:.8f}'])
            sys.stdout.flush()
if __name__=='__main__':
    main()
