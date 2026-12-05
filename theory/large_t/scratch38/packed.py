"""Pack the same endpoint-pruned Hermite graph into integers for higher degrees."""
from math import comb,factorial
from fractions import Fraction as Q
from pathlib import Path
import sys
rad=8192;mask=rad-1
origin=32*64+32+1
def ladder(m,p):
    shift=0;t=m
    while t and (t&mask)<p:
        t>>=13;shift+=13
    low=m&((1<<shift)-1)
    up=(((t<<13)|p)<<shift)|low
    dn=((t>>13)<<shift)|low
    n=0
    while t and (t&mask)==p:
        n+=1;t>>=13
    return up,dn,n
def norm(m):
    n=0;prev=0;v=1
    while m:
        p=m&mask;m>>=13
        n=n+1 if prev==p else 1;v*=n;prev=p
    return v
from functools import lru_cache
@lru_cache(maxsize=None)
def axis(left,right):
    return tuple(2*(max(right,j)-min(left,j))-abs(j) for j in range(-32,32))
@lru_cache(maxsize=120000)
def box(m):
    if not m:return (0,11,0,0)
    a,b,c,d=box(m>>13);p=(m&mask)-1;x=p//64-32;y=p%64-32
    return (min(a,x),max(b,x),min(c,y),max(d,y))
def run(N):
    assert N<=42 and N%2==0
    # Position changes never reach the edge of the signed 6-bit field.
    # A visited coordinate has Manhattan norm <= N-11+1 <=32; the pruner
    # restricts it further before the packed value can be used as a source.
    dist={}
    for x in range(-30,31):
        for y in range(-30,31):
            dist[(x+32)*64+32+y+1]=11+abs(x-11)+abs(y)
    states={origin:1};old={};sums=[0]*(N+1)
    for n in range(N-10):
        ext={k:v for k,v in states.items() if ((k&mask)-1)//64-32>=11}
        for j,vec in [*old.items(),(n,ext)]:
            if (n+j)%2 or n+j>N:continue
            u,v=(vec,ext) if len(vec)<len(ext) else (ext,vec)
            dot=sum(a*v[k]*norm(k>>13) for k,a in u.items() if k in v)
            sums[n+j]+=(1 if j==n else 2)*(-1)**((n-j)//2)*comb(n+j,n)*dot
        if n<=N//2:old[n]=ext
        if n==N-11:break
        row={};get=row.get
        for key,v in states.items():
            p=key&mask;m=key>>13
            remaining=N-n-1-(m.bit_length()+12)//13
            a=-1000*v
            if N>=38:
                l,r,b,t=box(m);xx=axis(l,r);yy=axis(b,t)
                X,Y=divmod(p-1,64);here=xx[X]+yy[Y]
                test=((64,xx[X+1]+yy[Y]),(-64,xx[X-1]+yy[Y]),(1,xx[X]+yy[Y+1]),(-1,xx[X]+yy[Y-1]))
            else:
                here=dist[p];test=((delta,dist[p+delta]) for delta in (64,-64,1,-1))
            for delta,need in test:
                if need<=remaining:
                    k=key+delta;row[k]=get(k,0)+a
            up,dn,k=ladder(m,p)
            b=2309*v
            if here+1<=remaining:
                vkey=(up<<13)|p;row[vkey]=get(vkey,0)+b
            if k and here-1<=remaining:
                vkey=(dn<<13)|p;row[vkey]=get(vkey,0)+k*b
        states=row
        print(n+1,len(row),file=sys.stderr,flush=True)
    return {i:Q(4*sums[i],factorial(i)*1000**i) for i in range(22,N+1,2)}
if __name__=='__main__':
    c=run(int(sys.argv[1]))
    for line in (Path(__file__).parent/'taylor34.out').read_text().splitlines():
        k,v=line.split();assert c[int(k)]==Q(v)
    for k,v in c.items():print(k,v)
