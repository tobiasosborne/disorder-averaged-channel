"""Cross-check the pivot polytope by integration against the analytic bridge
volume. Sample [0,2]^(d-1), so multiply the acceptance fraction by 2^(d-1)."""
import math
from fractions import Fraction
import numpy as np
from scipy.stats import qmc
for d in range(2,12):
    volume=Fraction(sum((-1)**j*math.comb(d,j)*(d-2*j)**(d-1) for j in range(d//2+1)), d*math.factorial(d-1))
    vals=[]
    for rep in range(8):
        engine=qmc.Sobol(d-1,scramble=True,seed=39910+rep)
        total=0
        for _ in range(8):
            z=2*engine.random(16384)
            pre=np.column_stack([np.zeros(len(z)),np.cumsum(z,axis=1)])
            ok=np.all(pre[:,1:]<np.arange(1,d),axis=1)
            for k in range(1,d):
                for i in range(k,d):
                    ok &= pre[:,-1]-pre[:,k-1]+pre[:,i]-pre[:,k]<d+i-2*k
            total+=ok.sum()
        vals.append(2**(d-1)*total/(8*16384))
    coef=2**(d-1)*np.pi/(2*np.pi)**(d/2)/np.sqrt(d+1)*float(volume)
    print(d,str(volume),float(volume),np.mean(vals),np.std(vals,ddof=1)/np.sqrt(8),coef,flush=True)
