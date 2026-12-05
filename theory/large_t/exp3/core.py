"""Open patches, half resolvents, product-grid spectrum, and spectrum summaries."""
from dataclasses import dataclass
from pathlib import Path
import ctypes
import os

import numpy as np
from scipy import linalg, sparse
from scipy.sparse.linalg import splu

RAW = Path(__file__).parent / "raw"
LIB = None
ETA = [1., .3, .1, .03, .01]
SIGMA = 2.309
NATIVE_SEEDS = (440241, 440251)
GRID_Y = 41
GRID_X = 81
SOURCE = (0, 0)
TARGETS = [(1, 0), (1, 4), (4, 0), (8, 0), (11, 0), (11, 5), (11, 10)]


def native():
    global LIB
    if LIB is None:
        LIB = ctypes.CDLL(str(RAW / "kernels.so"), mode=os.RTLD_LOCAL)
    return LIB


def ptr(array):
    return ctypes.c_void_p(0 if array is None else array.ctypes.data)


@dataclass
class Patch:
    height: int
    west: int
    east: int
    cut: int = 0
    corner: int | None = None
    south: int | None = None

    def __post_init__(self):
        south = self.height if self.south is None else self.south
        self.xy = np.array([(x, y) for x in range(-self.west, self.east+1)
                            for y in range(-south, self.height+1)], dtype=int)
        self.lookup = {tuple(xy): k for k, xy in enumerate(self.xy)}
        self.origin = self.lookup[SOURCE]
        x, y = self.xy.T
        on_right = x > self.cut
        if self.corner is not None:
            on_right &= y >= self.corner
        self.left = np.flatnonzero(~on_right)
        self.right = np.flatnonzero(on_right)
        self.lmap = np.full(len(x), -1, dtype=np.int32)
        self.rmap = self.lmap.copy()
        self.lmap[self.left] = np.arange(len(self.left))
        self.rmap[self.right] = np.arange(len(self.right))
        edges = [(i, self.lookup[z]) for i, (x, y) in enumerate(self.xy)
                 for z in [(x+1, y), (x, y+1)] if z in self.lookup]
        u, v = np.array(edges).T
        a, b = np.r_[u, v], np.r_[v, u]
        self.hopping = sparse.csc_matrix((-np.ones(len(a)), (a, b)), shape=(len(x), len(x)))
        links = (self.lmap[a] >= 0) & (self.rmap[b] >= 0)
        self.lb, self.rb = self.lmap[a[links]], self.rmap[b[links]]
        w = len(self.lb)
        self.bl = np.zeros((len(self.left), w), order="F", dtype=complex)
        self.br = np.zeros((len(self.right), w), order="F", dtype=complex)
        self.bl[self.lb, np.arange(w)] = 1
        self.br[self.rb, np.arange(w)] = 1
        self.source = np.zeros(len(x), dtype=complex)
        self.source[self.origin] = 1
        exterior = np.max(np.abs(self.xy), axis=1) > 10
        self.ext_l = np.flatnonzero(exterior[self.left])
        self.ext_r = np.flatnonzero(exterior[self.right])

    def sides(self, potential_left, potential_right):
        return potential_left[:, self.left].copy(), potential_right[:, self.right].copy()

    def targets(self, wants):
        return [s for s in wants if s in self.lookup and self.rmap[self.lookup[s]] >= 0]


def fields(patch, n, seed, sigma=SIGMA):
    """Fixed coordinate origins across geometry. Independent NumPy PCG64 streams."""
    rng = np.random.default_rng(seed)
    x, y = patch.xy.T
    idx = (x+GRID_X//2)*GRID_Y+y+GRID_Y//2
    field = np.empty((n, len(x)))
    for i in range(0, n, 128):
        m = min(128, n-i)
        field[i:i+m] = sigma*rng.standard_normal((m, GRID_X*GRID_Y))[:, idx]
    return field


def sparse_solve(hopping, potentials, z, rhs):
    return splu(hopping + sparse.diags(potentials-z, format="csc")).solve(rhs)


def half_data(patch, left, right, energy, eta, wants, exterior=False):
    n = len(left)
    w = len(patch.lb)
    linv = np.empty((n,w,w), complex)
    gr = np.empty_like(linv)
    source = np.empty((n,w), complex)
    marks = np.empty((n,len(wants),w), complex)
    identify = np.eye(w, dtype=complex)
    hl = patch.hopping[patch.left, :][:, patch.left]
    hr = patch.hopping[patch.right, :][:, patch.right]
    origin = np.asfortranarray(np.column_stack((patch.bl, patch.source[patch.left])))
    target_sites = patch.rmap[[patch.lookup[s] for s in wants]] if wants else []
    right_ext = left_ext = left_direct = None
    if exterior:
        left_direct = np.empty((n,len(patch.ext_l)), complex)
        left_ext = np.empty((n,len(patch.ext_l),w), complex)
        right_ext = np.empty((n,len(patch.ext_r),w), complex)
    z = complex(energy, eta)
    for i in range(n):
        el = sparse_solve(hl, left[i], z, origin)
        er = sparse_solve(hr, right[i], z, patch.br)
        linv[i] = linalg.solve(el[patch.lb,:w], identify)
        linv[i] = (linv[i]+linv[i].T)/2
        gr[i] = (er[patch.rb]+er[patch.rb].T)/2
        source[i] = linv[i] @ el[patch.lb,w]
        marks[i] = er[target_sites]
        if exterior:
            left_direct[i] = el[patch.ext_l,w]
            left_ext[i] = el[patch.ext_l,:w]
            right_ext[i] = er[patch.ext_r]
    return linv, source, gr, marks, left_direct, left_ext, right_ext


def join(data, contact=False):
    linv, source, gr, marks, *_ = data
    n, w, targets = len(linv), linv.shape[1], marks.shape[1]
    result = np.empty((targets,n,n), complex)
    boundary = np.empty((n,n,w), complex) if contact else None
    status = native().join_pairs(n,w,targets,ptr(linv),ptr(source),ptr(gr),
                                 ptr(marks),ptr(result),ptr(boundary))
    if status:
        raise ArithmeticError(f"{status} contact solves failed")
    return result, boundary


def normalized_eigen(gram):
    eigen = linalg.eigvalsh(gram, check_finite=False)[::-1]
    if eigen[-1] < -1e-10*eigen[0]:
        raise ArithmeticError("Gram matrix has material negative eigenvalue")
    return np.maximum(eigen, 0.)


def scalar_spectra(matrix, largest_only=False):
    n = len(matrix)
    m = n//2
    blocks = {"full": matrix}
    if not largest_only:
        blocks |= {"first": matrix[:m,:m], "second": matrix[m:,m:]}
    return {key: normalized_eigen(a @ a.conj().T) / a.size
            for key, a in blocks.items()}


def exterior_spectra(data, boundary, split, keep_grams=False):
    """The particle register goes on its spatial side of the cut."""
    _, _, gr, _, direct, left_ext, right_ext = data
    n = len(boundary)
    out = {}
    blocks = {"full": np.arange(n)}
    if split:
        blocks |= {"first": np.arange(n//2), "second": np.arange(n//2,n)}
    for key, ids in blocks.items():
        count = len(ids)
        right_gram = np.zeros((count,count), complex)
        left_gram = np.zeros_like(right_gram)
        for j in ids:
            val = boundary[ids,j] @ right_ext[j].T
            right_gram += val @ val.conj().T
        for i in ids:
            seam = np.einsum("jkl,jl->jk", gr[ids], boundary[i,ids])
            val = direct[i] + seam @ left_ext[i].T
            left_gram += val.conj() @ val.T
        right_eigen = normalized_eigen(right_gram)/count**2
        left_eigen = normalized_eigen(left_gram)/count**2
        out[key] = (np.sort(np.r_[right_eigen,left_eigen])[::-1], left_eigen, right_eigen)
        if keep_grams:
            out[key] += (left_gram/count**2, right_gram/count**2)
    return out


def statistics(eigen):
    norm = float(np.sqrt(eigen.sum()))
    if norm == 0:
        return [0., 0, 0, 0, 0, 0., 0.]
    p = eigen / norm**2
    tail = np.r_[np.cumsum(eigen[::-1])[::-1], 0.]
    ranks = [np.count_nonzero(tail > tol**2) for tol in (1e-2,1e-3,1e-2*norm,1e-3*norm)]
    return [norm, *ranks, -np.sum(p[p>0]*np.log2(p[p>0])), p[0]]
