from mpmath import iv
iv.dps=35;I=iv.mpf;rho=1/iv.sqrt(2*iv.pi);s=I(6)/7;c=2**(-s/2)*iv.gamma((1-s)/2)/iv.sqrt(iv.pi)
for sig in ('21','12','11.85'):
 h=1/I(sig);r=I('11.85')*h;a=c*h**s*(1-(1-I('.5464'))*r**(2-2*s));A=c*h**s/a;q=I('2.693851')*a;S=4*3**51/(1-q)
 if sig=='21':q=3*a;S=I(4)/(3*(1-q)) # length bound 4*3^(n-1), including n=0
 t=-iv.ln(q);Ch=rho*(3+2*h/iv.sqrt(iv.exp(1)));u=4*rho*A*S*(4*h+1)+4
 W=4+2*(4*h+2)*Ch*h**(s/2)*S*iv.sqrt(2*A*c)*(2+iv.sqrt(32/t));C=W+8*h*iv.sqrt(u)+rho*441**(I(3)/4)*(23+16/t)**2
 B=100*C;T=4*B*(1+iv.ln(4*B))**2;print(sig,'dimensionless T sufficient for .01',T)
 eps=I('.01');D0=1+W+8*h*iv.sqrt(u);F=iv.sqrt(2*rho*441**(I(3)/4)/eps);C=F*(23+8/t*iv.ln(2*D0/eps));D=8*F/t;K=max(I(2),C+2*D);y=max(I(1),2*(C+2*D*iv.ln(2*K)));print(sig,'log-prefactor T',y*y)
