"""Rigorous two-cost envelopes for the squared sinc; grid cells bound their interiors."""
from fractions import Fraction as Q
from math import ceil
def envelopes():
    out=[];N=4096
    f=[(1-Q(i,6*N)+Q(i*i,120*N*N))**2 for i in range(4*N)]
    for B in (6,7,8,9,10,11,Q(23,2),Q(47,4)):
        inv=min(4*(1-Q(4,B)),*(1/v-4*Q(i+1,N)/B for i,v in enumerate(f)))
        assert 0<inv<=1
        A=Q(ceil(10**8/inv),10**8)
        out.append((A,Q(B)))
    return out
if __name__=='__main__':
    for a,b in envelopes():print(a,b)
