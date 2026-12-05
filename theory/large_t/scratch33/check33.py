"""Exact checks of the port, shear, and energy-cell identities in REPORT33."""
from sympy import I, Matrix, Rational as R, eye, zeros, simplify, symbols, diff, integrate, limit, oo


def strip_check(width, columns):
    n = width * columns
    h = R(2, 5)
    ham = zeros(n)
    for i in range(n):
        ham[i, i] = R(i * i - 3 * i + 2, 7)
        if i % width + 1 < width:
            ham[i, i + 1] = ham[i + 1, i] = -h
        if i + width < n:
            ham[i, i + width] = ham[i + width, i] = -h
    ports = [0, n - 1]
    other = [i for i in range(n) if i not in ports]
    deleted = ham.extract(other, other)
    coupling = ham.extract(other, ports)
    energy, eta = R(-4, 9), R(2, 7)
    z = energy + I * eta
    resolvent = (deleted - z * eye(n - 2)).inv()
    lifted = zeros(n, 2)
    lifted[0, 0] = lifted[n - 1, 1] = 1
    internal = -resolvent * coupling
    for j, site in enumerate(other):
        lifted[site, :] = internal[j, :]
    gram = (lifted.H * lifted).applyfunc(simplify)
    self_energy = (z * eye(2) + coupling.T * resolvent * coupling).applyfunc(simplify)
    g = self_energy[0, 1] - ham[ports[0], ports[1]]
    assert (self_energy - self_energy.H).applyfunc(simplify) == 2 * I * eta * gram
    port_inverse = (ham.extract(ports, ports) - self_energy).inv()
    assert simplify(port_inverse[0, 1] - (ham - z * eye(n)).inv()[0, n - 1]) == 0
    for col in range(columns - 1):
        left = lifted[col * width:(col + 1) * width, :]
        right = lifted[(col + 1) * width:(col + 2) * width, :]
        current = h * (left.T * right - right.T * left)[0, 1]
        assert simplify(current - g) == 0
    poly = simplify(g * (deleted - z * eye(n - 2)).det())
    denominator = ((deleted - energy * eye(n - 2)) ** 2 + eta**2 * eye(n - 2)
                   + coupling * coupling.T).det()
    assert simplify(poly * poly.conjugate() / denominator - g * g.conjugate() / gram.det()) == 0


def scalar_checks():
    a, b, p, c, t = symbols('a b p c t', real=True)
    quadratic = b * (t**2 + a**2) + 2 * p * c * t + a * (p**2 - c**2)
    assert simplify(b * quadratic - ((b*t+p*c)**2 + (a*b-c**2)*(a*b+p**2))) == 0
    one = Matrix([[R(1, 3), 2], [0, 3]])
    middle = Matrix([[R(1, 5), -1], [0, 5]])
    last = Matrix([[7, 6], [0, R(1, 7)]])
    shear = Matrix([[1,t],[0,1]])
    d_right = (last * middle * shear * one).diff(t)
    d_balanced = (last * (middle + Matrix([[0,t],[0,0]])) * one).diff(t)
    assert d_right == Matrix([[0, R(21,5)],[0,0]])
    assert d_balanced == Matrix([[0,21],[0,0]])
    kernel = 1/(1+t**2)
    u = symbols('u', positive=True)
    primitive = (t-u)*diff(kernel, t) - kernel
    assert simplify(diff(primitive,t) - (t-u)*diff(kernel,t,2)) == 0
    assert limit(primitive, t, oo) == 0
    assert simplify(-primitive.subs(t,u) - 1/(1+u**2)) == 0
    assert integrate(t*(2+6*t**2)/(1+t**2)**3,(t,0,oo)) == 2


if __name__ == '__main__':
    strip_check(2, 5)
    strip_check(3, 4)
    scalar_checks()
    print('Exact checks passed on 2 x 5 and 3 x 4 strips, both shear coordinates, and both scalar kernels.')
