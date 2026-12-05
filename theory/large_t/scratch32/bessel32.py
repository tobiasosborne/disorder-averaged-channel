"""Reproduce the two pressure scales with the archived Bessel Schur complement."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scratch20'))
from bessel import pressure
for h in (1000/2309, 1/16):
    for n,length,dt in ((6,2048,.005),(9,16384,.0025)):
        p0,p1,p2=(pressure(h,j*dt,n,length) for j in range(3))
        v=(32*np.log(p1/p0)-2*np.log(p2/p0))/(12*dt*dt)
        print(h,n,length,dt,2*h*p0/np.sqrt(2*np.pi),v,2*np.sqrt(v))
