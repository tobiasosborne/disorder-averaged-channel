"""Report 43. Rational Abel upper endpoints, then floating-point planning estimates."""
from fractions import Fraction as F
import math

rows = [
    ('1','0.00000000000000228'), ('2','0.00000000692711118'),
    ('3','0.00002956604256144'), ('4.25','0.002902765'),
    ('4.44','0.005559749'), ('4.5','0.006673598'), ('4.6','0.009113702'),
    ('4.629085','0.009999983'), ('4.75','0.014569692'),
    ('4.85','0.019650379'), ('5','0.030186561'), ('5.5','0.102032213'),
    ('6','0.244507900'), ('6.5','0.419919402'), ('7','0.538707043'),
    ('8','0.715595742'), ('9','0.914480496')]
upper = [F(u) for t,u in rows] + [F('0.999944565749')]
for a in [F(1), F(1,10), F(1,100), F(1,1000)]:
    result = upper[0]
    for i,(t,_) in enumerate(rows):
        y = a*F(t)
        # exp(-y) <= 1 / sum_{j=0}^{70} y^j/j!
        term = den = F(1)
        for k in range(1,71):
            term *= y/k
            den += term
        result += (upper[i+1]-upper[i])/den
    print(a, math.ceil(result*10**9), 'billionths (rational certificate)')
print('planning estimates: a L N K nE B m log10(dloc,D,chi,work) onsite order')
for a in [1,.1,.01,.001]:
    b, sig = a/2, 2.309
    L = math.ceil(21/a+10)
    W = 2*L+1
    N, edges = W*W, 2*W*(W-1)
    K = 512+1000*b
    nE = math.ceil(4*K*K/(.001*math.pi*b*b))
    delta = .001*math.pi/(2*K*b*441)
    p = 2*edges
    logC = N*(2*(K+b)+4*sig**2+2*max(0,-math.log(b)))+4*edges
    B = (logC+math.log(8*N/delta))/b
    m = math.ceil(2*math.e*B+logC+math.log(8*p/delta))
    logCb = (N*(2*(K+b)+2*sig**2+2*math.log1p(2*sig**2*B)
              +2*max(0,-math.log(b)))+4*edges)
    order = math.ceil(math.e*(K*B+sig**2*B*B/2)+logCb+math.log(16*N/delta))
    logD = math.log10(16)+2*math.log10(math.comb(m+2,2))
    loc = math.log10(16)+2*math.log10(math.comb(4*m+2,2))
    logchi = (W//2)*logD
    # conventional dense transfer estimate, unit cost for scalar arithmetic
    work = math.log10(441*nE*W**2)+(2*W+3)*logD
    print(a,L,N,K,nE,'%.4g'%B,m,*(f'{v:.4g}' for v in [loc,logD,logchi,work,order]))
