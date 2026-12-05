from fractions import Fraction as F
from math import factorial
for t in map(F,['1','4.7','6','8','12','16']):
    loss=lambda r:4*6**r*t**(2*r+2)/factorial(r+1)**2
    print(str(t),*[next(r for r in range(200) if loss(r)<=tol) for tol in (F(1,100),F(1,1000),F(1,200)**2)])
for r in range(0,20):
    shell={(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)==r}
    edges=sum(abs(x+dx)+abs(y+dy)==r+1 for x,y in shell for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)])
    assert edges==8*r+4
print('edge counts through r=19 exact')
