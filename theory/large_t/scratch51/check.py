"""Small exact 2D plaquette algebra and certified fixed-square cut constants."""
from fractions import Fraction as F
import math
import sympy as s
i=s.I
# Plaquette, o/its two neighbours/opposite corner. Reveal through radius 1.
H=s.Matrix([[1,-1,-1],[-1,2,0],[-1,0,-1]])
C=s.Matrix([0,1,1]);z=(1+i)/2;b=s.Rational(1,2); Id=s.eye(3)
G=(H-z*Id).inv()
terminal=1/(3-z)
true=(H-z*Id-C*terminal*C.T).inv()
w=G*C; B=b+s.im((C.T*G*C)[0])
center=G+i*w*w.T/(2*B)
rad=(w*w.conjugate().T)[0,0]/(2*B)
offset=true[0,0]-center[0,0]
assert s.simplify(abs(offset)**2-abs(rad)**2)==0
print("scalar open/centre/radius/loaded",*[s.simplify(x) for x in (G[0,0],center[0,0],rad,true[0,0])])
# Exponential upper bound with a rational Taylor remainder; exp(-x)<=1/lower(x).
def exp_pos(x):
    terms=[F(1)]
    for j in range(1,101): terms.append(terms[-1]*x/j)
    lo=sum(terms)
    assert x<101
    hi=lo+terms[-1]*(x/101)/(1-x/102)
    return lo,hi
def epup(x):
    if x>=0:
        k=max(1,math.ceil(x/10))
        return exp_pos(x/k)[1]**k
    k=max(1,math.ceil(-x/10))
    return 1/exp_pos(-x/k)[0]**k
for rate,L,a in [('1',32,'1.01'),('.3',81,'.715'),('.1',210,'.56'),('.03',646,'.355')]:
    a=F(a); rate=F(rate);T=9/rate
    el,eu=exp_pos(a)
    shlo=(el-1/el)/2
    shhi=(eu-1/eu)/2
    bound=8/shlo*epup(-a*L+2*T*shhi)+epup(-rate*T)
    print("square",float(rate),L,"upper units 1e-9",math.ceil(bound*10**9))
    assert bound<F(1,2000)
# Recompute the positive clock envelope on exactly the four tested rates.
from pathlib import Path
import re
node=(Path(__file__).resolve().parents[3]/'nodes/ft-enclosure.tex').read_text()
table=node.split(r'\begin{tabular}',1)[1].split(r'\end{center}',1)[0]
rows=[(F(1),F('2.28e-15')),(F(2),F('6.92711118e-9')),(F(3),F('.00002956604256144'))]
rows.extend((F(t),F(v)) for t,v in re.findall(r'\$([0-9.]+)\$\s*&\s*\$([0-9.]+)\$',table))
assert len(rows)==17
for rate in map(F,['1','.3','.1','.03']):
    bound=rows[0][1]
    for (t,p),q in zip(rows,[p for t,p in rows[1:]]+[F('.999944565749')]):
        assert q>=p
        bound+=(q-p)/sum((rate*t)**k/math.factorial(k) for k in range(71))
    print("population upper",rate,math.ceil(bound*10**9),"billionths")
