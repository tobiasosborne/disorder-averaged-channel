import json, sys
from fractions import Fraction as F
from math import comb
def load(fn, s2):
    P = json.load(open(fn)); out = []
    for m in P:
        out.append(sum(F(int(v)) * s2 ** (int(p) // 2) for p, v in m.items()))
    return out   # out[k] = m_{2k} (unnormalised)
def solve(G, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(G)]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i] / M[i][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def DN(m, N):   # optimal (Christoffel) lower bound, normalised by m_0
    b = [m[i] for i in range(1, N + 1)]; G = [[m[i + j] for j in range(1, N + 1)] for i in range(1, N + 1)]
    x = solve(G, b); return sum(bi * xi for bi, xi in zip(b, x)) / m[0]
def BN(m, N, L2):  # Laguerre trial polynomial q_N(u) = 1F1(-N;3/2;u), u = w^2/L^2
    c = [F(1)]
    for j in range(N): c.append(c[-1] * F(-N + j) / (F(3, 2) + j) / (j + 1))
    return (m[0] - sum(c[i] * c[j] * m[i + j] / L2 ** (i + j) for i in range(N + 1) for j in range(N + 1))) / m[0]
if __name__ == '__main__':
    fn = sys.argv[1]; s2 = F(sys.argv[2]); L2 = F(sys.argv[3]) if len(sys.argv) > 3 else None
    m = load(fn, s2); print('moments/m0:', [str(x / m[0]) for x in m][:6], '...')
    for N in range(1, (len(m) - 1) // 2 + 1):
        d = DN(m, N); print('N=%d  D_N = %.10f' % (N, float(d)), ('  B_N(L2=%s) = %.8f' % (L2, float(BN(m, N, L2)))) if L2 else '', '   exact:', d if N == 4 else '')
