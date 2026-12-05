"""Integer rectangle certificate, parameterized version of the audited REPORT4 code.
Arguments m, 1000*sigma/J, 10000*Lambda, quadrature order, 100*U.
"""
from pathlib import Path
import sys
import builtins
sys.dont_write_bytecode = True
parent = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(parent/"review4_scratch"))
from certificate_audit import gamma_inverse_integer, interval_extreme
m,sig,li,N,u_num = map(int,sys.argv[1:])
src=(parent/"scratch4/pivot.py").read_text()
def replace(a,b):
    global src
    assert src.count(a)==1, a
    src=src.replace(a,b)
replace("S=I(6)/7","S=1-I(1)/m")
replace("D=U/8","D=U/(m+1)")
replace("iv.gamma((1-S)/2)","gamma_inverse_integer(2*m)")
replace("mu=I(2693851)/1000000","mu=I(47114)/10000")
replace("scale=7*","scale=m*")
replace("(I(i)/N)**7","(I(i)/N)**m")
replace("100*N**7","100*N**m")
replace("u_num*i**7","u_num*i**m")
replace("accepted=[]","accepted=[]\nleaves=[]")
replace("accepted.append(val);return","accepted.append(val);leaves.append((k,K,a,A));return")
if N >= 6144:
    replace("12*zunit+1,400","12*zunit+1,100")
    replace("range(0,4*zunit,100)", "range(0,4*zunit,50)")
    replace("I(j+100)/zunit", "I(j+50)/zunit")
sys.argv=["pivot.py",str(sig),str(li),str(N),str(u_num)]
ctx=dict(m=m,gamma_inverse_integer=gamma_inverse_integer,max=interval_extreme(builtins.max),min=interval_extreme(builtins.min))
exec(compile(src,"pivot_parameterized","exec"),ctx)
leaves=ctx["leaves"]
edges=sorted({x for leaf in leaves for x in leaf[:2]})
assert edges[0]==0 and edges[-1]==ctx["param"]
for left,right in zip(edges,edges[1:]):
    ranges=sorted((a,A) for k,K,a,A in leaves if k<=left<right<=K)
    assert ranges[0][0]==0 and ranges[-1][1] is None
    assert all(A==b for (_,A),(b,_) in zip(ranges,ranges[1:]))
print("Rectangle cover verified; m =",m)
