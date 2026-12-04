"""Exact cofactor and absorption checks on 13 sites with two attached intervals."""
import sympy as sp

Q = sp.Rational
h = Q(2, 5)
z = Q(1, 7) + sp.I / 9
sites = [Q((7 * i * i + 3 * i + 1) % 17 - 8, 6) for i in range(13)]
H = sp.diag(*sites)
for i in range(12):
    H[i, i + 1] = H[i + 1, i] = -h
left, right = 3, 10
n = right - left
res = H - z * sp.eye(13)
gl = res[:left, :left].inv()
gr = res[right + 1:, right + 1:].inv()
al, ar = h**2 * gl[-1, -1], h**2 * gr[0, 0]
D = [sp.Integer(1), sp.cancel((sites[left] - z - al) / h)]
for j in range(left + 1, right):
    D.append(sp.cancel((sites[j] - z) / h * D[-1] - D[-2]))
center = sp.cancel(z + ar + h * D[-2] / D[-1])
full = res.inv()
assert sp.cancel(full[left, right] - 1 / (D[-1] * (sites[right] - center))) == 0
prefix = res[left:right, left:right]
prefix[0, 0] -= al
for length in range(1, n + 1):
    green = prefix[:length, :length].inv()
    for k in range(1, length + 1):
        suffix = res[left+k:left+length, left+k:left+length]
        det = suffix.det() / h**(length-k)
        assert sp.cancel(det - h*D[length]*green[0, k-1]) == 0
mass = sum(sp.cancel(d * sp.conjugate(d)) for d in D)
abs_end = sp.cancel(D[-1] * sp.conjugate(D[-1]))
assert sp.cancel(sp.im(center)*abs_end - sp.im(z)*mass) >= 0
# One-cut identity for the complex half-line formula, before averaging.
tail = res[right:, right:].inv()
lhs = sum(sp.cancel(abs(full[left, i])**2) for i in range(right, 13))
rhs = abs(full[left, right - 1])**2 * h**2 * sp.im(tail[0, 0]) / sp.im(z)
assert sp.cancel(lhs - rhs) == 0
print("28 suffix cofactors, the endpoint cofactor, absorption bound and tail identity passed.")
