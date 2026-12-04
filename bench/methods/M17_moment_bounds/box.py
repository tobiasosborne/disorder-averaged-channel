"""Exact mixed moment matrices and a compression of the operator SDP."""
from dataclasses import dataclass
from math import factorial
from pathlib import Path

from flint import arb, arb_mat, fmpq_mat, fmpq_poly

from moments import Q, integrate, principal, TAYLOR


@dataclass
class Gram:
    w: int
    scale: Q
    outside: list
    inside: list
    cost: dict

    @property
    def order(self):
        return len(self.outside)-1

    def dos(self):
        return [self.inside[k][k] + self.outside[k][k] for k in range(self.order+1)]


def read_gram(w):
    rows = [line.split(",") for line in Path(f"gram_{w}.txt").read_text().splitlines()]
    factor = Q(rows[0][1])
    cost = {}
    for row in rows:
        if row[0] == "cost":
            k, count, seconds = row[1:]
            cost[int(k)] = int(count), float(seconds)
    d = max(cost)
    a = Q(8+w, 2)
    matrices = [[[Q(0) for _ in range(d+1)] for _ in range(d+1)] for _ in range(2)]
    for tag, *entries in rows:
        if tag != "moment":
            continue
        j, k, out = map(int, entries[:3])
        den, num = entries[3:]
        matrices[out][j][k] += Q(num) / Q(den)
    for matrix in matrices:
        for j in range(len(matrix)):
            for k in range(j, len(matrix)):
                matrix[j][k] /= (factor*a)**(j+k)
                matrix[k][j] = matrix[j][k]
    gram = Gram(w, a, matrices[1], matrices[0], cost)
    for j in range(d+1):
        for k in range(d+1):
            if (j+k) % 2:
                assert gram.inside[j][k]+gram.outside[j][k] == 0
            else:
                assert gram.inside[j][k]+gram.outside[j][k] == gram.dos()[(j+k)//2]
    return gram


def crosscheck_taylor(gram):
    """Compare exact independently averaged outside Taylor coefficients with M04."""
    for order in range(0, min(22, gram.order+4)+1, 2):
        got = sum(gram.outside[j][order-j] * (-1)**(order//2+j)
                  * gram.scale**order / (factorial(j)*factorial(order-j))
                  for j in range(max(0, order-gram.order), min(order, gram.order)+1))
        expected = sum(Q(row["coefficients"][(order-row["h"])//2])
                       * Q(gram.w, 2)**(order-row["h"])
                       for row in TAYLOR if row["R"] == 3 and 0 <= order-row["h"] <= row["D"])
        assert got == expected, (gram.w, order, got, expected)
    return min(22, gram.order+4)


def moment_polynomial_for_interpolation(dos, degree):
    # The monic orthogonal polynomial of degree degree+1 on the even DOS.
    parity = (degree+1) % 2
    k = (degree+1)//2
    gram = fmpq_mat([[dos[i+j+parity] for j in range(k)] for i in range(k)])
    coeff = gram.solve(fmpq_mat([[-dos[i+k+parity]] for i in range(k)]))
    poly = fmpq_poly([coeff[i, 0] for i in range(k)]+[Q(1)])
    roots = poly.numer().complex_roots()
    assert len(roots) == k and all(m == 1 and x.imag.is_zero() and 0 < x.real < 1
                                   for x, m in roots)
    nodes = []
    for x, _ in roots:
        x = x.real.sqrt()
        nodes.extend([-x, x])
    if parity:
        nodes.append(arb(0))
    squared = poly**2 * fmpq_poly([0]*parity+[1])
    if squared.degree() < len(dos):
        norm2 = arb(integrate(squared, dos))
    else:
        # The leading coefficient is 1, so only the largest possible next
        # moment is needed. The upper principal rule supplies it exactly.
        assert squared.degree() == len(dos)
        y, weights = principal(dos, True)
        norm2 = (arb(integrate(squared, dos)) +
                 sum(w*x**len(dos) for x, w in zip(y, weights))).upper()
    return nodes, norm2


def interpolation(nodes, norm2, z):
    matrix = arb_mat([[x**i if i else arb(1) for i in range(len(nodes))] for x in nodes])
    trig = [(arb(z)*x).sin_cos() for x in nodes]
    rhs = arb_mat([[cos, -sin] for sin, cos in trig])
    coeff = matrix.solve(rhs)
    re, im = ([coeff[i, j] for i in range(len(nodes))] for j in range(2))
    epsilon = arb(z)**len(nodes)/factorial(len(nodes))*norm2.sqrt()
    return re, im, epsilon.upper()


def chebyshev(degree, z):
    u = fmpq_poly([0, 1])
    polys = [fmpq_poly([1]), u]
    for _ in range(2, degree+1):
        polys.append(2*u*polys[-1]-polys[-2])
    z = arb(z)
    re = [arb(0) for _ in range(degree+1)]
    im = re.copy()
    for k, poly in enumerate(polys):
        c = z.bessel_j(k)*(1 if k == 0 else 2)*(-1)**((k+1)//2)
        target = im if k%2 else re
        for j, entry in enumerate(poly):
            target[j] += c*arb(entry)
    start = degree+1
    end = max(start+20, int(float(z))+30)
    ratio = (z/2)/(end+2)
    epsilon = (2*sum(abs(z.bessel_j(k)) for k in range(start, end+1))
               + 2*(z/2)**(end+1)/(factorial(end+1)*(1-ratio)))
    return re, im, epsilon.upper()


def form(matrix, re, im):
    return sum(arb(matrix[j][k])*(re[j]*re[k]+im[j]*im[k])*(2 if k < j else 1)
               for j in range(len(re)) for k in range(j+1) if matrix[j][k])


def clamp(x):
    return max(arb(0), min(arb(1), x))


def compressed_sdp(q, total, epsilon):
    """Exact 2-by-2 SDP consequence of 0 <= K <= I and ||f-p|| <= epsilon."""
    if total.lower() <= 0:
        return arb(0), arb(1)
    gamma = ((1+total-epsilon**2)/(2*total.sqrt())).lower()
    if gamma <= 0:
        return arb(0), arb(1)
    if gamma > 1:
        raise ArithmeticError("Inconsistent state norm and error")
    fraction = q/total
    lower, upper = clamp(fraction.lower()), clamp(fraction.upper())
    sine = (1-gamma**2).sqrt()
    if lower > sine.upper()**2:
        lo = (gamma*lower.sqrt()-sine*(1-lower).sqrt())**2
    else:
        lo = arb(0)
    if upper < gamma**2:
        hi = (gamma*upper.sqrt()+sine*(1-upper).sqrt())**2
    else:
        hi = arb(1)
    return clamp(lo.lower()), clamp(hi.upper())


class BoxProblem:
    def __init__(self, gram):
        self.gram = gram
        self.interpolators = {
            d: moment_polynomial_for_interpolation(gram.dos(), d)
            for d in (gram.order-1, gram.order)
        }

    def bound(self, t):
        z = self.gram.scale*t
        degree = self.gram.order
        candidates = {"chebyshev": chebyshev(degree, z)}
        for d, (nodes, norm) in self.interpolators.items():
            candidates[f"interpolation_{d}"] = interpolation(nodes, norm, z)
        output = {}
        for label, (re, im, eps) in candidates.items():
            q = form(self.gram.outside, re, im)
            total = q+form(self.gram.inside, re, im)
            lo, hi = compressed_sdp(q, total, eps)
            output[label] = (lo, hi, eps, q)
        lo = max(values[0] for values in output.values())
        hi = min(values[1] for values in output.values())
        return lo, hi, output
