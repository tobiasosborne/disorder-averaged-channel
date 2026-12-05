"""Directed-ball certificate using a six-index Schur complement and Cauchy sums."""
from fractions import Fraction
from math import factorial

from flint import acb, acb_mat, arb, ctx

ctx.prec = 144
ctx.threads = 1

DIM = 6
CUTOFF = 16384
SAMPLES = 40
Z = (arb(1000) / 2309) ** 2
A = Z / 2
I = acb_mat([[int(i == j) for j in range(DIM - 1)] for i in range(DIM - 1)])
SCALES = [(Z * Z / 2) ** i / arb(factorial(2 * i)).sqrt() for i in range(DIM)]


def rat(value):
    return arb(value.numerator) / value.denominator


def real_error(radius):
    return arb(0, radius.abs_upper())


def complex_error(radius):
    error = real_error(radius)
    return acb(error, error)


def initial_weights():
    weights = [arb(0), arb(1) / 2]
    for k in range(1, CUTOFF):
        weights.append(weights[-1] * (2 * k * k) / ((k + 1) * (2 * k + 1)))
    tail = arb.pi() ** 2 / 8 - sum(weights[:-1])
    assert tail > 0
    first = 2 * weights[-1] / 3
    # S_1 in [first, first / (1 - 2/K)] by telescoping the exact ratio.
    first += real_error(3 * first / CUTOFF)
    return weights, tail, first


WEIGHTS, TAIL, FIRST_TAIL = initial_weights()


def schur_data(tilt):
    q = tilt / 2
    z = acb(Z)
    bessel = {i: z.bessel_k(i + q) for i in range(1 - DIM, DIM)}
    core = acb_mat([
        [Z ** (i + j) * bessel[i - j] / arb(factorial(2 * i) * factorial(2 * j)).sqrt()
         for j in range(DIM)]
        for i in range(DIM)
    ])
    scaled = [
        [acb(0), Z * bessel[sign], Z * Z * bessel[2 * sign] / 2]
        for sign in (-1, 1)
    ]
    cross = [[acb(0) for _ in range(DIM)] for _ in range(DIM)]
    for k in range(3, CUTOFF):
        second = Z * Z / (4 * (k - 1) * (k - 2))
        for sign, values in zip((-1, 1), scaled):
            values.append((1 + sign * q / (k - 1)) * values[-1] + second * values[-2])
        if k < DIM:
            continue
        row, col = [], []
        falling = 1
        for i in range(DIM):
            row.append(SCALES[i] * scaled[0][k - i] / falling)
            col.append(SCALES[i] * scaled[1][k - i] / falling)
            falling *= k - i - 1
        for i in range(DIM):
            weighted = WEIGHTS[k] * row[i]
            for j in range(DIM):
                cross[i][j] += weighted * col[j]

    cross[0][0] += TAIL + (q * q - 2 * A * A) * FIRST_TAIL
    cross[0][0] += complex_error(8 * TAIL / CUTOFF**2)
    for i, j in ((0, 1), (1, 0)):
        cross[i][j] += SCALES[1] * FIRST_TAIL
        cross[i][j] += complex_error(8 * SCALES[1] * TAIL / CUTOFF**2)
    for i in range(DIM):
        for j in range(DIM):
            if i + j >= 2:
                radius = 4 * SCALES[i] * SCALES[j] * TAIL / (CUTOFF - DIM - 1) ** (i + j)
                cross[i][j] += complex_error(radius)
    return core, acb_mat(cross)


def residual(data, lam):
    core, cross = data
    mat = core + cross / lam
    row = acb_mat([[mat[0, j] for j in range(1, DIM)]])
    col = acb_mat([[mat[i, 0]] for i in range(1, DIM)])
    rest = acb_mat([[mat[i, j] for j in range(1, DIM)] for i in range(1, DIM)])
    return mat[0, 0] - lam + (row * (lam * I - rest).solve(col))[0, 0] + complex_error(arb("1e-12"))


def eigval(data):
    low, high = Fraction(11, 5), Fraction(5, 2)
    assert residual(data, acb(rat(low))).real > 0
    assert residual(data, acb(rat(high))).real < 0
    for _ in range(55):
        trial = (low + high) / 2
        value = residual(data, acb(rat(trial))).real
        if value > 0:
            low = trial
        elif value < 0:
            high = trial
        else:
            break
    # R'(lambda,0) <= -1 throughout the sign bracket.
    return rat(trial) + real_error(value.abs_upper())


def cauchy_derivative(func, radius, degree, even=False):
    roots = [acb(arb(2 * j) / SAMPLES).exp_pi_i() for j in range(SAMPLES)]
    if even:
        # Evenness reduces to a half-circle, and conjugation to a quadrant.
        count = SAMPLES // 4
        weighted = [func(radius * roots[j]) * roots[j].conjugate() ** degree
                    for j in range(count + 1)]
        total = 2 * (weighted[0].real + weighted[-1].real)
        total += 4 * sum(term.real for term in weighted[1:-1])
    else:
        count = SAMPLES // 2
        weighted = [func(radius * roots[j]) * roots[j].conjugate() ** degree
                    for j in range(count + 1)]
        total = weighted[0].real + weighted[-1].real
        total += 2 * sum(term.real for term in weighted[1:-1])
    alias = arb(1) / 2**SAMPLES
    # Analytic on the circle of radius 2 * radius, sup norm below 40.
    error = 40 * factorial(degree) * alias / ((2 * radius)**degree * (1 - alias))
    return factorial(degree) * total / (SAMPLES * radius**degree) + real_error(error)


def main():
    data = schur_data(acb(0))
    lam = eigval(data)
    assert lam > arb("2.2") and lam < arb("2.5")

    def tilt_function(tilt):
        if tilt.is_zero():
            return residual(data, acb(lam))
        return residual(schur_data(tilt), acb(lam))

    tilt_second = cauchy_derivative(tilt_function, arb(1) / 10, 2, even=True)
    lambda_first = cauchy_derivative(lambda shift: residual(data, lam + shift), arb(1) / 4, 1)
    variance = -tilt_second / (lam * lambda_first)
    scale = 2 * variance.sqrt()
    print("lambda =", lam)
    print("R_tt =", tilt_second)
    print("R_lambda =", lambda_first)
    print("v_h =", variance)
    print("s_h =", scale)
    assert variance > arb("0.4281320") and variance < arb("0.4281340")
    assert scale > arb("1.308636") and scale < arb("1.308644")


if __name__ == "__main__":
    main()
