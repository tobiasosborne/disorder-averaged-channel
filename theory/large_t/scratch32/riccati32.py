"""Exact continuum Riccati step with discretized pushforward. All results uncertified."""
import argparse
import ctypes
import functools
from pathlib import Path
import numpy as np
from scipy.special import ndtr, voigt_profile, logsumexp, dawsn
from scipy.linalg import eig, svd
from scipy.sparse import csr_matrix

M = 1/np.sqrt(2*np.pi)
XI = [.4, .8, 1.22348801972478, 1.6, 2.4]
lib = ctypes.CDLL(str(Path(__file__).with_name('remap_fast.so')))
array_i = np.ctypeslib.ndpointer(np.int32, flags='C_CONTIGUOUS')
array_f = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
lib.scatter.argtypes = [ctypes.c_int]*3 + [array_f]*2 + [array_i] + [array_f]*3 + [array_i, array_f, array_f]
lib.scatter.restype = None
lib.add_sparse.argtypes = [ctypes.c_int]*2+[array_f,array_i,array_i,array_f,array_f]
lib.add_sparse.restype = None


def mass(lo, hi):
    return np.where(lo > 0, ndtr(-lo)-ndtr(-hi), ndtr(hi)-ndtr(lo))


def height(log_w):
    return .5*np.logaddexp(0.,log_w)


class Angular:
    def __init__(self, h, dx, radius):
        self.h, self.dx, self.radius = h, dx, round(radius/dx)*dx
        self.r0 = np.arange(-round(radius/dx),round(radius/dx)+1)*dx
        self.r = np.tile(self.r0,2)
        self.nsheet = len(self.r0)
        self.n = len(self.r)
        self.sign = np.repeat([-1.,1.],self.nsheet)
        self.a = h*self.sign*np.exp(self.r)
        self.x = h*self.sign*np.exp(-self.r)
        endpoints = np.array([self.x*np.exp(-dx/2), self.x*np.exp(dx/2)])
        self.xlo, self.xhi = endpoints.min(axis=0), endpoints.max(axis=0)
        self.q = np.exp(-height(2*self.r))
        self.qout = np.exp(self.r)*self.q

    def kernel(self, E):
        a = E+self.a[:,None]
        p = mass(a+self.xlo, a+self.xhi)
        return np.ascontiguousarray(p/self.q[:,None]*self.qout)


class FactoredKernel:
    def __init__(self, ang, E, dense, compress=False):
        # The central Gaussian is a convolution of two variance-1/2
        # Gaussians. Keeping all t weights positive maintains the transfer's sign.
        central_a = np.abs(ang.a) <= 5.
        central_x = np.abs(ang.x) <= 5.
        step = .4
        bound = 12.+abs(E)
        t = np.arange(-np.ceil(bound/step),np.ceil(bound/step)+1)*step
        A = np.exp(-(ang.a[:,None]+E+t[None,:])**2)/(np.sqrt(np.pi)*ang.q[:,None])
        A[~central_a]=0.
        B = mass(np.sqrt(2)*(ang.xlo[None,:]-t[:,None]),
                 np.sqrt(2)*(ang.xhi[None,:]-t[:,None]))*ang.qout*step
        B[:,~central_x]=0.
        # Remove the existing central block before storing the sparse complement.
        tail = dense.copy()
        tail[np.ix_(central_a,central_x)] = 0.
        tail[tail<1e-16]=0.
        self.sparse = csr_matrix(tail.T)
        self.compress = compress
        if compress:
            core = dense[np.ix_(central_a,central_x)]
            U, values, Vh = svd(core,full_matrices=False)
            rank = np.count_nonzero(values > 8e-15)
            first = np.zeros((ang.n,rank))
            second = np.zeros((rank,ang.n))
            first[central_a] = U[:,:rank]*values[:rank]
            second[:,central_x] = Vh[:rank]
            self.A = np.ascontiguousarray(first)
            self.B = np.ascontiguousarray(second)
        else:
            self.A = np.ascontiguousarray(A)
            self.B = np.ascontiguousarray(B)
        self.mid = None

    def multiply(self, a, out):
        if self.mid is None or self.mid.shape[0] != len(a):
            self.mid = np.empty((len(a),self.A.shape[1]))
        np.dot(a,self.A,out=self.mid)
        np.dot(self.mid,self.B,out=out)
        k = self.sparse
        lib.add_sparse(a.shape[0],a.shape[1],a,k.indptr,k.indices,k.data,out)
        if self.compress:
            np.maximum(out,0.,out=out)


class Grid:
    def __init__(self, ang, cutoff, L, bulk_tol=1e-10):
        self.ang = ang
        self.L = L  # eta/h = exp(-L)
        dx, r = ang.dx, ang.r
        self.y = np.arange(int(np.ceil(cutoff/dx))+1)*dx
        self.ny = len(self.y)
        self.s = -np.expm1(-2*self.y)
        self.ones = np.ones_like(self.y)
        self.nbulk = np.searchsorted(self.y, .5*(L-ang.radius+np.log(bulk_tol)/2))
        yy = self.y[:,None]
        yy_bulk = height(2*(yy[:self.nbulk]+r))
        iy = np.floor(yy_bulk/dx+1e-12).astype(np.int32)
        fy = np.maximum(0.,yy_bulk/dx-iy)
        self.lower = np.where(iy < self.ny, iy, -1).astype(np.int32)
        compensation = np.exp(np.minimum(iy*dx-yy[:self.nbulk]-r,25.))
        self.left = np.ascontiguousarray((1-fy)*compensation)
        self.right = np.ascontiguousarray(fy*compensation*np.exp(dx))
        yhi = yy[self.nbulk:]
        lam = np.logaddexp(0.,2*(2*yhi-L+r))
        rp = r-lam
        yp = height(2*(yhi+r)-lam)
        iy = np.floor(yp/dx+1e-12).astype(np.int32)
        fy = np.maximum(0.,yp/dx-iy)
        ar = np.clip((rp+ang.radius)/dx,0.,ang.nsheet-1)
        ir = np.minimum(np.floor(ar+1e-12).astype(np.int32),ang.nsheet-2)
        fr = np.maximum(0.,ar-ir)
        ir[:,ang.nsheet:] += ang.nsheet
        ids, coeff = [], []
        for sy in range(2):
            for sr in range(2):
                valid = (iy+sy < self.ny)&(rp<=ang.radius+1e-12)
                ids.append(np.where(valid,(iy+sy)*ang.n+ir+sr,-1))
                mult = np.exp((iy+sy)*dx-yhi-r)*ang.q[ir+sr]/ang.q
                coeff.append(mult*(fy if sy else 1-fy)*(fr if sr else 1-fr))
        self.ids = np.ascontiguousarray(np.stack(ids,axis=-1),dtype=np.int32)
        self.coeff = np.ascontiguousarray(np.stack(coeff,axis=-1))

    def apply(self, a, kernel, survive):
        if not hasattr(self,'tmp'):
            self.tmp = np.empty_like(a)
            self.buf = np.empty_like(a)
        if isinstance(kernel,FactoredKernel):
            kernel.multiply(a,self.buf)
        else:
            np.dot(a,kernel,out=self.buf)
        lib.scatter(self.ang.n,self.ny,self.nbulk,self.buf,self.s if survive else self.ones,
                    self.lower,self.left,self.right,self.angular_weights,
                    self.ids,self.coeff,self.tmp)
        self.tmp, a = a, self.tmp
        return a

    def density(self, E, ds, lead_steps, tail, fast=False, compress=False, terminal_interp=False):
        ang = self.ang
        physical = ang.kernel(E)
        self.angular_weights = np.ones(ang.n)
        if fast:
            physical = FactoredKernel(ang,E,physical,compress=compress)
        A = np.zeros((self.ny,ang.n))
        A[0] = mass(E+ang.xlo,E+ang.xhi)*ang.q
        # The first update at positive width also follows the same mapping.
        # Apply its quadrature to a dummy row whose kernel is the Dirichlet bin weight.
        Kdir = np.zeros((ang.n,ang.n))
        Kdir[0] = A[0]*np.exp(ang.r)
        A[0]=0.
        A[0,0]=1.
        A=self.apply(A,Kdir,False)
        for _ in range(lead_steps-1):
            A = self.apply(A,physical,False)
        post = self.terminal_grouped(E,A,tail) if terminal_interp else self.terminal(E,A,tail)
        running_log = 0.
        ans = []
        p = 1
        for d in ds:
            for _ in range(p,d):
                A = self.apply(A,physical,True)
                if _%16==0:
                    m = float(A.max())
                    if m <= 0. or not np.isfinite(m):
                        raise ArithmeticError('transfer lost positive scale')
                    A /= m
                    running_log += np.log(m)
            result = np.sum(A[:len(post)]*post)
            ans.append(running_log+np.log(result) if result>0. else -np.inf)
            p = d
        return ans

    def terminal_grouped(self,E,A,tail):
        ang = self.ang
        lead = A*np.exp(-self.y[:,None])/ang.q
        lead[lead <= tail] = 0.
        live = np.any(lead>0.,axis=1)
        lead = lead[live]
        w_lead = np.expm1(2*self.y[live])
        w = np.expm1(2*self.y[:int(25/ang.dx)+1])
        denominator = 1.+w[:,None]+w_lead
        weights = w[:,None]/denominator
        gamma = ang.h*np.exp(-self.L)*denominator
        a = E+ang.a[None,:]+ang.a[:,None]
        gaussian = M*np.exp(-.5*a*a)
        small = gamma <= .02
        initial = np.where(small,weights,0.)
        result = (initial@lead)@gaussian
        if np.max(gamma)>=1e-10:
            log_derivative = 1.-np.sqrt(2)*a*dawsn(a/np.sqrt(2))
            coeffs = (-log_derivative/np.pi,(1.-a*a)*gaussian/2.,
                      ((a*a-3.)*log_derivative+1.)/(6*np.pi),
                      (a**4-6*a*a+3.)*gaussian/24.)
            for coeff in coeffs:
                initial = initial*gamma
                result += (initial@lead)@coeff
        if np.any(~small):
            iy,il=np.where(~small)
            selected=weights[iy,il]
            log_step=.125
            logs=np.log(gamma[iy,il])/log_step
            anchors=np.floor(logs).astype(int)
            low=np.min(anchors)-1
            qcount=np.max(anchors)+3-low
            frac=logs-anchors
            node_ids=[-1,0,1,2]
            rows=[]
            vals=[]
            for j in node_ids:
                lagrange=np.ones_like(frac)
                for k in node_ids:
                    if k!=j:
                        lagrange *= (frac-k)/(j-k)
                rows.append((anchors+j-low)*len(w)+iy)
                vals.append(lagrange*selected)
            agg=csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.tile(il,4))),
                           shape=(qcount*len(w),len(w_lead)))
            mixture=(agg@lead).reshape(qcount,len(w),ang.n)
            for i,mu in enumerate(mixture):
                keep=np.any(mu!=0,axis=1)
                if np.any(keep):
                    vd=voigt_profile(a,1.,np.exp((i+low)*log_step))
                    result[keep] += mu[keep]@vd
        return result*np.exp(-self.y[:len(w),None])/ang.q

    def terminal(self, E, A, tail):
        ang = self.ang
        mu = A*np.exp(-self.y[:,None])/ang.q
        select = mu > tail
        hy, ha = np.where(select)
        b0 = np.expm1(2*self.y[hy])
        a0, p0 = ang.a[ha], mu[hy,ha]
        b = np.expm1(2*self.y[:int(25/ang.dx)+1])
        eta = ang.h*np.exp(-self.L)
        x = E+ang.a[None,:]+a0[:,None]
        gaussian = M*np.exp(-.5*x*x)
        result = np.empty((len(b),ang.n))
        if eta*(1+b[-1]+max(b0))<1e-10:
            rp = b[:,None]/(1+b[:,None]+b0)
            result = (rp*p0)@gaussian
        else:
            I1 = 1.-np.sqrt(2)*x*dawsn(x/np.sqrt(2))
            coeffs = np.stack((gaussian,-I1/np.pi,(1.-x*x)*gaussian/2.,
                               ((x*x-3.)*I1+1.)/(6*np.pi),
                               (x**4-6*x*x+3.)*gaussian/24.))
            den = 1+b[:,None]+b0
            scales = eta*den
            small = scales <= .02
            # The absolute Taylor remainder is at most 8 gamma^5/(120*pi).
            ws = np.where(small,b[:,None]/den*p0,0.)
            for j in range(len(coeffs)):
                term = ws@coeffs[j]
                if j == 0:
                    result[:] = term
                else:
                    result += term
                ws = ws*np.where(small,scales,0.)
            for i,bi in enumerate(b):
                big = ~small[i]
                result[i] += (bi/den[i,big]*p0[big])@voigt_profile(x[big],1.,scales[i,big,None])
        return result*np.exp(-self.y[:len(b),None])/ang.q


def energy_nodes(d, order, xmax, curvature):
    cap = min(xmax/np.sqrt(curvature*(d-1)),7.)
    energies = np.linspace(0.,cap,order+1)
    weights = np.full(order+1, 2*cap/order)
    weights[[0,-1]] /= 2
    return energies, weights


def run(cfg):
    ang=Angular(cfg.h,cfg.step,cfg.radius)
    base_k=ang.kernel(0.)
    vals, left, right=eig(base_k,left=True,right=True)
    i=np.argmax(vals.real)
    beta=vals[i].real
    pi=left[:,i].real*right[:,i].real
    drift=(pi@ang.r)/sum(pi)
    print(f'# beta={beta:.15g} drift={drift:.10g} {cfg}',flush=True)
    for d in cfg.d:
        widths = [(0.,np.inf)] if not cfg.only_width else []
        if not cfg.static:
            widths.extend((xi,np.log(2)+xi*cfg.s*np.sqrt(d)) for xi in cfg.xi)
        energies, ws = energy_nodes(d,cfg.order,cfg.xmax,cfg.kappa)
        for xi,L in widths:
            cutoff = cfg.cut if cfg.cut else min(height(L+ang.radius-np.log(2)), 3.8*cfg.s*np.sqrt(d)/2+ang.radius)
            grid = Grid(ang,cutoff,L,cfg.bulk_tol)
            vals=[]
            for e in energies:
                v, = grid.density(e,[d],cfg.lead,cfg.tail,cfg.fast,cfg.compress,cfg.terminal_interp)
                vals.append(v)
            val=logsumexp(vals,b=ws)
            coarse=logsumexp(vals[::2],b=2*ws[::2])
            norm=val-(d-1)*np.log(beta)+2*np.log(d)
            print(f'{cfg.h:.12g} {cfg.step:g} {cfg.radius:g} {cfg.order} {d} {xi:.14g} {val:.15g} {coarse:.15g} {norm:.12g} {cutoff:.9g}',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--h',type=float,default=1000/2309)
    p.add_argument('--s',type=float,default=1.308637871050)
    p.add_argument('--kappa',type=float,default=.22611)
    p.add_argument('--d',type=int,nargs='+',default=[48])
    p.add_argument('--xi',type=float,nargs='+',default=XI)
    p.add_argument('--step',type=float,default=.25)
    p.add_argument('--radius',type=float,default=9.)
    p.add_argument('--cut',type=float,default=0.)
    p.add_argument('--xmax',type=float,default=7.)
    p.add_argument('--order',type=int,default=8)
    p.add_argument('--lead',type=int,default=96)
    p.add_argument('--tail',type=float,default=1e-12)
    p.add_argument('--bulk-tol',type=float,default=1e-10)
    p.add_argument('--fast',action='store_true')
    p.add_argument('--compress',action='store_true')
    p.add_argument('--terminal-interp',action='store_true')
    p.add_argument('--static',action='store_true')
    p.add_argument('--only-width',action='store_true')
    run(p.parse_args())
