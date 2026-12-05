"""Independent exponential bounds, Volterra recursion and floor comparisons."""
from fractions import Fraction as Q
from math import ceil, factorial, floor, isqrt

W = Q(2309,1000)
SCALE = 10**55


def exponential(x):
    """Enclose exp(x) for x >= 0 using a geometric tail on a Taylor sum."""
    assert x >= 0
    squarings = 0
    while x > 1:
        x /= 2
        squarings += 1
    t = sum(x**j/factorial(j) for j in range(26))
    tail = x**26/factorial(26)/(1-x/27)
    lo, hi = floor(SCALE*t), ceil(SCALE*(t+tail))
    for _ in range(squarings):
        lo, hi = lo*lo//SCALE, -(-hi*hi//SCALE)
    return Q(lo,SCALE),Q(hi,SCALE)


def closed_floor(a,T,lam):
    cap = exponential(4*T/(lam*(1-16/lam**2)))[1]
    b = 2-W**2*132/lam**2-11/(lam*a)-cap/(1-169/lam**2)
    assert b > Q(35852,10**6)
    p = 4*b*b/lam**22 / exponential(lam**2/W**2)[1]
    assert p >= Q(1,10**928)
    print('closed floor', floor(b*10**6), '>= 1e-928')
    b = 2-W**2*132/60**2-Q(11,60*6)-exponential(Q(1,2)/(1-Q(16,60**2)))[1]/(1-Q(169,60**2))
    assert b > Q(1,40)
    print('later-time bracket >= 1/40')


def near_floor():
    # Use just the displayed scaled coherent amplitude from the directed grid.
    p = 4*Q(193209,10**21)**2/exponential(19**2/W**2)[1]
    assert p >= Q(1,10**61)
    print('rounded amplitude 193209e-21 suffices for 1e-61')


def sinc():
    den = 4096
    archived = [Q('1.45216313'),Q('1.20533761'),Q('1.09711576'),Q('1.04318122'),
                Q('1.01586169'),Q('1.00343005'),Q('1.00086053'),Q('1.00027030')]
    for A,B in zip(archived,map(Q,(6,7,8,9,10,11,'11.5','11.75'))):
        assert 1/A <= 4*(1-4/B)
        for i in range(4*den):
            u,v = Q(i,den),Q(i+1,den)
            f = (1-u/6+u*u/120)**2
            assert f*(1/A+4*v/B) <= 1
    print('eight sinc pairs verified by exact multiplication')


def kernel(lag,c2):
    lo,hi = Q(max(0,lag-1),128),Q(lag+1,128)
    if 2*hi >= 1:
        return 10**12
    elo = exponential(W*W*lo*lo/2)[0]
    ehi = exponential(2*hi)[1]
    if ehi >= 2:
        return 10**12
    return min(10**12,ceil(10**12*(1-(1-1/elo)*(2-ehi)+c2*hi**2/2)))


def volterra():
    A,B,N = 10**14,10**12,6*128
    old = [A]*N
    for j in range(1,12):
        # Start with the constant-one kernel on the full square. Subtract
        # only the known lag-dependent reductions. All entries are integers.
        discounts = [B-kernel(lag,2 if j==11 else 1) for lag in range(48)]
        bounds = []
        sq_discount = subtotal = 0
        for i,x in enumerate(old):
            subtotal += x
            sq_discount += discounts[0]*x*x
            sq_discount += 2*x*sum(discounts[d]*old[i-d] for d in range(1,min(i+1,len(discounts))))
            area = Q(B*subtotal**2-sq_discount,B*128**2)
            bounds.append(min(A,isqrt(ceil(area))+1))
        old = bounds
    upper = [min(10**12,ceil(4*Q(r,A)**2*10**12)) for r in old]
    assert upper[477] <= 9849552720 and upper[478]>10**10
    assert upper[511]<=40693872816
    print('independent Volterra:',478,upper[477],upper[478],upper[511])


if __name__ == '__main__':
    closed_floor(Q(6),Q(16),Q(104))
    near_floor()
    sinc()
    volterra()
