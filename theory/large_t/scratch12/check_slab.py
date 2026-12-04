"""Exact checks of the column identities in REPORT12 on an open 6 by 3 patch."""

from functools import lru_cache

from sympy import I, Matrix, Rational, eye, zeros
from sympy.polys.matrices import DomainMatrix

HEIGHT = 3
HOP = Rational(1, 3)
ENERGY = Rational(2, 7) + I * Rational(3, 5)
ID = eye(HEIGHT)


def diagonal_block(column):
    block = zeros(HEIGHT)
    for y in range(HEIGHT):
        block[y, y] = Rational(column * column - 2 * column * y + 3 * y, 7) - ENERGY
        if y:
            block[y, y - 1] = block[y - 1, y] = -HOP
    return block


@lru_cache(None)
def resolvent(first, last):
    dimension = HEIGHT * (last - first + 1)
    operator = zeros(dimension)
    for x in range(first, last + 1):
        col = HEIGHT * (x - first)
        operator[col:col + HEIGHT, col:col + HEIGHT] = diagonal_block(x)
        if x > first:
            operator[col - HEIGHT:col, col:col + HEIGHT] = -HOP * ID
            operator[col:col + HEIGHT, col - HEIGHT:col] = -HOP * ID
    return DomainMatrix.from_Matrix(operator).to_field().inv().to_Matrix()


def block(first, last, output, source):
    row = HEIGHT * (output - first)
    col = HEIGHT * (source - first)
    return resolvent(first, last)[row:row + HEIGHT, col:col + HEIGHT]


def check(left, right):
    assert (left - right).applyfunc(lambda entry: entry.expand()) == zeros(*left.shape)


for seam in range(5):
    inner = block(0, 5, seam, seam + 1)
    left = block(0, seam, seam, 0)
    right = block(seam + 1, 5, 5, seam + 1)
    check(block(0, 5, 5, 0), HOP * right * (ID + HOP * inner) * left)


def attach(first, last, endpoint, other, lead, start, end):
    detached = block(first, last, endpoint, endpoint)
    surface = block(lead, lead, lead, lead)
    attached = block(start, end, endpoint, endpoint)
    direct = ID + HOP**2 * surface * attached
    inverse = ID - HOP**2 * surface * detached
    check(direct * inverse, ID)
    check(inverse * direct, ID)
    check(block(start, end, other, endpoint),
          block(first, last, other, endpoint) * direct)


attach(1, 4, 1, 4, 0, 0, 4)
attach(0, 4, 4, 1, 5, 0, 5)

for n in range(1, 7):
    previous = zeros(HEIGHT, 1)
    initial = Matrix([0, 1, 0])
    current = initial
    for x in range(n):
        following = (diagonal_block(x) * current / HOP - previous).applyfunc(
            lambda entry: entry.expand()
        )
        previous, current = current, following
    check(block(0, n - 1, 0, n - 1) * (HOP * current), initial)

print("Exact identities passed: 5 slab cuts, 2 lead attachments, 6 transfer lengths.")
