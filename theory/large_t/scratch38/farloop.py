"""One-sided Gamma path majorants for arbitrary later horizons."""
from floor38 import *
def bracket(a,T,lam):
    s=4*T/(lam*(1-16/lam**2))
    expmajor=Q(S,expbounds(-s)[0])
    return 2-w*w*d*(d+1)/lam**2-d/(lam*a)-expmajor/(1-169/lam**2)
def out(a,T,lam):
    v=bracket(a,T,lam)
    assert v>0
    a0=4*v*v/lam**(2*d);s=-lam**2/(w*w)
    with localcontext() as c:
        c.prec=80
        v0=(D(a0.numerator)/D(a0.denominator)).next_minus()
        e=(D(s.numerator)/D(s.denominator)).next_minus().exp().next_minus()
        lo=(v0*e).next_minus()
        print('interval',a,T,'lambda',lam,'bracket >=',int(v*1000000),'/1e6, floor 10^',lo.adjusted())
if __name__=='__main__':
    out(Q(6),Q(16),Q(104))
    # Uniform bracket for lambda=8z+12 and z>=6, using lambda>=60 and z/lambda<=1/8.
    bound=2-w*w*d*(d+1)/60**2-Q(d,60*6)-Q(S,expbounds(-Q(1,2)/(1-Q(16,60**2)))[0])/(1-Q(169,60**2))
    assert bound>Q(1,40)
    print('uniform bracket exceeds 1/40')
