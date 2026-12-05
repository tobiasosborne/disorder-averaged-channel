"""Rational comparisons for all-time constants."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json
h=Q(1000,2309)
rows=json.loads((Path(__file__).parent.parent/'scratch14/bands14.json').read_text())
assert [122,12,'3.759'] in rows
q=Q('.4942')
assert 4**12*h**11 < (q*Q('3.759'))**12
D=1/((1-q)*sum(comb(2*j,j)**2*(q/4)**(2*j) for j in range(5)))-1
assert D<Q('.846')
r=Q('.88')
beta=(1-r*r)/(1+r*r)
assert Q('6.25')+2*h*r < Q('7.02')
# Exponential upper bound with a geometric tail, and sqrt(2 pi) < 251/100.
s=Q('7.02')**2/2
e_upper=sum(s**j/factorial(j) for j in range(101))+(s**101/factorial(101))/(1-s/102)
assert Q('7.9e-12')*Q('2.51')*e_upper<1
eta=Q('.15')*(1-Q('.846')/r)*Q('7.9e-12')*beta*beta
assert eta>Q('7e-16')
c_floor=Q('.000055434251')**2/441
c_plateau=Q('.000011643517')**2
c_plateau_upper=max(x*x+(1-x)**2/4 for x in [Q('.000011643517'), Q('.43920983')])
assert c_floor>Q('6.968e-12')
assert c_plateau>Q('1.355e-10')
assert c_plateau_upper<Q('.271550')
print('Q < .4942, D_all < .846, rho(7.02) > 7.9e-12')
print('eta, collision floor, collision plateau lower and upper',
      *map(float,[eta,c_floor,c_plateau,c_plateau_upper]))

a,h=Q(1,20),Q(1,1000)
s0=8*a
upper=sum((1+j)**2*s0**j/factorial(j) for j in range(4,21))
upper+=22**2*s0**21/factorial(21)/(1-Q(1,20))
remainder=8*(1+a*a)*h*h+2*Q(22,7)*(h/a)**2*upper
assert remainder<Q('8.36e-5')
print('fixed-time check remainder < 8.36e-5')
assert 1-Q(16)/(36+2*Q('2.309')**2)<Q('.657116')
print('checkerboard atom upper endpoint .657116')
