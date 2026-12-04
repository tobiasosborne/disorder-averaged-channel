"""Leading hopping and single-bond cluster estimates at W/J=8; J=1."""
import csv
import numpy as np
from scipy.special import erf
from scipy.integrate import quad
from calculate import ROOT,free_matrix,cheb_batch
w=8.0
times=np.array([.25,.5,1.])
samples,batch=8192,16
with (ROOT/'strong.csv').open('w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['d','W_over_J','Jt','hopping2','single_bond_clusters','direct','standard_error','samples'])
    for d in (2,3):
        rng=np.random.default_rng(74625+d)
        kinetic=free_matrix(d,6)
        prob=[]
        for start in range(0,samples,batch):
            g=rng.standard_normal((kinetic.shape[0],batch))
            prob.append(cheb_batch(kinetic,w*g,d,times))
        prob=np.concatenate(prob,axis=1)
        for t,mean,se in zip(times,prob.mean(axis=1),prob.std(axis=1,ddof=1)/np.sqrt(samples)):
            term=np.sqrt(np.pi)*t*erf(w*t)/w+np.expm1(-(w*t)**2)/w**2
            def integrate(u):
                freq=np.sqrt(1+(w*u)**2)
                return (2/np.sqrt(np.pi))*np.exp(-u*u)*(np.sin(t*freq)/freq)**2
            exact_bond=quad(integrate,0,10,epsabs=2e-13)[0]
            writer.writerow([d,w,t,1-2*d*term,1-2*d*exact_bond,mean,se,samples])
