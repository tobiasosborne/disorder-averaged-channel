"""Small symbolic checks of boundary, interpolation and threshold algebra."""
import sympy as s
a,x,t,c,b=s.symbols('a x t c b', real=True)
D=(a-x)**2+c**2
mod2=((a-x)/D-1/(a-t))**2+(c/D)**2
assert s.factor(mod2-((t-x)**2+c*c)/(D*(a-t)**2))==0
u=s.symbols('u')
p=s.Integer(1)
for _ in range(4): p=s.expand(u*p+(u*u-1)*s.diff(p,u))
assert p==24*u**4-28*u**2+5
assert s.Rational(3,2)+45+6*12==s.Rational(237,2)
h,eta,w,z=s.symbols('h eta w z',positive=True)
den=(h*z)**2+eta**2*(1+w)**2
assert s.cancel(h**2*(h*z)/den/h-z/(z*z+(eta*(1+w)/h)**2))==0
assert s.cancel(h**2*(1+w)/den-(1+w)/(z*z+(eta*(1+w)/h)**2))==0
print("Riccati coordinates, Mobius distance, fourth log-width derivative and exponent verified")
