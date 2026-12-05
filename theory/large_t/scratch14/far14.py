"""Finite-time escape by optimizing the distance of the two observed columns."""
from time import monotonic
from mpmath import iv

start=monotonic()
iv.dps=40
I=iv.mpf
for tt in ['1','2','3','4','4.25','4.44','5','6','7','8','9','16','32']:
    z=I(tt)
    for ww in ['2.309','4','6','8','10']:
        w=I(ww)
        def bracket(d):
            x=(w*z)**2/(d+2)
            v=2*z/(d+3)
            straight=1-x
            if v<1:
                straight=max(straight,iv.exp(-x)-x*((1-v)**(-3)-1))
            return straight-(iv.exp(z*z/(d+1))-1)
        lo,hi=10,11
        while not bracket(hi)>0:
            hi*=2
        while hi-lo>1:
            mid=(lo+hi)//2
            if bracket(mid)>0: hi=mid
            else: lo=mid
        candidates=[]
        for d in range(hi,hi+13):
            b=bracket(d)
            assert b>0
            loglower=(iv.log(2)+2*(d*iv.log(z)-iv.loggamma(I(d+1))+iv.log(b)))/iv.log(10)
            candidates.append((int((-loglower).b)+1,d))
        power,d=min(candidates)
        print(tt,ww,'lower power10',power,'column',d)
print('seconds',round(monotonic()-start,3))
