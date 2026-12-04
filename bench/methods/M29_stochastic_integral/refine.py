from diffusion import *
W=int(sys.argv[1]);t=float(sys.argv[2])
start=time.monotonic()
if t==64:
    n,nk,p=(96,4,12) if W==1 else (64,4,12)
elif t>=1 and W<=4:
    n,nk,p=36,8,24 if t==4 else 16
else:
    n,nk,p=36,6,12
c=solve(W,t,n,True,True,nk,p)[1]
old=np.load(f'data/pair_{W}_{t:g}.npz')
np.savez(f'data/refine_{W}_{t:g}.npz',c=c,delta=c-old['c'],wall=time.monotonic()-start)
