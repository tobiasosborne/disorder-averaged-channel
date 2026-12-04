"""Direct horizontal crossings at finite time, all vertical lattice motion retained."""
from mpmath import iv
from math import factorial
iv.dps=35;I=iv.mpf;d=11
for sig,zt in [('21','.16'),('12','.28'),('6','.54'),('4','.80'),('2.309','1.30')]:
 z=I(zt);sig=I(sig);B=2-iv.exp(z*z/(d+1))-(sig*z)**2/(d+2);assert B>0
 prob=2*(B*z**d/factorial(d))**2;lower=prob/(I(441)**(I(1)/3)+1)**3;print('sigma',sig,'Jt',zt,'finite-time escape >=',prob,'plateau >=',lower)
