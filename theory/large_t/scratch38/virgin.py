"""Upper time-cell norms for the fresh-column Volterra recursion, with integer sums."""
from floor38 import expbounds,S,w,Q
from math import ceil,isqrt
h=128;A=10**14;B=10**12;N=6*h
def kernel(k,c2):
    lo=Q(max(0,k-1),h);hi=Q(k+1,h)
    if 2*hi>=1:return B
    D=Q(expbounds(-w*w*lo*lo/2)[1],S)
    E=Q(S,expbounds(-2*hi)[0])
    if E>=2:return B
    return min(B,ceil(B*(1-(1-D)*(2-E)+c2*hi**2/2)))
old=[A]*N
for j in range(1,12):
    ker=[kernel(i,2 if j==11 else 1) for i in range(N)]
    new=[];sq=0;den=B*h*h
    for i,f in enumerate(old):
        sq+=ker[0]*f*f+2*f*sum(ker[i-k]*old[k] for k in range(i))
        r=isqrt((sq+den-1)//den)+1
        new.append(min(A,r))
    old=new
rows=[min(Q(1),4*Q(r,A)**2) for r in old]
passing=max(i+1 for i,v in enumerate(rows) if v<=Q('.01'))
print('last passing cell',passing,'/',h,'upper units 1e-12',ceil(rows[passing-1]*10**12))
for t in [4,5,6]:print(t,ceil(rows[t*h-1]*10**12))
