"""Far-ring quenched Abel escape; stationary marked heat-bath runs versus iid fields."""
import csv, sys
import numpy as np
from scipy.linalg import eigh
J=1.;sigma=2.309;L=3;lam=1.;z=.5j
points=[(i,j) for i in range(-L,L+1) for j in range(-L,L+1)]
o=points.index((0,0)); n=len(points)
ring=np.array([i for i,p in enumerate(points) if max(map(abs,p))==L])
H0=np.array([[-float(sum(abs(x-y) for x,y in zip(p,q))==1) for p in points] for q in points])
def H(V):return H0+np.diag(V)
def inverse(V):return np.linalg.inv(H(V)-z*np.eye(n))
def weight(G):return np.linalg.norm(G[ring,o])**2
def mass(V):
    e,s=eigh(H(V))
    amps=s[ring]*s[o]
    return np.sum((amps.T@amps)/(1+((e[:,None]-e[None,:])/lam)**2))
writer=csv.writer(sys.stdout)
writer.writerow(['seed','step','prior_w','prior_abel','tilt_w','tilt_abel','x','initial_tries'])
for rep in range(24):
    seed=512000+rep;rng=np.random.default_rng(seed)
    attempts=0
    while True:
        V=rng.normal(0,sigma,n); G=inverse(V); attempts+=1
        if rng.random()<z.imag**2*weight(G): break
    for step in range(32):
        G=inverse(V)
        pr=abs(G[ring,o])**2
        x=rng.choice(ring,p=pr/pr.sum())
        for y in rng.permutation(n):
            col=G[:,y].copy()
            e=col[y]
            d=V[y]-1/e
            c=col[x]*col[o]/e**2
            a=G[x,o]-c*e
            M=(abs(a)+abs(c)/d.imag)**2
            while True:
                s=rng.normal(0,sigma)
                if rng.random()*M<abs(a+c/(s-d))**2:break
            ds=s-V[y];V[y]=s
            G-=ds/(1+ds*e)*np.outer(col,col)
        base=rng.normal(0,sigma,n)
        writer.writerow([seed,step,weight(inverse(base)),mass(base),weight(inverse(V)),mass(V),x,attempts])
    sys.stdout.flush()
