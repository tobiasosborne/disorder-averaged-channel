from time import monotonic
from mpmath import iv
iv.dps=35;I=iv.mpf;start=monotonic()
for w in ('2.309','4','6','8','10','10.25','10.26','10.27'):
 h=1/I(w);dx=I(1)/2000;lower=I(0)
 for j in range(1,18001):
  x=dx*j;lower+=iv.exp(-h*h*(iv.exp(x)+iv.exp(-x))/2)*dx
 lower*=h*iv.sqrt(2/iv.pi)
 print(w,'q_lower units .000001',*[int((lower*I(mu)*10**6).a)-1 for mu in ('2.693851','2.683147')],flush=True)
print('seconds',round(monotonic()-start,2))
