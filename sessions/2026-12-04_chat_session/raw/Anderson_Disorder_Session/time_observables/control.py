"""Subtract the sample's W^2 correction and add its deterministic mean."""
import argparse
import csv
from time import perf_counter
import numpy as np
from scipy.special import jv, roots_legendre
from calculate import ROOT, RADIUS, TIMES, STRENGTHS, free_matrix, cheb_batch

def finite_born(d, order=48):
    line=free_matrix(1,RADIUS)
    energies, vecs=np.linalg.eigh(line.toarray())
    spectral=vecs*vecs[RADIUS]
    grid, weights=roots_legendre(order)
    def free(s):
        return np.exp(-1j*np.asarray(s)[...,None]*energies) @ spectral.T
    result=[]
    for t in TIMES:
        s=t*(grid+1)/2
        w=t*weights/2
        left,right=free(s),free(t-s)
        a=left*right
        cross=w @ ((a @ a.conj().T)**d) @ w
        f=free(t)[RADIUS]**d
        same=w @ ((t-s)*(left[:,RADIUS]*right[:,RADIUS])**d)
        result.append((cross-2*f.conjugate()*same).real)
    return np.array(result)

def sample_born(kinetic,g,d,extra=0):
    """Polynomial recurrences for the coefficients of 1, W and W^2."""
    scale=2*d
    x=scale*max(TIMES)
    degree=int(np.ceil(x))+40+extra
    k=np.arange(degree+1)
    coeff=jv(k,TIMES[:,None]*scale)*((-1j)**k)*np.where(k==0,1,2)
    sites,batch=g.shape
    origin=sites//2
    v0=np.zeros((sites,1)); v0[origin]=1
    v1=np.zeros_like(g); v2=np.zeros_like(g)
    cur0=kinetic @ v0 / scale
    cur1=g*v0/scale; cur2=np.zeros_like(g)
    moment1=np.zeros((degree+1,batch)); moment2=np.zeros_like(moment1)
    moment0=np.zeros(degree+1);moment0[0]=1
    moment1[1]=cur1[origin]
    for n in range(2,degree+1):
        next0=(2/scale)*(kinetic @ cur0)-v0
        next1=(2/scale)*(kinetic @ cur1+g*cur0)-v1
        next2=(2/scale)*(kinetic @ cur2+g*cur1)-v2
        v0,cur0=cur0,next0
        v1,cur1=cur1,next1
        v2,cur2=cur2,next2
        moment0[n]=cur0[origin,0]; moment1[n]=cur1[origin]; moment2[n]=cur2[origin]
    a0=coeff @ moment0
    a1=coeff @ moment1
    a2=coeff @ moment2
    return abs(a1)**2+2*(a0[:,None].conj()*a2).real

def run(d,samples,batch):
    mat=free_matrix(d,RADIUS)
    tic=perf_counter(); mean_born=finite_born(d); mean_seconds=perf_counter()-tic
    rng=np.random.default_rng(20261205+d)
    control_data=[]
    derivative_sec=0
    direct={w:[] for w in STRENGTHS}
    direct_sec={w:0. for w in STRENGTHS}
    for lo in range(0,samples,batch):
        g=rng.standard_normal((mat.shape[0], min(samples-lo,batch)))
        tic=perf_counter(); control_data.append(sample_born(mat,g,d)); derivative_sec+=perf_counter()-tic
        for w in STRENGTHS:
            tic=perf_counter()
            direct[w].append(cheb_batch(mat,w*g,d,TIMES))
            direct_sec[w]+=perf_counter()-tic
    born=np.concatenate(control_data,axis=1)
    with (ROOT/f'control_{d}d.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['d','W_over_J','Jt','samples','raw','raw_se','adjusted','adjusted_se','variance_ratio','cost_adjusted_ratio'])
        for w in STRENGTHS:
            raw=np.concatenate(direct[w],axis=1)
            adjusted=raw-w*w*(born-mean_born[:,None])
            for i,t in enumerate(TIMES):
                s=raw[i].std(ddof=1)/np.sqrt(samples)
                sc=adjusted[i].std(ddof=1)/np.sqrt(samples)
                gain=(s/sc)**2 if sc>0 else 0
                writer.writerow([d,w,t,samples,raw[i].mean(),s,adjusted[i].mean(),sc,gain,gain*direct_sec[w]/(direct_sec[w]+derivative_sec+mean_seconds)])
    print('d',d,'mean quadrature seconds',mean_seconds,'sample derivative seconds',derivative_sec,'direct seconds',direct_sec,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--dim',type=int,required=True,choices=(2,3))
    p.add_argument('--samples',type=int,default=2048)
    p.add_argument('--batch',type=int,default=16)
    a=p.parse_args()
    run(a.dim,a.samples,a.batch)
