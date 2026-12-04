"""Re-run the certificates with explicit interval hulls and coverage checks."""
import builtins
import sys
from math import factorial
from pathlib import Path

from mpmath import iv

SOURCE = Path(__file__).resolve().parent.parent / 'scratch4'


def gamma_inverse_integer(m):
    """Enclose Gamma(1/m) by integrating the exponential Taylor polynomial."""
    digits = iv.dps
    iv.dps = 65
    cutoff, degree = 48, 260
    a = iv.mpf(1) / m
    factor = m * iv.mpf(cutoff)**a
    polynomial = sum(
        iv.mpf((-cutoff)**j) / (factorial(j)*(m*j+1))
        for j in range(degree+1)
    )
    error = factor * cutoff**(degree+1) / (factorial(degree+1)*(m*(degree+1)+1))
    tail = iv.mpf(cutoff)**(a-1) * iv.exp(-cutoff)
    # Even Taylor order gives an upper polynomial and a negative remainder.
    gamma = factor * polynomial - iv.mpf([0, error.b]) + iv.mpf([0, tail.b])
    iv.dps = digits
    return gamma


def interval_extreme(extreme):
    def enclose(*args):
        choices = list(args[0]) if len(args) == 1 else args
        if not any(hasattr(x, '_mpi_') for x in choices):
            return extreme(choices)
        intervals = [iv.mpf(x) for x in choices]
        return iv.mpf([extreme(x.a for x in intervals), extreme(x.b for x in intervals)])
    return enclose


def run(body, filename, name='__main__'):
    scope = dict(__name__=name, max=interval_extreme(builtins.max),
                 min=interval_extreme(builtins.min),
                 gamma_inverse_integer=gamma_inverse_integer)
    exec(compile(body, str(SOURCE / filename), 'exec'), scope)
    return scope


def pivot(args):
    sys.argv = ['pivot.py', *args]
    body = (SOURCE / 'pivot.py').read_text()
    body = body.replace('iv.gamma((1-S)/2)', 'gamma_inverse_integer(14)')
    body = body.replace('accepted=[]', 'accepted=[]\nleaves=[]').replace(
        'accepted.append(val);return', 'accepted.append(val);leaves.append((k,K,a,A));return'
    )
    scope = run(body, 'pivot.py')
    leaves, P = scope['leaves'], scope['param']
    edges = sorted({x for leaf in leaves for x in leaf[:2]})
    assert (edges[0], edges[-1]) == (0, P)
    for left, right in zip(edges, edges[1:]):
        vertical = sorted((a, A) for k, K, a, A in leaves if k <= left < right <= K)
        assert vertical[0][0] == 0 and vertical[-1][1] is None
        assert all(A == b for (_, A), (b, _) in zip(vertical, vertical[1:]))
    print('Exact rectangle coverage through k=1 and infinite A tail in each slab', flush=True)


def bands():
    body = (SOURCE / 'bands.py').read_text()
    body = body.replace('iv.gamma((1-s)/2)', 'gamma_inverse_integer(2*si)')
    body = body.replace(
        'int(np.sum(ints))',
        'sum(int(cell) for cell in ints)'
    )
    body = body.replace(
        '  d0=dens',
        '  assert l >= 0 or l < 0, (j, e, q, l)\n  d0=dens'
    )
    # Recalculate upper primitive values directly, and verify the original
    # shortcut bounds them in the outward direction on every used index.
    body = body.replace(
        ' # Lower/upper signed primitive',
        ' for j in range(len(pu)):\n'
        '  x = ((I(j)/(2*N))**(1-s))/(1-s)\n'
        '  assert I(int(pu[j]))/Q >= x\n'
        ' # Lower/upper signed primitive'
    )
    scope = run(body, 'bands.py')
    for args in [('6', 5, '2.10', '.956'), ('4', 6, '2.54', '1.263'),
                 ('2.309', 8, '3.46', '1.925')]:
        scope['test'](*args)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        pivot(sys.argv[1:])
    else:
        bands()
