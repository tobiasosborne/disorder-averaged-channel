"""Exact coefficient and small algebra checks for cut-fourth.md and nested-cut.md.

These checks use neither disorder samples nor matrices intended to approximate
the lattice theorem. Huge scales enter only through integer binary exponents.
"""
from fractions import Fraction as Q
from itertools import product

B = 2**16
M = 256  # m = 2**M
MIN_LOG = 2**62
LOSS = M * 2**50  # nu = 2**(-LOSS)


def hilbert_and_shift():
    def sign(k):
        return (k > 0) - (k < 0)

    # All sign possibilities for the two Fourier frequencies and their sum.
    for a, b in product((-2, -1, 1, 2), repeat=2):
        assert -sign(a)*sign(b) == 1 - sign(a+b)*(sign(a)+sign(b))
    for k in (1, 3):
        h = 2*k+1
        assert h**2 >= 1+2*k*h
    assert 25*20*2**28 < 2**37
    pi = Q(22, 7)
    assert 2*pi**2 + 8 < 32
    assert 2*9*(4*pi**2+64) < 2**13
    assert 7**8*pi**6*2**13 < 2**50
    assert 14*MIN_LOG >= LOSS
    # 2(a-1/2)^2-(a+1)^2 - (a^2/2-9) = (a-4)^2/2 + 1/2.
    for k in range(10):
        value = 2*max(k-Q(1, 2), 0)**2 - (k+1)**2
        assert value >= Q(k*k, 2)-9
        if k:
            assert value-Q(k*k, 2)+9 == Q((k-4)**2+1, 2)
    assert Q(9, 4) <= 3
    assert 1+2*8 <= 32  # exp(1/8)-1 >= 1/8
    assert 4*2**37 == 2**39
    assert 44-96*M < -64*M-10
    assert 30+(32+2**39)*M-LOSS//2 < -64*M-10
    assert 6-LOSS < -64*M-10
    assert 27*3 < 2**10


def arcs_and_tiles():
    assert 4*2*512 == 2**14//4
    assert Q(4*2, 64) == Q(1, 8)
    assert Q(512, 2**16) + Q(1, 64) < 1
    assert 2*(2+64)+32 <= 256
    assert 256*2*2 <= 2**10
    assert 32-32*2+128 >= 32
    assert 32-32//4 == 24
    assert 9*(2+4) == 54
    assert 2*36*14 <= 2**11
    assert 2*2*16**2 <= 2**11 and 33 < 8**2
    assert Q(1, 2) <= Q(3, 4)**2 and 1/(1-Q(3, 4)) == 4
    assert 11+3+2 == 16
    assert (54*(64*MIN_LOG+1)).bit_length() < MIN_LOG//4
    assert Q(64*(MIN_LOG+1)+1, 64*MIN_LOG+1)**4 < 2
    assert -MIN_LOG//4 < -10*M-1 and 16-Q(27,2)*M < -10*M-1
    assert -4*(10-2)*M < -256
    assert 6-2*M < -301 and 3-10*MIN_LOG < -301
    # Representatives of every dyadic position of a child within a parent.
    for child in product((0, 1), repeat=2):
        partners = [
            (2*i+u, 2*j+v)
            for i, j in product(range(-1, 2), repeat=2)
            for u, v in product((0, 1), repeat=2)
        ]
        assert len(partners) == 36
        assert all(max(abs(x-y) for x, y in zip(pair, child)) <= 5 for pair in partners)


def local_geometry():
    assert 6*B+8 <= 8*B
    assert 2*B+1+1000 < 6*B and B+2000 < 6*B
    assert 2*16 < 1000 and 100+16+64+1 == 181
    assert 64-16 > 40 and 1000-64-1 > 40 and 1000-181 > 40
    assert Q(181, B-1) < Q(1, 128)
    assert Q(1, 128)+Q(16+1, B) < Q(1, 2)
    assert 1+Q(16, B)+Q(1, 128) < 40
    assert 5*B+16 < 16*B-1
    assert (12*B+1)**2 < 2**42
    assert 84-400 == -316 and -316 < -256 and -256+1 < -200
    a = Q(1, 2**128)
    assert B**6 == 2**96
    assert 8*B**6*(36*a+(18*a)**2) < 1
    assert 8*B**6*Q(1,2**300) < a
    assert 3+42-80 < -10 and 3*16-128 <= -80
    assert Q(1,2**316)+Q(324,2**42) < Q(1,10**8)
    # Cover all residues of the stopping rule and the lowest-scale rounding.
    for ell in range(MIN_LOG, MIN_LOG+32):
        r = 2*(M+ell)
        J = (r+15)//16
        assert r <= 16*J < r+16
        assert (r+16)//2-M >= ell and r+16*J-M <= 5*ell
        assert r+16*J+16 <= 32+4*M+4*ell
        assert -(96*J+r)+3*(r+16*J+16) <= 48-r
        assert -96*J-r >= -6*(r+16*J)
    for j in range(1, 65):
        ell = 2**62*6**j
        assert 6*ell >= 5*ell+1
        assert 2+5*ell <= 2**(80*j-1)
        assert Q(4*j, j+1) >= 2


def current_expansion():
    # Coefficients in J(w0,f0)+J(w1,f)+J(w,f1)-J(w1,f1).
    for i, j in product((0, 1), repeat=2):
        assert (int(i == j == 0) + i + j - i*j) == 1


if __name__ == "__main__":
    hilbert_and_shift()
    arcs_and_tiles()
    local_geometry()
    current_expansion()
    print("Single-cut endpoint, Gaussian weights, spatial grids and current induction passed.")
