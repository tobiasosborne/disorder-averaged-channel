"""Exact curvature of the all-positive, log-amplitude plateau density on an open 9x9.
Bareiss pivots are (value, first derivative, second derivative) at the origin.
"""
from fractions import Fraction

side = 9
sites = [(i,j) for i in range(side) for j in range(side)]
root = sites.index((4,4))
others = [s for s in range(len(sites)) if s != root]
edges = [(i,j) for i,(x,y) in enumerate(sites) for j in range(i)
         if abs(x-sites[j][0])+abs(y-sites[j][1]) == 1]
f = [x-4 for x,y in sites]
n = len(sites)
matrix = [[[0,0,0] for _ in sites] for _ in sites]
degree, first, second = [0]*n, [0]*n, [0]*n
for i,j in edges:
    w = f[i]+f[j]
    for v,z in ((i,j),(j,i)):
        degree[v] += 1
        first[v] += f[z]-f[v]
        second[v] += (f[z]-f[v])**2
        for k,deriv in enumerate((1,w,w*w)):
            matrix[v][v][k] += deriv
            matrix[v][z][k] -= deriv

def product(a,b):
    return (a[0]*b[0], a[1]*b[0]+a[0]*b[1],
            a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])

def quotient(a,b):
    y0,r0 = divmod(a[0],b[0])
    y1,r1 = divmod(a[1]-b[1]*y0,b[0])
    y2,r2 = divmod(a[2]-2*b[1]*y1-b[2]*y0,b[0])
    assert not (r0 or r1 or r2)
    return (y0,y1,y2)

m = [[tuple(matrix[i][j]) for j in others] for i in others]
prev = (1,0,0)
for k in range(len(m)-1):
    pivot = m[k][k]
    for i in range(k+1,len(m)):
        for j in range(k+1,len(m)):
            a = product(pivot,m[i][j])
            b = product(m[i][k],m[k][j])
            m[i][j] = quotient(tuple(x-y for x,y in zip(a,b)),prev)
    prev = pivot
trees, t1, t2 = m[-1][-1]
tree_variance = Fraction(t2,trees)-Fraction(t1,trees)**2
mean_degree = Fraction(sum(degree),n)
action = sum(x*x for x in first)+sum((d-mean_degree)*v for d,v in zip(degree,second))
norm = 4*(Fraction(sum(x*x for x in f),n)-Fraction(sum(f),n)**2)
sigma = Fraction(2309,1000)
curvature = action/sigma**2 + norm - tree_variance
print("spanning trees =",trees)
print("second derivative of centered Gaussian cost before sigma^-2 =",action)
print("second derivative of log normalization =",norm)
print("second derivative of log tree determinant =",tree_variance)
print("plateau negative-log-density curvature =",curvature,"=",float(curvature))
assert action == 32 and norm == Fraction(80,3) and curvature < -19
