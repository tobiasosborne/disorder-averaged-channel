"""Integer Taylor integration on [0,20] for the infinite clean lattice, eta=J=1."""
from math import comb, factorial
from fractions import Fraction as F

order = 640
end = 20
pascal = [[1]]
for k in range(order):
    row = pascal[-1]
    pascal.append([1]+[a+b for a,b in zip(row,row[1:])]+[1])

def square(sequence, parity):
    return [sum(pascal[n][k]*sequence[k]*sequence[n-k] for k in range(parity,n+1,2))
            if n%2==0 else 0 for n in range(order+1)]

s = [0]*(order+1)
for j in range(11):
    jj = [(-1)**((n-j)//2)*pascal[n][(n-j)//2] if n>=j and (n-j)%2==0 else 0
          for n in range(order+1)]
    for n,value in enumerate(square(jj,j%2)):
        s[n] += (1 if j==0 else 2)*value
ret = square(s,0)
p = [-v for v in ret]
p[0] += 1
weighted = [(-1)**n*sum(pascal[n][k]*p[k] for k in range(0,n+1,2)) for n in range(order+1)]
integ = sum(F(a*end**(k+1),factorial(k+1)) for k,a in enumerate(weighted))
err = F(end*(9*end)**(order+1),factorial(order+1))
tail = 1/sum(F(end**k,factorial(k)) for k in range(100))
assert integ-err > F('0.00283788') and integ+err+tail < F('0.00283790')
print('clean certified:',float(integ-err),float(integ+err+tail))
# REPORT43 clock integration, with ceiling one on the last ray (fewer inputs).
breaks = '1 2 3 4.25 4.44 4.5 4.6 4.629085 4.75 4.85 5 5.5 6 6.5 7 8 9'.split()
ceilings = list(map(F, '0.00000000000000228 0.00000000692711118 0.00002956604256144 0.002902765 0.005559749 0.006673598 0.009113702 0.009999983 0.014569692 0.019650379 0.030186561 0.102032213 0.244507900 0.419919402 0.538707043 0.715595742 0.914480496 1'.split()))
upper = ceilings[0]
for k,t in enumerate(map(F,breaks)):
    upper += (ceilings[k+1]-ceilings[k])/sum(t**j/factorial(j) for j in range(71))
assert upper < F('0.00232349')
print('disordered upper',float(upper), 'clean excess lower',float(integ-err-upper))
