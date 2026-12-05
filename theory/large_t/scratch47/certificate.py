"""Cross-check the orbit recursion then print outward-rounded rational brackets."""
import json
from pathlib import Path
from fractions import Fraction
import sympy as sp
D=Path(__file__).parent
small=list(map(Fraction,json.loads((D/'moments.json').read_text())))
mom=[sp.Integer(1)]
for line in (D/'deep.log').read_text().splitlines():
    k,count,num=map(int,line.split())
    assert k==len(mom)
    m=Fraction(num,1000**(2*k))
    if k<len(small): assert m==small[k]
    mom.append(sp.Rational(m.numerator,m.denominator))
def quad(n,idx,s):
    if not n:return sp.Integer(0)
    b=sp.Matrix(mom[idx:idx+n])
    mat=sp.Matrix(n,n,lambda i,j:s*mom[i+j+idx]+mom[i+j+idx+1])
    assert all(mat[:k,:k].det()>0 for k in range(1,n+1))
    return (b.T*mat.inv()*b)[0]
out=[]
for k in range(1,len(mom)):
    if k%2==1 or k+1==len(mom): 
        row=[k]
        for rate in ('1','.3','.1'):
            s=sp.Rational(rate)**2
            lo=s*quad((k+1)//2,0,s);hi=1-quad(k//2,1,s)
            row.extend([str(lo),str(hi)])
        out.append(row)
        print(k,*[int((sp.ceiling if i%2 else sp.floor)(10**6*sp.Rational(a))) for i,a in enumerate(row[1:])])
(D/'certificate.json').write_text(json.dumps(out,indent=2))
