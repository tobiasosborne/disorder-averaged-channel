"""Referee checks for REVIEW_T5a. All comparisons and identities are exact."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import re

import sympy as sp


def check_enclosure():
    ell = 10**7
    log_ell_upper = Q(81, 5)
    assert sum(log_ell_upper**i / factorial(i) for i in range(101)) > ell
    assert sum(Q(3)**i / factorial(i) for i in range(5)) > 14
    assert Q(11, 2)**2 * Q(44, 7) < 14**2  # 2e/M < 14
    assert Q(12, 25) - Q(19, 40) == Q(1, 200)
    assert 12 * log_ell_upper + 19 < Q(ell, 1000)
    assert 100 * ell**2 * (4 * ell) <= ell**10
    assert 100 * ell**2 * (2 * ell) * ell**2 <= ell**10
    assert 51 * ell**10 < ell**14
    assert Q(ell, 40) + 1 <= Q(ell, 16)
    assert 14 * log_ell_upper - ell < Q(-ell, 250)


def check_coupling_and_interpolation():
    assert 2 * 4**(2 * 3 - 1) == 2048
    assert 40 * 2 == 80
    assert 80 * 16**4 * 7**16 == 174_236_267_024_749_690_880
    assert 6**3 < 2**8  # 6^(3/8) < 2
    assert 1 + 3 + 2 + 144 * 6 == 870 < 900
    assert 900 * 8 < 100**2
    assert 8 * 4 < 6**2

    ratio = sp.symbols("ratio")
    for steps in range(1, 8):
        series = sum(ratio**j for j in range(steps))
        assert sp.expand((1 - ratio) * series - (1 - ratio**steps)) == 0
    assert sum(Q(1, 2**j) for j in range(8)) == 2 * (1 - Q(1, 2**8))

    # H_1 = 5, j_1 = 2 gives the step log_2(9/8).
    # In the multiplicative coordinates for residues, one turn is a factor 2.
    step = Q(9, 8)
    assert step**5 < 2 < step**6
    residues = [step**j for j in range(6)]
    assert max(b / a for a, b in zip(residues, residues[1:] + [2])) == step
    for k in (1, 5, 23):
        start = k * 3**10
        for n in (start, start + 1, start * 2 - 1, start * 100 + 7):
            lengths = []
            for j in range(6):
                base = k * 3**(2*j)
                exponent = ((n - 1) // base).bit_length()
                lengths.append(base << exponent)
            closest = min(lengths)
            assert n <= closest and Q(closest, n) <= step


def check_rectangle():
    h = sp.Rational(3, 5)
    energy = sp.Rational(2, 9)
    fresh = sp.symbols("s0:4", real=True)

    def is_bond(x, y):
        return int(sum(abs(a - b) for a, b in zip(x, y)) == 1)

    def injection(sites, port):
        return sp.Matrix([h * is_bond(x, port) for x in sites])

    for n in (2, 3):
        sites = [(i, j) for i in range(1, 2*n + 1) for j in (1, 2)]
        seam = [x for x in sites if x[0] in (n, n + 1)]
        values = {x: energy + h * (n - 1) * (1 if x[0] < n else -1)
                  for x in sites}
        values.update(zip(seam, fresh))

        def detuning(selected):
            return sp.Matrix([
                [values[x] - energy if x == y else -h * is_bond(x, y)
                 for y in selected]
                for x in selected
            ])

        for r in (1, 2):
            left, right = (n, r), (n + 1, r)
            keep = [x for x in sites if x not in (left, right)]
            pencil = detuning(keep)
            source_l = injection(keep, left)
            source_r = injection(keep, right)
            determinant = sp.simplify(pencil.det())
            assert determinant != 0 and not determinant.free_symbols
            assert sp.simplify((pencil + source_r * source_l.T / h).det()) == 0

            side_dets = []
            for port, direction, far in ((left, -1, (1, r)),
                                         (right, 1, (2*n, r))):
                slab = [x for x in sites if direction * (x[0] - port[0]) > 0]
                survivor = (port[0], 3-r)
                keep_side = slab + [survivor]
                matrix = detuning(keep_side)
                side_dets.append(sp.simplify(matrix.det()))
                response = matrix.inv() * injection(keep_side, port)
                slope = sp.diff(response[keep_side.index(far)], values[survivor])
                assert sp.simplify(slope**2 - h**-2) == 0
            assert determinant == sp.prod(side_dets)


def check_chain_formulas():
    y = sp.symbols("y", positive=True)
    j = sp.symbols("j", integer=True, positive=True)
    t = sp.symbols("t", positive=True)
    original_pair = 2 * (1 - 4 * (j*y)**2) * sp.exp(-2 * (j*y)**2)
    derivative = 8 * j**2 * y * (4*(j*y)**2 - 3) * sp.exp(-2*(j*y)**2)
    assert sp.simplify(sp.diff(original_pair, y) - derivative) == 0
    reciprocal_term = sp.sqrt(2*sp.pi) * sp.pi**2 * y**-3 * j**2
    reciprocal_term *= sp.exp(-j**2 * sp.pi**2 / (2*y**2))
    factor = (j**2 * sp.pi**2 / y**2 - 3) / y
    assert sp.simplify(sp.diff(reciprocal_term, y) - factor*reciprocal_term) == 0

    for degree in range(1, 9):
        norm_sum = 0
        for index in range(degree + 1):
            basis = sp.Poly(comb(degree, index) * y**index
                            * (1-y)**(degree-index), y)
            norm_sum += sum(abs(c) for c in basis.all_coeffs())
        assert norm_sum == 3**degree
    assert ((10**8) * 8) // 16 > 6**4  # lower bound for N at (A)
    assert 5*3 + 6*3**2*Q(1, 2) + 4*3 < 100  # ordinary error / w

    assert sp.integrate(y * sp.exp(-y), (y, 0, sp.oo)) == 1
    assert sp.integrate(-y * sp.log(y), (y, 0, 1)) == Q(1, 4)
    assert sp.integrate(y**2 * sp.exp(-y), (y, 0, sp.oo)) == 2
    # Substitution y = 2t in y*exp(-y/2) dy.
    assert sp.simplify((y*sp.exp(-y/2)).subs(y, 2*t)*2
                       - 4*t*sp.exp(-t)) == 0
    assert 3*3 + Q(128, 4) + Q(108, 4) < 100

    h, x, gamma = sp.symbols("h x gamma", positive=True)
    rescaled = 100 * (1+h)**6 * (2*x + 2*h)**6 * (x + 2*h)**28
    assert sp.expand(rescaled.subs(h, 0)) == 6400*x**34
    assert 35 * 20 * 100 == 70000
    assert 6 * 100 == 600
    assert 3 * 20 * 100 == 6000
    u = gamma**4 / (2**16 * (1+h))
    assert sp.simplify(2*h/u - 2**17*h*(1+h)/gamma**4) == 0

    for end, middle in ((Q(1, 4), Q(2, 3)), (Q(3, 2), Q(4)), (Q(1), Q(1))):
        squared_sum = 1 + middle**2 + end**2
        assert end / squared_sum <= min(end, 1/end)
    scale = sp.symbols("scale", positive=True)
    # x = exp(2*y0) in the common-height integral defining the open weight.
    assert sp.integrate(sp.exp(-scale*x)/2, (x, 0, sp.oo)) == 1/(2*scale)


def check_onset():
    root = Path(__file__).resolve().parents[3]
    assert (root / "CLAUDE.md").is_file()
    report = (root / "theory/large_t/REPORT34.md").read_text()
    report = report.split("## 2. Notation and constants")[1].split("## 3. Proofs")[0]
    node = (root / "nodes/cr-abel.tex").read_text().split(r"\end{statement}")[0]

    for file_content in (report, node):
        file_content = file_content.replace(r"\,", "").replace("10^{8}", "10^8")
        assert r"^{10^{12}}" in file_content
        assert r"^{10^8}" in file_content
        assert r"d_0(h,1/2)" in file_content
        assert r"(2+" in file_content and r")^{4}" in file_content
        assert re.search(r"\(1\+j\)\^8", file_content)
        assert r"^{20}" in file_content
    assert 10**12 // 10000 == 10**8
    assert 10**8 // 100 > 1000
    assert 10**8 > 100


if __name__ == "__main__":
    check_enclosure()
    check_coupling_and_interpolation()
    check_rectangle()
    check_chain_formulas()
    check_onset()
    print("All exact checks passed.")
