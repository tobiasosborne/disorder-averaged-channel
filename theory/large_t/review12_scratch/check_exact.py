"""Exact algebra and scalar checks for REVIEW12. No disorder is sampled."""

from fractions import Fraction
from math import factorial

from sympy import I, Matrix, Rational, eye, symbols, zeros
from sympy.polys.matrices import DomainMatrix


def inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).to_field().inv().to_Matrix()


def equal(first, second):
    assert (first - second).applyfunc(lambda value: value.expand()) == zeros(*first.shape)


def check_leads():
    # Five columns on a cylinder of circumference three, with two-column leads.
    # The central slab is a single column, so the two attachments share it.
    height, width = 3, 5
    hop, eta = Rational(2, 5), Rational(3, 7)
    z = -Rational(1, 4) + I * eta
    block_identity = eye(height)
    operator = zeros(height * width)
    for x in range(width):
        for y in range(height):
            index = height * x + y
            operator[index, index] = Rational(3 * x * x + 5 * y - 2 * x * y, 11) - z
            vertical = height * x + (y + 1) % height
            operator[index, vertical] = operator[vertical, index] = -hop
            if x + 1 < width:
                operator[index, index + height] = operator[index + height, index] = -hop

    full = inverse(operator)
    left = inverse(operator[: 3 * height, : 3 * height])
    right_lead = inverse(operator[3 * height :, 3 * height :])
    left_surface = inverse(operator[: 2 * height, : 2 * height])[height:, height:]
    core = inverse(operator[2 * height : 3 * height, 2 * height : 3 * height])
    left_core = left[2 * height :, 2 * height :]
    full_core = full[2 * height : 3 * height, 2 * height : 3 * height]

    equal(left_core, core * (block_identity + hop**2 * left_surface * left_core))
    right_factor = block_identity + hop**2 * full_core * right_lead[:height, :height]
    equal(full_core, right_factor * left_core)
    equal(
        full[3 * height :, 2 * height : 3 * height],
        hop * right_lead[:, :height] * full_core,
    )

    # The uniform orbit under cyclic shifts is stationary. Its squared column
    # and row norms are each the squared Frobenius norm divided by height.
    def norm_squared(matrix):
        return sum((value * value.conjugate()).expand() for value in matrix)

    squared_norm = norm_squared(full_core) / height
    for transpose in (False, True):
        block = full_core.T if transpose else full_core
        assert squared_norm == sum(norm_squared(block[:, y]) for y in range(height)) / height
    factor = 1 + (hop / eta) ** 2
    slab = norm_squared(core) / height
    half_space = norm_squared(full[2 * height :, 2 * height : 3 * height]) / height
    assert factor**-4 * slab <= half_space <= factor**5 * slab


def check_gradient():
    # Anchor at the last site. Verify the determinant polynomial behind the
    # free/anchored eigenvalue formula and the signed marked-vector factor.
    cosine = symbols("c")
    previous, current = 1, 2 * cosine - 1
    for length in range(1, 8):
        difference = eye(length)
        for index in range(length - 1):
            difference[index, index + 1] = -1
        polynomial = (difference.T * difference).charpoly().as_poly()
        assert (polynomial.eval(2 - 2 * cosine) * (-1) ** length - current).expand() == 0
        previous, current = current, 2 * cosine * current - previous

        hop = Rational(2, 5)
        amplitudes = [1] + [Rational((-1) ** index * (index + 2), 3)
                            for index in range(1, length + 1)]
        conductance = Matrix.diag(*[hop * abs(first * second)
                                   for first, second in zip(amplitudes, amplitudes[1:])])
        determinant_squared = conductance.det() / Matrix.diag(*amplitudes[:-1]).det() ** 2
        assert determinant_squared == hop**length * abs(amplitudes[-1])


def root_bounds(value, degree):
    lower, upper = Fraction(0), max(Fraction(1), value)
    for _ in range(90):
        midpoint = (lower + upper) / 2
        if midpoint**degree <= value:
            lower = midpoint
        else:
            upper = midpoint
    return lower, upper


def arctan_bounds(inverse_argument):
    argument = Fraction(1, inverse_argument)
    terms = [(-1) ** index * argument**(2 * index + 1) / (2 * index + 1)
             for index in range(40)]
    lower = sum(terms)
    return lower, lower + argument**81 / 81


def check_constants():
    # Machin's identity with alternating series bounds.
    small_lower, small_upper = arctan_bounds(5)
    large_lower, large_upper = arctan_bounds(239)
    pi_lower = 16 * small_lower - 4 * large_upper
    pi_upper = 16 * small_upper - 4 * large_lower
    assert 3 < pi_lower < pi_upper < Fraction(22, 7)

    # Gamma(1/14): integrate the two bounding Taylor polynomials on [0,48].
    # The remaining integral is at most 48**(-13/14)*exp(-48) < 2**(-48).
    terms = [Fraction((-48) ** index * 14, factorial(index) * (14 * index + 1))
             for index in range(202)]
    power_lower, power_upper = root_bounds(Fraction(48), 14)
    gamma_lower = power_lower * sum(terms)
    gamma_upper = power_upper * sum(terms[:-1]) + Fraction(1, 2**48)
    h0 = Fraction(20, 237)
    combined_lower, combined_upper = root_bounds(h0**6 / 8, 7)
    sqrt_pi_lower = root_bounds(pi_lower, 2)[0]
    sqrt_pi_upper = root_bounds(pi_upper, 2)[1]
    multiplier = Fraction(2693851, 10**6) * Fraction(5464, 10**4)
    endpoint_lower = multiplier * gamma_lower * combined_lower / sqrt_pi_upper
    endpoint_upper = multiplier * gamma_upper * combined_upper / sqrt_pi_lower
    assert Fraction(999886, 10**6) < endpoint_lower < endpoint_upper < Fraction(999887, 10**6)
    assert (1 + 4 * h0**2) / (4 * h0**2) == Fraction(57769, 1600)

    # Scalar loss checks at v=100. Each function is decreasing for v>=100.
    # Replace e by 2 to bound each exponential from above.
    assert 1616 * 1000 < 2**100
    assert 68 * 100 < 2**10000
    assert 5 * 100 < 2**800
    assert 8 * 100 < 2**50
    assert 36 * 100 < 2**25000
    assert 32 * pi_upper**2 * 4 < 36**2
    assert pi_upper**2 < 24
    assert 2000 * 10000**2 + 16 == 200000000016


if __name__ == "__main__":
    check_leads()
    check_gradient()
    check_constants()
    print("Exact checks passed: shared-column lead identities, anchored gradient "
          "characteristic polynomials, determinant factors, and rational constant bounds.")
