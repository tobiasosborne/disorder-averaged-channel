"""Uncertified ancillary lead, coordinate cut, and energy end-of-range checks."""
import math
from riccati32 import Angular, Grid, height

h=1000/2309
s=1.308637871050
d=1000
L=math.log(2)+.8*s*math.sqrt(d)
kappa=.22611
for R,lead,depth,tail,E in ((10,64,3.8,1e-10,0.),(12,128,4.4,1e-12,0.),
                            (10,64,3.8,1e-10,7/math.sqrt(kappa*(d-1))),
                            (10,64,3.8,1e-10,8/math.sqrt(kappa*(d-1)))):
    ang=Angular(h,.25,R)
    logs=[]
    for widthlog in (math.inf,L):
        ycap=min(height(widthlog+R-math.log(2)),depth*s*math.sqrt(d)/2+R)
        value,=Grid(ang,ycap,widthlog).density(E,[d],lead,tail,True,True,True)
        logs.append(value)
    print(f'E={E:.9g} R={R} lead={lead} depth_sigma={depth:g} log_density={logs} fraction={math.exp(logs[1]-logs[0]):.9g}',flush=True)
