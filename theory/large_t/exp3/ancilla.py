"""One-field reduced states for the whole particle, with the other fields sampled."""
import argparse
from time import perf_counter

import numpy as np
from scipy import fft, linalg, special
from core import ETA, RAW, SIGMA, Patch, fields, normalized_eigen, sparse_solve
from time_measure import TIMES, time_amplitudes

SEED = 440913
BOX = 8.
ERROR = 1e-3
POINTS = [(0,0),(1,0),(3,0),(6,0),(8,0)]
PATCH = Patch(8,8,8)


def eigen_state(matrix, cutoff=1e-12):
    """Keep empirical eigenmodes sufficient to evaluate marginal basis tails."""
    if matrix.shape[1] > len(matrix):
        covariance = matrix@matrix.conj().T
        p,u = linalg.eigh(covariance,check_finite=False,driver="evd")
        p,u = p[::-1],u[:,::-1]
    else:
        gram = matrix.conj().T@matrix
        p,v = linalg.eigh(gram,check_finite=False,driver="evd")
        p = p[::-1]
        use = p > cutoff*p.sum()/len(p)
        u = (matrix@v[:,::-1][:,use])/np.sqrt(p[use])
    p = np.maximum(0.,p)
    q = p[:u.shape[1]]
    keep = np.searchsorted(np.cumsum(q), max(0., q.sum()*(1-cutoff)))+1
    return p,np.ascontiguousarray(u[:,:keep]*np.sqrt(q[:keep]))


def independent_eigen(matrix):
    if matrix.shape[1]>len(matrix):
        g = matrix@matrix.conj().T
    else:
        g = matrix.conj().T@matrix
    return normalized_eigen(g)*2


def fourier_tests(matrix, v, group_size):
    """Periodic cardinal interpolation of sqrt(Gaussian density) times amplitude."""
    n = len(v)
    dv = v[1]-v[0]
    spec = fft.fft(matrix,axis=0,norm="ortho")
    counts = 2**np.arange(0,int(np.log2(n))+1)
    power = np.abs(spec)**2
    mode_weight = power.sum(axis=1)
    freq = 2*np.pi*fft.fftfreq(n,dv)
    mu = np.dot(freq,mode_weight)/mode_weight.sum()
    variance = np.dot((freq-mu)**2,mode_weight)/mode_weight.sum()
    residual = np.empty((len(counts),matrix.shape[1]//group_size))
    for row,k in enumerate(counts):
        selected = np.r_[np.arange((k+1)//2),np.arange(n-k//2,n)]
        alias = spec.reshape(n//k,k,-1).sum(axis=0) - spec[selected]
        omitted = (power.sum(axis=0)-power[selected].sum(axis=0))
        site_error = np.maximum(0.,omitted)+np.sum(np.abs(alias)**2,axis=0)
        residual[row] = site_error.reshape(-1,group_size).sum(axis=1)
    return counts,residual,freq,mode_weight,mu,variance


def hermite_trace(root, v, center, width, max_order, total):
    """Project the empirical density onto a displaced, optionally squeezed basis."""
    spacing = v[1]-v[0]
    band_cap = int((.89*np.pi*width/spacing)**2)
    max_order = min(max_order,band_cap)
    if max_order < 1:
        return np.zeros(0)
    if abs(center) > .84*np.pi/spacing:
        raise ArithmeticError("carrier exceeds reference grid")
    rotated = np.ascontiguousarray(root*np.exp(-1j*center*v[:,None]))
    q = v/width
    older = np.zeros_like(v)
    current = np.sqrt(spacing)/(2*np.pi*width**2)**.25*np.exp(-q*q/4)
    retained = []
    subtotal = 0.
    for start in range(0,max_order,128):
        stop = min(start+128,max_order)
        panel = np.empty((stop-start,len(v)),complex)
        for k in range(start,stop):
            panel[k-start] = current
            older,current = current,(q*current-np.sqrt(k)*older)/np.sqrt(k+1)
        weight = np.sum(np.abs(panel@rotated)**2,axis=1)
        retained.extend(weight)
        subtotal += weight.sum()
        if total-subtotal < (ERROR**2/16)*total:
            break
    return np.asarray(retained)


def capture(matrix, v, mass, group_size, is_time):
    n = len(v)
    half = matrix.shape[1]//2
    p,root = eigen_state(matrix)
    p1,p2 = [independent_eigen(x) for x in [matrix[:,:half],matrix[:,half:]]]
    total = mass.sum()
    nodes,err,freq,freq_weight,mu,var = fourier_tests(matrix,v,group_size)
    # A directly measured second spatial moment, including for non-unitary slices.
    second_v = np.dot(v*v,np.sum(np.abs(matrix)**2,axis=1))/p.sum()
    width = np.clip((second_v/(4*var))**.25,.04,2.)
    fixed_cap = 32000 if is_time else 4096
    frame = {"fixed":(0.,1.,fixed_cap),"displaced":(mu,1.,fixed_cap),
             "squeezed":(mu,width,4608),"squeezed_narrow":(mu,width*.7,4608),
             "squeezed_wide":(mu,width*1.4,4608)}
    saved = dict(v=v,mass=mass,eigen=p,eigen_first=p1,eigen_second=p2,
                 ngrid=nodes,grid_error=err,frequency=freq,frequency_weight=freq_weight,
                 mu=mu,variance=var)
    for name,(center,scale,cap) in frame.items():
        saved["width_"+name] = scale
        saved["number_"+name] = hermite_trace(root,v,center,scale,cap,total)
    return saved


def axis(n):
    v = np.linspace(-BOX,BOX,n,endpoint=False)
    return v, np.sqrt(np.exp(-v*v/2)/np.sqrt(2*np.pi)*(v[1]-v[0]))


def time_run(point,n_bg,n_grid):
    path = RAW/f"ancilla_time_{point[0]}_{n_bg}_{n_grid}.npz"
    if path.exists():
        return
    clock = perf_counter()
    # Putting the distinguished site into the right input varies only its value.
    site = PATCH.lookup[point]
    potentials = fields(PATCH,n_bg,SEED)
    patch = PATCH
    class Registers:
        pass
    registers = Registers()
    for attr in ("west","east","height","origin"):
        setattr(registers,attr,getattr(patch,attr))
    keep = np.arange(len(patch.xy))!=site
    registers.lmap = np.full(len(keep),-1,dtype=np.int32)
    registers.lmap[keep] = np.arange(keep.sum())
    registers.rmap = np.full(len(keep),-1,dtype=np.int32)
    registers.rmap[site] = 0
    v,weights = axis(n_grid)
    left,right = potentials[:,keep].copy(),(SIGMA*v[:,None]).copy()
    pairs = np.ascontiguousarray(np.indices((n_bg,n_grid)).reshape(2,-1).T,dtype=np.int32)
    landings = np.arange(len(keep),dtype=np.int32)
    # Block the full-particle propagation to keep the largest job below 8 GB.
    matrix = np.empty((len(TIMES),n_grid,n_bg*len(keep)),complex)
    group = len(keep)
    for i in range(0,n_bg,2):
        chunk = pairs[i*n_grid:min(i+2,n_bg)*n_grid]
        values,_ = time_amplitudes(registers,left,right,chunk,landings)
        ordered = values.reshape(len(TIMES),-1,n_grid,group).transpose(0,2,1,3)
        matrix[:,:,i*group:min(i+2,n_bg)*group] = (
            ordered.reshape(len(TIMES),n_grid,-1)*weights[None,:,None]/np.sqrt(n_bg))
    saved = {}
    for t, f in zip(TIMES,matrix):
        for key,value in capture(f,v,np.full(n_bg,1/n_bg),group,True).items():
            saved[f"t{t:g}_{key}"] = value
    np.savez_compressed(path,point=point,seed=SEED,times=TIMES,**saved)
    print(path.name,f"{perf_counter()-clock:.1f} s",flush=True)


def energy_run(point,n_bg):
    potentials = fields(PATCH,n_bg,SEED)
    site = PATCH.lookup[point]
    rhs = np.zeros((len(PATCH.xy),2),complex,order="F")
    rhs[:,0] = PATCH.source
    rhs[site,1] = 1
    for eta in ETA:
        path = RAW/f"ancilla_energy_{point[0]}_{eta:g}_{n_bg}.npz"
        if path.exists():
            continue
        clock = perf_counter()
        grid = {1.:1024,.3:1024,.1:2048,.03:8192,.01:16384}[eta]
        v,weights = axis(grid)
        snapshots = np.empty((grid,2*n_bg),complex)
        masses = np.empty(n_bg)
        poles = np.empty(n_bg,complex)
        for i,potential in enumerate(potentials):
            resolvent = sparse_solve(PATCH.hopping,potential,1j*eta,rhs)
            diagonal = resolvent[site,1]
            product = resolvent[:,1]*(resolvent[site,0]/diagonal)
            poles[i] = (potential[site]-1/diagonal)/SIGMA
            a = resolvent[:,0]-product
            b = product/(SIGMA*diagonal)
            triangular = linalg.qr(np.column_stack((a,b)),mode="r")[0][:2]
            c0 = 1j*np.sqrt(np.pi/2)*special.wofz(poles[i]/np.sqrt(2))
            centered = c0.imag/poles[i].imag-abs(c0)**2
            masses[i] = (linalg.norm(a+b*c0)**2+linalg.norm(b)**2*centered)/n_bg
            snapshots[:,2*i:2*i+2] = (
                np.column_stack((np.ones(grid),1/(v-poles[i])))@triangular.T
                *weights[:,None]/np.sqrt(n_bg))
        saved = capture(snapshots,v,masses,2,False)
        np.savez_compressed(path,point=point,seed=SEED,eta=eta,poles=poles,**saved)
        print(path.name,f"{perf_counter()-clock:.1f} s",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part",choices=["energy","time"])
    parser.add_argument("--points",type=int,nargs="+",default=[0,1,3,6,8])
    parser.add_argument("--backgrounds",type=int)
    parser.add_argument("--grid",type=int,default=1024)
    args = parser.parse_args()
    for r in args.points:
        point = (r,0)
        if args.part == "time":
            time_run(point,args.backgrounds or 16,args.grid)
        else:
            energy_run(point,args.backgrounds or 128)
