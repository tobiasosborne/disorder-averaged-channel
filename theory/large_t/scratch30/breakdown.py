"""Directed decomposition of a frozen continuation at the trial (this alone is not a true endpoint)."""
from socmix import splitdual
from barrier import *
import sys
n,N,h,state,_,_=splitdual(sys.argv[1]);s=F(N,h);S=2**48
weights=list(map(int,Path(sys.argv[2]).read_text().split()));d=F(isqrt(8*n)+4,S)
low=[max(0,F(v-1,S)-d)*S/w for v,w in zip(state[N],weights)]
high=[(F(v,S)+d)*S/w for v,w in zip(state[N],weights)]
picks=json.loads(Path(sys.argv[1]+".socmix.json").read_text())
for T in map(F,sys.argv[3:]):
 name=picks[str(T)][0];file=Path(name) if name.startswith("dynamic") else Path("witness")/name;b=Barrier(file);w=b.at(T-s);k=budget(b,T,T-s)
 lo=2*(k+sum(x*(a if x>=0 else v)**2 for x,a,v in zip(w,low,high)))
 hi=2*(k+sum(x*(v if x>=0 else a)**2 for x,a,v in zip(w,low,high)))
 print(T,"trial payoff + current charge, units 1e-9",int((lo*10**9).__floor__()),up(hi*10**9),"current charge upper units 1e-9",up(2*k*10**9))
