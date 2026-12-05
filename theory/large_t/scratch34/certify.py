"""Interval certificate for the chain log curvature. Requires python-flint."""
from collections import deque
from fractions import Fraction
from math import factorial
from flint import arb, arb_mat, ctx

ctx.prec = 160
ctx.threads = 1
dim = 9
short, long = 4096, 262144
z = (arb(1000) / 2309) ** 2
a = z / 2
step = arb(1) / 200
eye = arb_mat([[int(i == j) for j in range(dim - 1)] for i in range(dim - 1)])
ds = [(z*z/2)**i / arb(factorial(2*i)).sqrt() for i in range(dim)]


def ball(rad):
    return arb(0, rad.abs_upper())


def layers(t):
    q = t/2
    orders = {i: z.bessel_k(i+q) for i in range(1-dim, dim)}
    low = [[z**(i+j)*orders[i-j]/arb(factorial(2*i)*factorial(2*j)).sqrt()
            for j in range(dim)] for i in range(dim)]
    gram = [[arb(0) for _ in range(dim)] for _ in range(dim)]
    # A_0 is a dummy. Only A_l, l>=1, is used in the Gram sum.
    pos, neg = deque([arb(0)], maxlen=dim), deque([arb(0)], maxlen=dim)
    c2 = arb(1)/2
    tail = arb.pi()**2 / 8
    for k in range(1, long):
        if k <= 2:
            pos.append(z**k*orders[k] / 2**(k-1))
            neg.append(z**k*orders[-k] / 2**(k-1))
        else:
            c = z*z / (4*(k-1)*(k-2))
            pos.append((1+q/(k-1))*pos[-1] + c*pos[-2])
            neg.append((1-q/(k-1))*neg[-1] + c*neg[-2])
        if dim <= k < short:
            left, right = [], []
            fall = 1
            for i in range(dim):
                left.append(c2*ds[i]*neg[-1-i]/fall)
                right.append(ds[i]*pos[-1-i]/fall)
                fall *= k-1-i
            for i in range(dim):
                for j in range(dim):
                    gram[i][j] += left[i]*right[j]
        elif k >= short:
            gram[0][0] += c2*pos[-1]*neg[-1]
            factor = c2*ds[1]/(k-1)
            gram[1][0] += factor*pos[-1]*neg[-2]
            gram[0][1] += factor*pos[-2]*neg[-1]
        if k == short:
            short_tail = tail
        tail -= c2
        c2 *= arb(2*k*k)/((k+1)*(2*k+1))
    first = 2*c2/3
    err = 50*tail/(long*long)
    gram[0][0] += tail + (q*q-2*a*a)*first + ball(err)
    for i, j in [(0, 1), (1, 0)]:
        gram[i][j] += ds[1]*(first + ball(err))
    for i in range(dim):
        for j in range(dim):
            if i+j >= 2:
                gram[i][j] += ball(2*ds[i]*ds[j]*short_tail/(short-10)**(i+j))
    return low, gram


def residual(layer, lam):
    low, gram = layer
    mat = [[low[i][j]+gram[i][j]/lam for j in range(dim)] for i in range(dim)]
    col = arb_mat([[mat[i][0]] for i in range(1, dim)])
    row = arb_mat([[mat[0][j] for j in range(1, dim)]])
    rest = arb_mat([values[1:] for values in mat[1:]])
    return mat[0][0]-lam+(row*(lam*eye-rest).solve(col))[0, 0]+ball(arb("1e-22"))


def exact_arb(frac):
    return arb(frac.numerator)/frac.denominator


def main():
    layers0 = layers(arb(0))
    left, right = Fraction(22, 10), Fraction(25, 10)
    assert residual(layers0, exact_arb(left)) > 0
    assert residual(layers0, exact_arb(right)) < 0
    # F decreases at least at unit speed, so residual radius suffices
    # even when the interval at the midpoint contains zero.
    for _ in range(60):
        mid = (left+right)/2
        val = residual(layers0, exact_arb(mid))
        if val > 0:
            left = mid
        elif val < 0:
            right = mid
        else:
            break
    lam = exact_arb(mid) + ball(val.abs_upper())
    assert lam > 2.2 and lam < 2.5
    coeffs = [Fraction(-205,72), Fraction(8,5), Fraction(-1,5),
              Fraction(8,315), Fraction(-1,560)]
    assert sum(coeffs[1:])*2 + coeffs[0] == 0
    for power in (2, 4, 6, 8):
        assert 2*sum(c*j**power for j,c in enumerate(coeffs[1:],1)) == int(power==2)*2
    vals = [residual(layers0, lam)]
    for j in range(1, 5):
        vals.append(residual(layers(j*step), lam))
    sec = (exact_arb(coeffs[0])*vals[0] +
           2*sum(exact_arb(coeffs[j])*vals[j] for j in range(1,5)))/step**2
    r = arb(1)/5
    rem = 2*40*sum(exact_arb(abs(coeffs[j]))*(j*step/r)**10
                   for j in range(1,5))/(step**2*(1-(4*step/r)**2))
    sec += ball(rem)
    dt = arb(1)/50000
    slope = (residual(layers0,lam+dt)-residual(layers0,lam-dt))/(2*dt)
    slope += ball(40*(2*dt)**3/(dt*(1-(2*dt)**2)))
    var = -sec/(slope*lam)
    scale = 2*var.sqrt()
    print("lambda", lam, "Ftt", sec, "F_lambda", slope, "v", var, "s", scale, flush=True)
    assert var > arb("0.4281320") and var < arb("0.4281340")
    assert scale > arb("1.308636") and scale < arb("1.308644")


if __name__ == "__main__":
    main()
