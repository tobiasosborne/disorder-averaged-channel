"""Referee test of the integer enclosures of finer.py (author's program, copied and instrumented;
the author's file is not modified).  For randomly chosen cells (numerator cell, pole cell, cut) the
integer lower bound I_- of the inside integral and upper bound O_+ of the outside integral are
compared with mpmath high-precision integrals at random parameter points INSIDE the cell.
A violation (I_- > true inside or O_+ < true outside) would show a bug.  This is a test of the code,
not a proof: the proof is the enclosure argument itself, read line by line in REVIEW58."""
import re, random, sys
src=open('author_copy/finer.py').read()
# instrument: keep per-cut copies of inside
src=src.replace("    results.append(p)","    results.append(p); INS[t]=inside.copy(); OUTS[t]=out.copy()")
src=src.split("# Extra: conditional expectation")[0]
INS={};OUTS={}
exec(src)
import mpmath as mp
mp.mp.dps=30
D_=U*B*W
def true_parts(a,numf,cut,far=False):
    s=mp.mpf(2)/3
    def dens(v):
        g=mp.e**(-v*v/2)*abs(numf(v))**s
        if far: return g*(a/abs(v-a))**s
        return g
    if far:
        f=dens
        pts_in=[-cut,cut]; pts_all=[-8,-cut,cut,8]
        inside_=mp.quad(f,sorted(set([-cut,0,cut]+BR(numf,-cut,cut))))
        tot=mp.quad(f,sorted(set([-8,-cut,0,cut,8]+BR(numf,-8,8))))
        return inside_,tot-inside_
    # substitution v=a+w^3
    def f(w):
        v=a+w**3
        return 3*mp.e**(-v*v/2)*abs(numf(v))**s
    def I(lo,hi):
        pts=sorted(set([lo,hi]+[p for p in [a,0]+BR(numf,lo,hi) if lo<p<hi]))
        wp=[mp.sign(p-a)*abs(p-a)**(mp.mpf(1)/3) for p in pts]
        return mp.quad(f,wp)
    ins=I(-cut,cut); tot=I(-12,12)
    return ins,tot-ins
def BR(numf,lo,hi):
    # numerator root if linear
    r=getattr(numf,'root',None)
    return [r] if (r is not None and lo<r<hi) else []
random.seed(58)
bad=0; n=0; slack_in=[]; slack_out=[]
for trial in range(120):
    t=random.choice(list(INS.keys()))
    cut=mp.mpf(t)/N
    kind=random.random()
    if kind<0.75:
        k=random.randrange(-512,512); row=k+512
        b=(k+mp.mpf(random.random()))/64
        numf=lambda v,b=b: v-b; numf.root=b
    else:
        k=random.randrange(-32,32); row=1024+k+32
        c=(k+mp.mpf(random.random()))/256
        numf=lambda v,c=c: 1-c*v; numf.root=(1/c if c!=0 else None)
    if random.random()<0.85:
        i=random.choice([random.randrange(0,16*N), random.randrange(0,5*N)])
        a=(i+mp.mpf(random.random()))/N
        ins,outp=true_parts(a,numf,cut)
        col=i
    else:
        a=mp.mpf(random.choice([16,16.5,20,50,1000,10**6]))
        ins,outp=true_parts(a,numf,cut,far=True)
        col=16*N
    Iminus=int(INS[t][row,col]); Oplus=int(OUTS[t][row,col])
    n+=1
    okin = Iminus <= ins*D_; okout = Oplus >= outp*D_
    slack_in.append(float(Iminus/(ins*D_))); slack_out.append(float(Oplus/(outp*D_)))
    if not (okin and okout):
        bad+=1; print("VIOLATION",t,row,col,float(a),Iminus,float(ins*D_),Oplus,float(outp*D_))
print("cells tested",n,"violations",bad)
print("inside ratio I_-/true: min %.5f max %.5f"%(min(slack_in),max(slack_in)))
print("outside ratio O_+/true: min %.5f max %.5f"%(min(slack_out),max(slack_out)))
