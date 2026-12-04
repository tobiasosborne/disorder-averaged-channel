"""Direct order-by-order upper bound on the extension error, in log scale."""
import numpy as np
from scipy.special import gammaln, logsumexp
from math import log
beta=24*np.log(3/np.e)
for sigma in [2.309,12.,21.]:
    for t in [2.,4.,8.,16.]:
        vals=[]; clipped=[]
        # Partial sums of a positive envelope (not certified sums of its omitted tail).
        for v in 1+np.arange(64)/8:
            L=2*v-.75
            h=np.arange(0,int(42*L*t)+5)
            logterms=h*np.log(8*t*L)-gammaln(h+1)-2*(sigma*t*v)**2/(h+1)
            vals.append(logsumexp(logterms))
            clipped.append(logsumexp(logterms[h<=np.ceil(24*t)]))
        bound=np.exp(-1.64*t)/(-np.expm1(-1.64*t/8))+1.5*np.exp(-beta*t)/(-np.expm1(-beta*t/8))
        print('sigma time log10 partial envelope full/capped, theorem21 ceiling log10',
              sigma,t,logsumexp(vals)/log(10),logsumexp(clipped)/log(10),np.log10(bound))
