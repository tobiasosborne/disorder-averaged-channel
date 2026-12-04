"""Pointwise rigorous sampling interval from the 128 full-volume draws already used by MLMC."""
from endpoint import *
from certificates import grid
from flint import arb,ctx,fmpq
import csv
ctx.prec=2048
def exact(x):
    return arb(fmpq(*float(x).as_integer_ratio()))
def uniform_bias(W):
    a=4+W/2;t=64;c=coeff((t,),a)[0];K=len(c)-1
    z=arb(int(a*t)); coefficient_error=arb(0);l1=arb(0)
    for k,y in enumerate(c):
        true=z.bessel_j(k)*(1 if k==0 else 2)*(-1)**(k//2)
        coefficient_error+=abs(true-exact(y))
        l1+=abs(exact(y))
    mu=arb('0.4')
    tail=2*(z*mu.sinh()-(K+1)*mu).exp()/(1-(-mu).exp())
    # Choose the best rigorously evaluated contour.
    for j in range(1,81):
        mu=arb(j)/80
        tail=min(tail,2*(z*mu.sinh()-(K+1)*mu).exp()/(1-(-mu).exp()))
    u=arb(2)**-53
    eps_vec=arb('1e-13')*(K+1)*(K+2)/2
    assert eps_vec<1 and K<2000
    amp=coefficient_error+tail+eps_vec*l1+4*(K+1)*u*l1
    assert amp<arb('.001'), (K,amp,coefficient_error,tail)
    # 441 squares/sums, and grid-to-continuum Duhamel coupling.
    eps=3*amp+arb('1e-11')+4*t*W*u
    return eps,K,coefficient_error,tail
def direct(W):
    L=86;data=[]
    for batch in range(8):
        rng=np.random.default_rng([729843,W,2,batch,1])
        for i in range(16):
            v=anderson.sample_potential((2*L+1,)*2,W,rng,'uniform')
            data.append(evolve(v,[64.],4+W/2)[0])
    return np.array(data)
def main():
    with open('data/conf.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['W','R','lo','hi','mean','N','numeric','volume','coef','tail','K','wall'])
        for W in [4,8,16]:
            start=time.monotonic();eps,K,coef,tail=uniform_bias(W);x=direct(W)
            for i,r in enumerate([0,3,10]):
                xv=list(map(exact,x[:,i]));n=len(xv);mean=sum(xv)/n
                var=sum((v-mean)**2 for v in xv)/(n-1)
                sd=var.sqrt()+2*eps
                # Bonferroni half confidence budget for each of the two inequalities.
                lg=arb(800).log()
                eb=sd*(2*lg/n).sqrt()+7*lg/(3*(n-1))
                hf=(arb(400).log()/(2*n)).sqrt()
                mu=arb('0.7')
                volume=8*64*(128*mu.sinh()-(2*86+1-r)*mu).exp()
                margin=min(eb,hf)+eps+volume
                wr.writerow([W,r,grid(mean-margin,True),grid(mean+margin,False),float(mean),n,float(eps),float(volume),float(coef),float(tail),K,time.monotonic()-start])
if __name__=='__main__':main()
