"""Refute a shell-only continuation from the original Gaussian prefix, in exact arithmetic."""
from curve import *
from math import factorial
x=list(map(Q,['.15','.11','.060','.025','.007','0','0','0','0','0']))
for j,v in enumerate(x,2):
    if v:
        assert lo[j]>v and any(e*e<=w[j]*(lo[j]-v)**2 for _,w,e in end)
m=sum(v*v for v in x)
# Clipped square-coordinate current <= 42 times active mass, relaxed to 44.
assert all(2*Q(15,8)*slope>=44*m for slope,_ in lines)
r=Q(33,8);z=x.copy();tot=x.copy()
for i in range(1,63):
    z=[r/i*((z[j-1] if j else 0)-(z[j+1] if j+1<len(z) else 0)) for j in range(len(x))]
    tot=[a+b for a,b in zip(tot,z)]
rem=(2*r)**63/factorial(63) # unit-norm real skew generator Taylor remainder
prob=(tot[-1]-rem)**2
assert tot[-1]>rem and prob>=Q('.012700835')
print('active mass',m,'slope bound',44*m,'coordinate tail floor',prob.numerator*10**9//prob.denominator,'units 1e-9')
# Concentrate a second comparison in the first eight shells. The moving moment
# has a quadratic increment bound, including at a restart after a reversal.
amp=list(map(Q,['.10','.25','.20','.111','.063','.026','.007','.001','0','0','0','0']))
for j,v in enumerate(amp):
    if v:assert lo[j]>v and any(e*e<=w[j]*(lo[j]-v)**2 for _,w,e in end)
m=sum(v*v for v in amp);M=sum(j*j*v*v for j,v in enumerate(amp))
amin=min(a for a,_ in lines)
assert 4*m<=amin and 16*m*M<=(2*Q(15,8)*amin)**2
for r in [Q(33,8),Q(29,8)]:
    z=amp.copy();tot=amp.copy()
    for i in range(1,63):
        z=[r/i*((z[j-1] if j else 0)-(z[j+1] if j+1<len(z) else 0)) for j in range(len(amp))]
        tot=[a+b for a,b in zip(tot,z)]
    rem=(2*r)**63/factorial(63)
    assert tot[-1]>rem
    print('run time',r,'one-coordinate probability lower in 1e-9',((tot[-1]-rem)**2*10**9).__floor__())
