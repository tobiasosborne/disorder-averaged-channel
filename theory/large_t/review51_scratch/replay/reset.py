"""A direct discrete landing from one independent exponential age per rate."""
import csv,sys,time,math
import numpy as np
from scipy import sparse
out=csv.writer(sys.stdout);out.writerow(['seed','rate','age','uniform','L','x','y','prefix_before','prefix_after','absolute_error','seconds'])
for index,rate in enumerate([1.,.3,.1,.03]):
    seed=515000+index; gen=np.random.default_rng(seed)
    t=gen.exponential()/rate; unif=gen.random(); v={}
    last=-1;goal=1e-6; start=time.perf_counter()
    while True:
        L=max(1,last+1)
        while math.log(4*math.sqrt(2))+(L+1)*math.log(t)-math.lgamma(L+2)>math.log(goal/2):L+=1
        for j in range(last+1,L+1):
            shell=[(0,0)] if j==0 else [(i,y) for i in range(-j,j+1) for y in (-j,j)]+[(x,i) for i in range(-j+1,j) for x in (-j,j)]
            v.update(zip(shell,2.309*gen.standard_normal(len(shell))))
        n=2*L+1;N=n*n
        vs=np.array([v[x,y] for x in range(-L,L+1) for y in range(-L,L+1)])
        A=sparse.diags([-np.ones(n-1),-np.ones(n-1)],[-1,1],shape=(n,n))
        H=(sparse.kronsum(A,A)+sparse.diags(vs)).astype(complex).tocsr()
        psi=np.zeros(N,complex);psi[N//2]=1.
        M=math.ceil(4+max(abs(vs))); steps=max(1,math.ceil(M*t/2))
        dt=t/steps
        for _ in range(steps):
            z=psi.copy(); acc=psi.copy()
            for k in range(1,27):
                z=(-1j*dt/k)*(H@z); acc+=z
            psi=acc
        # Row-major prefix on this patch. Exterior sites can be put last for
        # this finite test, but the infinite-site ordering must be fixed across retests.
        pp=abs(psi.reshape((n,n)))**2
        order=sorted(v,key=lambda p:(max(map(abs,p)),p))
        cumulative=np.cumsum([pp[x+L,y+L] for x,y in order])
        i=np.searchsorted(cumulative,unif)
        delta=steps*(1e-12+2**27/math.factorial(27))
        assert delta<1e-4 and N<1_000_000
        err=goal+3*delta+2*N*2**-53+1e-12
        if i<len(order):
            before=0 if i==0 else cumulative[i-1]
            after=cumulative[i]
            if before+err<unif<after-err:
                out.writerow([seed,rate,t,unif,L,*order[i],before,after,err,time.perf_counter()-start])
                sys.stdout.flush()
                break
        last=L;goal/=16
