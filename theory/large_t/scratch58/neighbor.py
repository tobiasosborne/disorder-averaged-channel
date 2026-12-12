# exploratory design. Determine plausible universal tail envelope for simple-pole tilts
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import differential_evolution
X,W=roots_legendre(64)
X=(X+1)/2; W=W/2
def wt(l,h,a,b):
  if h<=l:return 0
  l,r=np.cbrt(l-a),np.cbrt(h-a)
  y=(l+(r-l)*X)**3+a
  return ((np.abs(y-b)**(2/3)*np.exp(-y*y/2))@W)*(r-l)
def mass(z,t):
 a,b=z
 return 1- wt(-t,t,a,b)/wt(-11,11,a,b)
for t in np.arange(1,4.01,.25):
 m=differential_evolution(lambda z:-mass(z,t),[(0,8),(-4,4)],tol=1e-8,seed=30)
 print(t,-m.fun,m.x)
