"""Independent short walks, scalar constants, and continuous-cell audit."""
from pathlib import Path
from collections import Counter
import csv,itertools,math
from fractions import Fraction as Q
D=Path(__file__).parent
primes=(0,2,3,5,7,11,13,17,19)
test=Counter()
for n in range(8):
    for seq in itertools.product(((1,0),(-1,0),(0,1),(0,-1)),repeat=n):
        visits=Counter({(0,0):1}); x=y=0
        for dx,dy in seq:
            x+=dx; y+=dy; visits[x,y]+=1
        a,b=sorted([abs(x),abs(y)],reverse=True)
        test[n,a,b,math.prod(primes[m] for m in visits.values())]+=1
arch={}
for line in (D/'counts.txt').read_text().splitlines():
    n,a,b,c,count=map(int,line.split())
    if n<=7:arch[n,a,b,c]=count
assert arch==test
print("exact walk counts through degree seven:",sum(test.values()))
w=Q(2309,1000); b=w/24; gamma=w*b/3; eta=gamma-4*b*b
partial=lambda x,n:sum(x**j/math.factorial(j) for j in range(n+1))
assert partial(Q(7,10),4)>2
x=b*b/18+(8*b*b+gamma)*Q(7,10)
Cupper=(1+x+x*x/(2*(1-x/3)))*(1+3*gamma/partial(Q(3,2),8))
assert Cupper<Q(117,100)
print('eta exact',eta,'C upper at 1e-6',math.ceil(Cupper*10**6))
with (D/'beam_cells.csv').open() as f:
    cells=list(csv.DictReader(f))
assert len(cells)==224
prefix=0; worst=0
for row in cells:
    a,b0=(Q(row[k]) for k in ('left_z','right_z'))
    l,r,u,v=(int(row[k]) for k in ('left_L','right_L','left_U','right_U'))
    assert b0-a==Q(1,64) and max(u-l,v-r)==int(row['width_ceiling'])
    if max(u-l,v-r)>10**6:break
    assert a==Q(prefix,64)
    prefix+=1;worst=max(worst,u-l,v-r)
print('beam horizon',Q(prefix,64),'max width in 1e-8 units',worst)
if prefix<len(cells):print('next cell',cells[prefix])
low=[r for r in cells if max(int(r['left_U']),int(r['right_U']))<10**6]
assert low and all(Q(i['right_z'])==Q(j['left_z']) for i,j in zip(low,low[1:]))
print('strict sub-one-percent interval',low[0]['left_z'],low[-1]['right_z'])

with (D/'curve.csv').open() as f: rows=list(csv.DictReader(f))
for zz in [Q(1,2),Q(1),Q(3,2),Q(2),Q(5,2),Q(3),Q(prefix,64),Q(7,2)]:
    row=next(row for row in rows if Q(row['z'])==zz)
    print('table',zz,*[row[k] for k in ['sup_abs_L','sup_abs_U','origin_L','origin_U']])
with (D/'grid.csv').open() as f:
    for row in csv.DictReader(f):
        if row['z'] in ['1','2','5/2'] and row['k1_in_pi_over_8']=='4' and row['k2_in_pi_over_8']=='0':
            print('grid',row['z'],row['Re_center'],row['Im_center'],row['disk_radius'])
