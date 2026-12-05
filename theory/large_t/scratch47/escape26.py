"""Fresh exact calculation through order 26, with directed half-plane pruning."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import factorial,prod
from pathlib import Path
D=Path(__file__).parent
vec={(0,0,()):1}
ex={}
for k in range(1,16):
    out=defaultdict(int)
    xmin=11-(15-k)
    for (x,y,occ),w in vec.items():
        for i,j in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if i>=xmin:out[i,j,occ]-=1000*w
        if x>=xmin:
            site=x+64*y
            out[x,y,tuple(sorted((*occ,site)))]+=2309*w
            if site in occ:
                pos=occ.index(site)
                out[x,y,occ[:pos]+occ[pos+1:]]+=2309*w*occ.count(site)
    vec=out
    if k>=11:ex[k]={key:w for key,w in vec.items() if key[0]>=11 and w}
def inner(M,N):
    if len(M)>len(N):M,N=N,M
    return sum(w*N[key]*prod(factorial(i) for i in Counter(key[2]).values())
               for key,w in M.items() if key in N)
coeff=[]
for n in [22,24,26]:
    c=sum(F((-1 if ((n//2-p)%2) else 1)*inner(ex[p],ex[n-p]),factorial(p)*factorial(n-p))
          for p in range(11,n-11+1))
    coeff.append(c*4/1000**n)
print(*coeff,sep='\n')
archive=[F(r.split()[1]) for r in (D.parent/'scratch38'/'taylor38.out').read_text().splitlines()[:3]]
assert coeff==archive
mom1=-coeff[1]*F(factorial(24),factorial(22))/coeff[0]
mom2=coeff[2]*F(factorial(26),factorial(22))/coeff[0]
assert mom2-mom1**2==F(-177405113808353917979,5323500000000000)
print('factored Abel Stieltjes variance',mom2-mom1**2)
