# Exploratory floating-point optimisation of the cutoff and Gaussian majorant.
import numpy as np
from scipy.special import gamma
from scipy.optimize import minimize_scalar,brentq
D=(3-np.sqrt(3))/2
def K(s,b,frac=.6,D=D):
 g=D-b
 a=np.log1p(frac*g/(1+np.sqrt(3)))
 w=2*s/(2-s)
 return (2*D*.95/((1-frac)*g))**s*(1/np.tanh(.5*a*w))**(2-s)
# B(s,A) few-bound split via scaling to x=A*(v-A), density <= M exp(-A²/2-x). z'=A*(z-A). use (x/(x-z'))^s integral. 
# numerator bound explicit I_s = sup_z int x^s exp(-x)|x-z|^-s dx <= [ (2 (s/e)^s)^s Gamma(1+s)^(1-s) ]/(1-s)
def Bd(s,A):
 u=(2*(s/np.e)**s)**s*gamma(1+s)**(1-s)/(1-s)
 return np.exp(-A**2/2)/(A*np.sqrt(2*np.pi))*(1+u*(A+0.8)**s+gamma(1+s)/A**s)
for s in [.6,.7,.75,.8,.85,.9,.95]:
 def test(b): return -b/brentq(lambda A: K(s,b)*Bd(s,A)-1,.5,20)
 m=minimize_scalar(test,bounds=(.2,D-.0001),method='bounded')
 b=m.x
 print(s,b,-m.fun,b/-m.fun,K(s,b))
