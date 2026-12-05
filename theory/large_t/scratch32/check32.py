"""Deterministic floating-point cross-check of transfer accelerations."""
import time
import numpy as np
from riccati32 import Angular, FactoredKernel, Grid

for h,scale in [(1000/2309,1.308637871050),(.0625,3.3765064448847295)]:
    ang=Angular(h,.25,10.)
    E=.11
    dense=ang.kernel(E)
    a=np.exp(-np.logaddexp(ang.r[None,:],-(.3+np.arange(23)[:,None])))
    exact=a@dense
    for compress in (False,True):
        fact=FactoredKernel(ang,E,dense,compress)
        result=np.empty_like(exact)
        fact.multiply(a,result)
        print(h,'compressed' if compress else 'positive',
              'angular maximum absolute difference',np.max(abs(result-exact)),flush=True)
    for d,xi in [(48,.8),(192,.4)]:
        L=xi*scale*np.sqrt(d)+np.log(2)
        cutoff=.5*np.logaddexp(0,L+10-np.log(2))
        vals=[]
        for grouped in (False,True):
            t=time.perf_counter()
            v,=Grid(ang,cutoff,L).density(E,[d],64,1e-10,True,False,grouped)
            vals.append(v)
            print(h,d,xi,'grouped' if grouped else 'direct','log density',v,
                  'seconds',time.perf_counter()-t,flush=True)
        print(h,d,xi,'relative discrepancy',np.expm1(vals[1]-vals[0]),flush=True)
