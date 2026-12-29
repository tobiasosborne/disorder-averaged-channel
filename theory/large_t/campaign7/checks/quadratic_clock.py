"""Exact checks for the compact-time proof. Work on binary exponents for large constants."""
from fractions import Fraction as F

P = 2**14
D = 2**16
B = 2**14


def time_filters():
    assert 8*2+2 == 18
    assert -P+90+8208+28 < 0 and -P+4104 < 0
    assert 2*21**2*2048*2*F(22, 7) < 2**34
    assert 34+1+2*4104 == 8243 and 2+18+16 == 36
    assert 8243-D+2+48000 <= -300 and 36-2*30 < -8
    assert 1+F(7, 10)+F(49, 200)+F(343, 6000) > 2
    assert (P+1)*F(7,10) < 12000
    assert F(1, 4)*F(1, 4)**3/3 == F(1, 768) > F(1, 2**10)
    assert F(17, 16)*F(1, 32) < F(3, 16)**2
    assert 2*F(1, 4) == F(1, 2)


def det_and_tree():
    assert 81*8**2 < 2**13 and 2*14 == 28
    assert 2*F(22, 7) < 2**3
    assert 19-64 < -1
    assert (P-64)//32-1 == 509
    assert (P-64-168)//4-1 == 4037 > 480*2**3
    assert 10*4**6//4-7*7-1 > 480*2**4
    for i in range(90):
        d_i = 10*4**(i-1) if i else 0
        tau = F(1, 4) if i else F(1, 32)
        assert (P+d_i-64-28*i)*tau-1 >= 480*2**((i+1)//2)
    assert (8*B+1)**2 < 2**36
    assert 2*(36+1) == 74 and F(2, 3)*160-74 >= 32
    for k in range(100):
        assert k+1 <= 2**(16+k//3)
        assert 16+k//3 <= 16*2**(k//3)
        assert sum(F(1, 2**((i+1)//2)) for i in range(k+1)) < 3
        for i in range(k+1):
            d = k-i
            scale = 2**((i+1)//2)
            leaves = (4**d+3*scale-1)//(3*scale)
            cost = 480*scale*leaves - 74*4**d
            assert cost >= 32*4**d+160*scale >= 32*2**(k//3)


def grid_and_annuli():
    centres = [23000, 35000, 47000, 59000]
    spans = [(a-4096-4, a+4096+4) for a in centres]
    assert spans[0][0] > B and spans[-1][1] < 4*B
    assert all(x[1]<y[0] for x,y in zip(spans, spans[1:]))
    assert 2+4*1000 < 4096 and 5 < 2**3
    assert F(15, 16)**11 < F(1, 2) and 50-90 < -24
    assert 11+19+20-3000 <= -6*4
    assert 2**2*(3+2**23) < 2**30
    assert 3+14*40 == 563 and 2**7 <= 192 < 2**8
    assert 192*16 < 2**12 and 5*2**563+4 < 2**(4104-12)
    assert 9+F(4*2**563,2**4104)<10
    assert 19**2*2**(4104*2) < 2**8220
    assert 16*2**13 == 2**17 > 8520+24*5 and 8520 > 6*24
    assert 1-4096-4104 == -8199
    assert 4110-6*4**40 < -8200
    assert 4110+2+30*40-24000-4096//2 < -8200
    assert 2**(-8199+8200)+2 < 2**8
    assert 3*2**80 > 4122+8+2048
    assert 3*192 < 2**12
    assert 1-299*F(7, 8)<-120
    assert 26-116*F(7, 4)==-177 and -299 < -177
    assert 1-176*F(7, 8) < -120 and -7*F(7, 8)<-4
    assert F(1, 4)-F(24, 256)==F(5, 32)
    assert 4096*F(5, 32)==640>414
    assert F(4, 3)*64 < 2**7
    assert F(3, 2)*F(4, 3) == 2
    assert F(4*3, 64) == F(3,16) < F(1,4)
    for b in (8,12,16,128):
        assert 9*b**2*(2*b)**2 == 36*b**4


def growth_comparisons():
    gamma = F(7, 4)
    for j in range(1, 400):
        k = 40+j//2
        assert 4**k * 6 >= 3*2**(80+j) > 4122 + 8*j + 2048*gamma**j
        assert 16*2**(k//3) >= 2**(17+j//6) > 8520+24*j
        err = 4110+8*j+2+(30+18*j)*k-24000+30*j
        assert err <= 9*j*j+773*j-18688 <= 16*gamma**(j-1)-12
    assert 9*16**2+773*16-18688 < -12
    assert 16*gamma**15 > 9*16**2+773*16
    assert F(17, 16)**2 < gamma


if __name__ == "__main__":
    time_filters()
    det_and_tree()
    grid_and_annuli()
    growth_comparisons()
    print("Quadratic clock, determinant costs, tree counts and two inductions passed.")
