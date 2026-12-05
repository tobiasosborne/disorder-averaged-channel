"""Recompute field-clustered summaries; replay a full continuum cell from seeds."""
from pathlib import Path
import math
import sys
import numpy as np
from fractions import Fraction as F

src = Path(__file__).resolve().parents[1] / "scratch55"
sys.path.insert(0,str(src))
import benchmark as b
import continuum as c
np.set_printoptions(precision=7, suppress=True)

def load(folder,key):
    return np.stack([np.load(p)[key] for p in sorted((src/folder).glob("[0-9][0-9][0-9].npz"))])
def stats(fields):
    return np.stack((fields.mean(axis=0), fields.std(axis=0,ddof=1)/math.sqrt(len(fields))),axis=-1)

q = F(49,50)
u = F(2309,1000)
assert (16-4*u)**3*q**8 > 4**4
assert 26*50 < sum(F(15,2)**n/math.factorial(n) for n in range(15))
tail = 2/sum((72/u**2)**n/math.factorial(n) for n in range(41))
assert tail < F(274,10**8)
assert (F(166,10**5)-tail)**2>tail
print("rational inequalities passed")
for w in (1,2,3,4,8):
    n=np.arange(-128,129)
    psi=np.exp(-n**2/(4*w*w))
    psi/=np.linalg.norm(psi)
    a=np.roll(psi,1)+np.roll(psi,-1)
    center=1j*np.roll(psi,1)-1j*np.roll(psi,-1)
    m=np.dot(psi,a)
    print("packet direct",w,-2*m,2*np.linalg.norm(a-m*psi)**2,2*np.linalg.norm(center)**2,np.sum(psi**4)**2)

cases=[0,7,8]
p={k:load(f'benchmark{k}', 'plateau') for k in b.SIZES}
for det in [0,2]:
    print("paired 69-41",det,stats((p[69]-p[41][:24])[:,det,cases]))
h=load('benchmark69','hist')
print("centre mass",stats(h[:,(b.EDGES[:-1]>=-2)&(b.EDGES[1:]<=2)].sum(1)[:,cases]))
marks={k:load(f'bands{k}','marks')[:12] for k in (41,69,81)}
for k in (41,69):
    print("recombination",k,np.max(abs(marks[k].sum(1)[:,1:]-p[k][:12]),axis=(0,2)))
for det in [1,3]:
    for j in cases:
        diff=(marks[69]-marks[41])[:,:,det,j]
        small=(marks[81]-marks[69][:6])[:,:,det,j].sum(1)
        print("bands",det,j,stats(diff),stats(diff.sum(1)),"side81",stats(small))
curve=load('benchmark69','curve')
for j in cases:
    for det in [0,2,3]:
        diff=curve[:,:,det,j]-p[69][:,None,det,j]
        mean,se=stats(diff).T
        crossings=[]
        for shift in (-2,0,2):
            fail=np.flatnonzero(abs(mean)+shift*se>.01)
            k=fail[-1]+1 if len(fail) else 0
            crossings.append('>8192' if k==len(b.TIMES) else round(b.TIMES[k]))
        print("last",j,det,crossings)
r=load('sweep','rows')
for k in (0,3,6):
    widths=r[:,1,k,:,1]-r[:,1,k,:,0]
    assert np.all(np.nanmin(widths,axis=1)>=0)
    stops=[20+8*np.flatnonzero(row<=.01)[0] for row in widths]
    print("stops",stops,stats(np.array(stops)))
data=load("continuum","values")
for i in range(4):
    df=data[:,i,2,0]-data[:,i,1,0]
    k=np.argmax(abs(df.mean(axis=0)))
    print("8-4",c.GAMMAS[i],c.TAU[k],stats(df[:,k]))
replay=[]
for sample in range(32):
    rng=np.random.default_rng(np.random.SeedSequence([c.SEED,sample]))
    noise=rng.standard_normal((256,256))
    wave,err=c.run_field(noise,12,2,1.)
    replay.append(wave)
print("continuum cell w2 Gamma1, 32 fields, max abs diff",np.max(abs(np.array(replay)-data[:,1,0])))
print("continuum cell smooth tau4",stats(np.array(replay)[:,0,-1]))

# Sum of all endpoint contributions in the elementary path MGF majorant is bounded
# by 4^n per unit launch. Numeric decimals below supplement exact fractional tests.
s=.75
print("contraction q(16), threshold q<1",4/(float(q)*(16-4*float(u))**s),4*float(u)+(4/float(q))**(1/s))
print("far mass",2*math.exp(-72/float(u)**2))
