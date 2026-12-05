"""Weighted adjoint residual identity. All endpoint arithmetic rational/upward."""
from certify import *
def main():
 lines=Path(sys.argv[1]).read_text().splitlines();header=lines[0].split();N=int(header[-1]);header[-1]=str(2*N);lines[0]=" ".join(header);lines[-1]="U "+str(2*N)+" "+" ".join(lines[-1].split()[2:]);path=Path(sys.argv[1]+".normalized");path.write_text("\n".join(lines)+"\n")
 h,U,B,D=readgraph(path);b=Barrier(Path("witness")/sys.argv[2]);T=F(sys.argv[3]);N=len(B)//2;assert len(B)==2*N
 q=b.at(T-F(N,h)); Q=[up(z*S) for z in q]
 assert Q==list(map(int,Path(sys.argv[4]).read_text().split()))
 n=int(Path(sys.argv[1]).read_text().splitlines()[0].split()[1]);V=F(isqrt(8*n)+4,S)
 E=F(0);cross=F(0)
 for i in range(N):
  top=b.at(T-F(i,h));bot=b.at(T-F(i+1,h));idx=2*N-1-i
  def norm(g,a):return sqrtup(sum(w*F(v,S)**2 for w,v in zip(g,a)))
  rp=norm(top,B[i])+sqrtup(max(top))*D[i]
  dq=norm([1/z for z in bot],B[idx])+sqrtup(1/min(bot))*D[idx]
  cross+=(dq*(E+rp/(2*h))+4*D[i])/h
  E+=rp/h
 # U[N] in this file is the dual start. Read forward-only norms separately (matching degree).
 # Before reweighting, forward mesh state norm at N is logged separately when supplied.
 base=sum(w*((F(v,S)+V)*S/W)**2 for w,v,W in zip(q,U[N],Q))
 cross+=V*sqrtup(1/min(q))*E
 print("quadratic bound 1e-9",up(10**9*2*(base+E**2+2*cross)),"linear bound",up(10**9*2*(sqrtup(base)+E)**2))
if __name__=="__main__":main()
