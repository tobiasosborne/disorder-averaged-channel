"""Finite Schur complement of the tilted Bessel matrix; deterministic tail extrapolation."""
from math import factorial, sqrt
from scipy.special import kv
import numpy as np

def column(h, order, count):
    zeta = h*h
    f = np.empty(count)
    f[0], f[1] = kv(order, zeta), zeta*kv(1+order, zeta)/sqrt(2)
    for k in range(1, count-1):
        a = sqrt((2*k+1)*(2*k+2))
        f[k+1] = (2*(k+order)*f[k]+zeta*zeta*f[k-1]/sqrt(2*k*(2*k-1)))/a
    return f

def pressure(h, tilt, n=8, length=8192):
    k = np.arange(n,length,dtype=float)
    pos, neg = [column(h,u,length) for u in (tilt/2,-tilt/2)]
    a = np.empty((n,n))
    left = np.empty((n,k.size))
    right = np.empty_like(left)
    ratio = np.ones_like(k)
    for i in range(n):
        for j in range(n):
            a[i,j] = h**(2*(i+j))*kv(i-j+tilt/2,h*h)/sqrt(factorial(2*i)*factorial(2*j))
        if i:
            ratio /= np.sqrt((2*k-2*i+2)*(2*k-2*i+1))
        prefactor = h**(4*i)*ratio/sqrt(factorial(2*i))
        right[i] = prefactor*pos[n-i:length-i]
        left[i] = prefactor*neg[n-i:length-i]
    # The discarded block with both indices >=n is factorially small.
    # Extrapolate the missing power tails of each off-block Gram sum.
    ends = [length//4,length//2,length]
    sums = [left[:,:m-n] @ right[:,:m-n].T for m in ends]
    gram = np.empty_like(a)
    for i in range(n):
        for j in range(n):
            power = .5+i+j
            first = (2**power*sums[1][i,j]-sums[0][i,j])/(2**power-1)
            second = (2**power*sums[2][i,j]-sums[1][i,j])/(2**power-1)
            gram[i,j] = (2**(power+1)*second-first)/(2**(power+1)-1)
    mat = np.block([[a,gram],[np.eye(n),np.zeros_like(a)]])
    return max(np.linalg.eigvals(mat).real)

if __name__=='__main__':
    for w in (2.309,6.,12.):
        for n,length,dt in [(6,2048,.005),(9,16384,.0025)]:
            p0,p1,p2 = [pressure(1/w,j*dt,n,length) for j in range(3)]
            diff = (32*np.log(p1/p0)-2*np.log(p2/p0))/(12*dt*dt)
            print(w,n,length,2*p0/(w*np.sqrt(2*np.pi)),diff,2*np.sqrt(diff))
