"""Check the critical Gamma values against directed MPFR and bound the rate."""
from ctypes import (CDLL, POINTER, Structure, byref, c_char_p, c_int,
                    c_long, c_size_t, c_ulong, c_void_p, create_string_buffer)
from fractions import Fraction as F
from mpmath import iv


class MPFR(Structure):
    _fields_ = [("precision", c_long), ("sign", c_int),
                ("exponent", c_long), ("limbs", POINTER(c_ulong))]


lib = CDLL("libmpfr.so.6")
pointer = POINTER(MPFR)
lib.mpfr_init2.argtypes = [pointer, c_long]
lib.mpfr_clear.argtypes = [pointer]
lib.mpfr_set_str.argtypes = [pointer, c_char_p, c_int, c_int]
lib.mpfr_gamma.argtypes = [pointer, pointer, c_int]
lib.mpfr_get_str.argtypes = [c_void_p, POINTER(c_long), c_int, c_size_t, pointer, c_int]
lib.mpfr_get_str.restype = c_void_p
UP, DOWN = 2, 3


def gamma_at(dyadic, rounding):
    sign, mantissa, exponent, _ = dyadic
    assert sign == 0
    x, y = MPFR(), MPFR()
    lib.mpfr_init2(byref(x), 256)
    lib.mpfr_init2(byref(y), 256)
    try:
        # Exact dyadic input and output in base two.
        text = f"{mantissa:b}@{exponent}".encode()
        assert lib.mpfr_set_str(byref(x), text, 2, rounding) == 0
        lib.mpfr_gamma(byref(y), byref(x), rounding)
        buffer, power = create_string_buffer(270), c_long()
        assert lib.mpfr_get_str(buffer, byref(power), 2, 0, byref(y), rounding)
        digits = buffer.value
        integer = int(digits, 2)
        return (0, integer, power.value - len(digits), integer.bit_length())
    finally:
        lib.mpfr_clear(byref(x))
        lib.mpfr_clear(byref(y))


def bounds(x):
    return [(-1 if sign else 1) * int(mantissa) * F(2)**exponent
            for sign, mantissa, exponent, _ in x._mpi_]


for prec in (35, 40):
    iv.dps = prec
    I = iv.mpf
    for m in (5, 8, 12, 13):
        s = 1 - 1/I(m)
        x = (1-s)/2
        a, b = x._mpi_
        # Gamma decreases throughout the tested argument range.
        mpfr = iv.make_mpf((gamma_at(b, DOWN), gamma_at(a, UP)))
        l0, u0 = bounds(iv.gamma(x))
        l1, u1 = bounds(mpfr)
        assert l0 <= l1 <= u1 <= u0
        print("gamma independently enclosed", prec, m)
        if m != 13:
            continue
        mu, lam = I("2.683139"), I(".333664")
        w = I("11.249903")
        cs = 2**(-s/2) * mpfr / iv.sqrt(iv.pi)
        q = mu * cs * w**(-s) * lam
        assert q < I(".999999945852")
        assert mu * cs * I("11.249902")**(-s) * lam > 1
        qmax = I(".999999945852")
        pref = 4/iv.sqrt(2*iv.pi)/lam * (4*3**54/(1-qmax)) * (4/w+1) + 4
        assert pref < I("2.9e34")
        decay = -iv.log(qmax)/2
        assert decay > I("2.7074e-8")
        print("endpoint contraction", q)
        print("common prefactor bound", pref, "common rate", decay)

# Upper bound for the one-step expression at 10.25 for the improved multiplier.
# The difference of right and left sums telescopes, and convexity bounds the tail.
iv.dps = 35
I = iv.mpf
h = 1/I("10.25")
a = h*h
dx = 1/I(2000)
ratio, power = iv.exp(dx), I(1)
k_right = I(0)
for _ in range(18000):
    power *= ratio
    k_right += dx*iv.exp(-a*(power+1/power)/2)
last = iv.exp(-a*(power+1/power)/2)
tail = last/(a*(power-1/power)/2)
k_upper = k_right+dx*(iv.exp(-a)-last)+tail
necessary_expression = 2/iv.sqrt(2*iv.pi)*I("2.683147")*h*k_upper
assert necessary_expression < I(".9965")
print("one-step expression at 10.25 with 2.683147, upper", necessary_expression)
