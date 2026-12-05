"""Centered-pivot lower bound and a constructive square-walk growth lower bound."""
from fractions import Fraction as F
from time import monotonic
from mpmath import iv

start = monotonic()
iv.dps = 35
I = iv.mpf
z = 1/F('2.544')
assert z*(1+z)/(1-z) < 1

def solve(a, b):
    # Gaussian elimination over Q. Every square system here has dimension at most seven.
    m = len(b)
    rows = [row + [v] for row,v in zip(a,b)]
    for j in range(m):
        p = rows[j][j]
        assert p
        rows[j] = [x/p for x in rows[j]]
        for k in range(m):
            if k != j:
                c = rows[k][j]
                rows[k] = [x-c*y for x,y in zip(rows[k],rows[j])]
    return [row[-1] for row in rows]

full, primitive = [F(1)], [F(0)]
for m in range(1,8):
    c = [[z**abs(i-j) for j in range(m)] for i in range(m)]
    a = [[int(i==j) - z*c[i][j] for j in range(m)] for i in range(m)]
    f = z*solve(a,[row[-1] for row in c])[0]
    b = f - sum(primitive[j]*full[m-j] for j in range(1,m))
    assert b > 0
    full.append(f)
    primitive.append(b)
bridge = 2*sum(primitive)-z
print("primitive bridge sum lower, millionths", int(10**6*bridge), flush=True)
assert bridge > 1

term, coeff = F(1,2), F(0)
for j in range(1,2049):
    coeff += term
    term *= F(4*j*j,(2*j+2)*(2*j+1))
coef = I(coeff.numerator)/coeff.denominator
for text in ['2.309','4','6','8','10','10.1','11','11.02','11.05']:
    h=1/I(text)
    # Right endpoint sums, omitting the positive tail. Recurring exponentials
    # keep the grid exact in interval arithmetic without independently computing cosh.
    dx=1/I(4000)
    inc=iv.exp(dx)
    yr=I(1)
    k0=I(0)
    for j in range(1,40001):
        yr*=inc
        k0+=dx*iv.exp(-h*h*(yr+1/yr)/2)
    k1=iv.exp(-h*h)*(1-iv.exp(-h))+iv.exp(-h-h**3/2)
    edge = h/iv.sqrt(2*iv.pi)*(k0+iv.sqrt(k0*k0+4*coef*k1*k1))
    print(text,'edge lower, millionths',int((edge*10**6).a)-1,
          'walk product lower, millionths',*[int((edge*I(mu)*10**6).a)-1 for mu in ('2.544','2.683138')],flush=True)
print('seconds',round(monotonic()-start,2))
