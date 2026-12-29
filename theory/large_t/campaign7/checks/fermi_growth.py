"""Exact coefficient checks for the per-height count in fermi-growth.md."""
from fractions import Fraction as Q

M = 256
K0 = 2**62
PI_UP = Q(22, 7)


def weighted_blocks():
    assert 13-30*M < -259
    # For |c| <= 8 sqrt(l)/gamma, handle the density ratio on a unit interval.
    assert 2*8 == 16 and Q(16**2, 4*256) == Q(1,4)
    assert 260*2**37 < 2**46
    assert 3**5 * PI_UP**2 * 2**13 < 2**25
    assert 32*M+25+M*2**46 < M*2**48-1
    assert 11+1+2*M+11-24*M < -401
    assert (2**9)**3*2**8*14**4*2**12 < 2**64
    assert 2*16**2 == 2**9 and 11**2 < 2**8
    assert 64+Q(17,2)*M <= 10*M
    assert Q(15,16)**6 > Q(1,2)  # 2^(-1/6) < 15/16
    assert 16**3 < 2**M and 2**48+11 < 2**49


def count_and_truncate():
    assert Q(8,1)/(1-Q(1,4)) < 16
    assert 3*2*16 < 2**7
    assert 6*Q(1,2**400)+33*Q(1,2**400)+33*Q(1,2**310) < Q(1,2**301)
    assert 2*301+7+2*310+257 == 1486
    assert 2**(-256+258)-1 >= 2**(-257+258)
    assert 8*K0-M >= 7*K0
    assert 1486+M*2**49+3-14*16*K0 <= -1
    assert 1486+M*2**49+2 <= M*2**50
    assert Q(4*289, 3) < 2**9
    assert 9-128*K0 < -M*2**50-2
    assert Q(3,4)**2 >= Q(1,2)
    assert 7*64 > 256 and 2*(256+2) == 516
    assert 2*256 <= 1024
    # Distinct pairs grouped by the spatial index, as opposed to grouping
    # by the height in the transport proof.
    for k in (8, 24, 128):
        by_space = {}
        for u in range(k,2*k):
            for j in range(1,(2*u+8+2)//3+1):
                a, v = u+j, u+6*j
                assert v <= 6*a and k <= a <= 4*k
                seen = by_space.setdefault(a,set())
                assert v not in seen
                seen.add(v)
        assert any(len(seen)>1 for seen in by_space.values())


if __name__ == "__main__":
    weighted_blocks()
    count_and_truncate()
    print("Schatten block weights, height count and single-cut logarithmic growth passed.")
