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
print('time-network local basis: a, L, V, number of uniform nodes, Hermite sufficient levels')
for a in [1,.1,.01,.001]:
    T = 7/a
    N = (2*math.ceil(3*T+10)+1)**2
    V = math.sqrt(2*math.log(16*N/.001))
    nodes = 2*math.ceil(V*(2.309*T+V)/(2*math.pi))+1
    herm = math.ceil(math.e*(2.309*T)**2+2*math.log(2000))
    print(a,math.ceil(3*T+10),round(V,4),nodes,herm)

# Certify the integer local dimensions separately from the cost estimates.
# Fixed rational upper bounds for V* are validated using the exp series.
def exp_lower(x, terms=160):
    value = term = F(1)
    for k in range(1, terms+1):
        term *= x/k
        value += term
    return value

def atan_bracket(x, terms=20):
    partial = sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(terms))
    following = partial + (-1)**terms * x**(2*terms+1)/(2*terms+1)
    return min(partial, following), max(partial, following)

a5 = atan_bracket(F(1,5))
a239 = atan_bracket(F(1,239))
pi_lower = 16*a5[0]-4*a239[1]  # Machin's identity
e_upper = exp_lower(F(1),30) + F(2,math.factorial(31))
log_upper = F('7.600903')
assert exp_lower(log_upper) > 2000
cases = [(7, '5.99441', 45, 726), (70, '6.612',357,71029),
         (700,'7.26315',3755,7101325), (7000,'7.87056',40515,710130944)]
for T, bound, grid, herm in cases:
    N = (2*(3*T+10)+1)**2
    v = F(bound)
    while exp_lower(v*v/2) < 16000*N:
        v += F(1,10**5)
    freq = F('2.309')*T
    assert 2*math.ceil(v*(v+freq)/(2*pi_lower))+1 <= grid
    assert e_upper*freq**2+2*log_upper <= herm
    print('certified time-basis upper counts at JT',T,':',grid,herm)
