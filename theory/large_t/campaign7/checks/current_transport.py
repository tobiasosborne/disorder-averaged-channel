"""Exact checks for current-transport.md, with scale sizes in binary logarithms."""
from fractions import Fraction as Q


def parameters():
    assert 8*(36+18**2)*Q(1,2**32) < 1
    assert 3-108 <= -32
    assert 2*9*4 < 2**8
    assert 8+256+2*108 == 480
    assert 2*32 == 64
    assert 3-8 == -5 and 16*5 == 80
    assert 3+42-80 < -10
    assert Q(1, 6)*Q(6-3, 6-1) == Q(1, 10)
    assert 2**16 > 8
    for p in (6, 7, 9, 12, 31, 64, 128, 512):
        assert Q(p-1, p-3)+Q(8, p-3)+2 <= 8
        a = Q(1,2**(16*p+32))
        assert 8*2**(16*p)*(36*a+(18*a)**2) < 1
        assert 8*2**(16*p)*Q(1,2**(32*p+108)) <= a
        assert Q(1, 2**(480+64*p)) < Q(1, 72*2**(256+2*(32*p+108)))
        for k in (8, 11, 42, 127):
            pairs = set()
            for u in range(k, 2*k):
                steps = (2*u+8+p-4)//(p-3)
                assert 1 <= steps <= u
                assert u+steps+1 <= 4*k
                assert 3+2*u-(p-3)*steps <= -5
                n_next = (u+1)+(2*(u+1)+8+p-4)//(p-3)+1
                assert n_next <= u*Q(p-1, p-3)+8
                for j in range(1, steps+1):
                    a, v = u+j, u+p*j
                    assert (a, v) not in pairs
                    pairs.add((a,v))
                    assert v-a == (p-1)*j
                    assert k <= a <= 4*k and k <= v <= (2+2*p)*k
            assert (2+2*p)*k-k+1 <= (2+2*p)*k


def integrations():
    B = 2**16
    assert 1/(1-Q(1,B**2)) < 2 and Q(3,4)/(1-Q(1,B)) < 1
    assert 2*4**2 == 32
    assert 6*32*Q(22,7)**2 < 2**12
    assert 12+2 == 14
    assert (1+2*Q(1,2)+Q(2,4))/4 == Q(5,8)
    assert Q(4*2, 2**3) == 1  # Second moment of the exponential kernel.


if __name__ == "__main__":
    parameters()
    integrations()
    print("Current thresholds, injective scale pairs, Plancherel bounds and growth rates passed.")
