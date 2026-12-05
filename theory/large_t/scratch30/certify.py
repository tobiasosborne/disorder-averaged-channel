"""Directed rational intersection of the space-time estimates; no floating point."""
from barrier import *
import sys
S=2**48
sc=10**14
def sqnorm(weights,values):
 return sqrtup(F(sum(w*v*v for w,v in zip(weights,values)),sc*S*S))
def readgraph(path):
 lines=Path(path).read_text().splitlines();_,n,N,m,s,c,h,d,steps=lines[0].split()
 n,N,m,s,c,h,d,steps=map(int,(n,N,m,s,c,h,d,steps))
 assert s==S and c==2**30 and len(lines)==2+3*steps
 def vec(k,i):
  tag,idx,*vv=lines[i].split();assert tag==k and int(idx)==(i-1)//3
  return list(map(int,vv))
 U=[vec("U",1+i*3) for i in range(steps+1)]
 B=[vec("B",2+i*3) for i in range(steps)]
 D=[vec("D",3+i*3) for i in range(steps)]
 assert all(len(v)==12 and min(v)>=0 for v in U+B)
 assert all(len(v)==2 and min(v)>=0 and v[0]<=4*S for v in D)
 errors=[F((isqrt(8*n)+1)*h*d*(d+1),2*S)+F(2*a,c*S)+F((4+5*(isqrt(m)+1))*b,S) for a,b in D]
 return h,U,B,errors
def main():
 h,U,B,errors=readgraph(sys.argv[1])
 barriers=[Barrier(p) for p in sorted(Path("witness").glob("*.json"))]
 for T in map(F,sys.argv[2:]):
  acc=F(0);best=(F(1),None);names=set()
  for i,a in enumerate(U):
   s=F(i,h)
   if s>T or s>3:break
   rows=[(tuple(up(z*sc) for z in g.at(T-s)),g.name) for g in barriers if g.T>=T-s]
   value,name=min((sqnorm(w,a),nm) for w,nm in rows)
   width=max(F(2956604256144,10**17),2*(acc+value)**2) # old bound on [0,3]
   if width<best[0]: best=width,i;used=names|{name}
   if i<len(B):
    defect,dname=min((sqnorm(w,B[i]),nm) for w,nm in rows)
    acc+=(defect+errors[i])/h;names.add(dname)
  print("T",T,"prefix",F(best[1],h) if best[1]!=None else None,"upper_units_1e-9",up(best[0]*10**9),"witnesses",','.join(sorted(used)),flush=True)
if __name__=="__main__":main()
