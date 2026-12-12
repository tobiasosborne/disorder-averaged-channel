"""Shared code for the magnetic-field plates: data loading, fields derived from the sampled runs, type.

Everything drawn from these arrays is SAMPLED (see sim_mag.py). Conventions: arrays are indexed [ix, iy],
site x = ix - R, y = iy - R.
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import font_manager as fm
from scipy.ndimage import gaussian_filter, maximum_filter, minimum_filter

HERE = os.path.dirname(os.path.abspath(__file__))
for d in (os.path.join(HERE, 'fonts'), os.path.join(HERE, '..', 'fonts')):
    for f in sorted(os.listdir(d)):
        if f.endswith('.ttf'):
            fm.fontManager.addfont(os.path.join(d, f))

F_SERIF = dict(family='Old Standard TT')
F_BOLD = dict(family='Old Standard TT', weight='bold')
F_ITAL = dict(family='Old Standard TT', style='italic')
F_FAT = dict(family='Abril Fatface')
F_MONO = dict(family='Cutive Mono')


class Run:
    def __init__(self, name):
        d = os.path.join(HERE, 'data', name); self.dir = d; self.name = name
        self.meta = m = json.load(open(os.path.join(d, 'meta.json')))
        self.R = m['R']; self.L = 2 * self.R + 1; self.t = np.array(m['times'])
        self.phi = 2 * np.pi * m['alpha']; self.sigma = m['sigma']; self.force = m['force']
        self.lB = 1.0 / np.sqrt(abs(self.phi)) if self.phi else None
        x = np.arange(self.L) - self.R
        self.X, self.Y = np.meshgrid(x, x, indexing='ij'); self.x = x

    def arr(self, key):
        return np.load(os.path.join(self.dir, key + '.npy'), mmap_mode='r')

    def fields(self, k, one=False):
        """Density and site currents at frame k (mean over the potentials, or the first potential alone)."""
        p = 'one_' if one else ''
        rho = np.array(self.arr(p + 'rho')[k], float)
        jx = np.array(self.arr(p + 'jx')[k], float); jy = np.array(self.arr(p + 'jy')[k], float)
        return rho, *site_current(jx, jy)

    def landscape(self):
        """Energy of a lowest-Landau-level packet centred at each site, for the first potential:
        sigma * (v smoothed with the packet's density, a Gaussian of standard deviation l_B) - F y."""
        v = np.array(self.arr('one_v'), float)
        return self.sigma * gaussian_filter(v, self.lB, mode='nearest') - self.force * self.Y

    def centroid(self, one=True):
        rho = self.arr('one_rho' if one else 'rho')
        cx = np.array([(rho[k] * self.X).sum() / rho[k].sum() for k in range(rho.shape[0])])
        cy = np.array([(rho[k] * self.Y).sum() / rho[k].sum() for k in range(rho.shape[0])])
        return cx, cy


    def mean_rho(self, k):
        return np.array(self.arr('rho')[k], float)

    @property
    def samples(self):
        return self.meta['samples']


class Chan(Run):
    """The disorder average for the launch of run `name`, read from data/<name>_ch (chan.py, chan.c): the mean
    over antithetic pairs of potentials and its standard error, on a window of the patch. fields(k) returns
    full-patch arrays, zero outside the window; the current is set to zero wherever it is not resolved, that
    is where (Jx/se_x)^2 + (Jy/se_y)^2 < nse^2 (chance of a false mark about exp(-nse^2/2) a site). SAMPLED."""

    def __init__(self, name, nse=3.0):
        Run.__init__(self, name)
        d = os.path.join(HERE, 'data', name + '_ch'); self.cmeta = cm = json.load(open(os.path.join(d, 'meta.json')))
        z = np.load(os.path.join(d, 'acc.npz')); self.n = n = int(z['n']); self.nse = nse
        assert np.allclose(cm['times'], self.meta['times']) and cm['alpha'] == self.meta['alpha'] and cm['sigma'] == self.meta['sigma']
        xa, xb, ya, yb = cm['crop']; R = self.R; self.crop = (xa, xb, ya, yb)
        self.win = (slice(xa + R, xb + R + 1), slice(ya + R, yb + R + 1)); shp = (-1, 3, xb - xa + 1, yb - ya + 1)
        self.mean = (z['S1'] / n).reshape(shp).astype(np.float32)
        var = np.maximum(z['S2'] / n - (z['S1'] / n) ** 2, 0.0) / (n - 1)          # variance of the mean of n pairs
        self.se = np.sqrt(var).reshape(shp).astype(np.float32)
        self.cen = z['C1'] / n; self.cen_se = np.sqrt(np.maximum(z['C2'] / n - self.cen ** 2, 0.0) / (n - 1))

    @property
    def samples(self):
        return 2 * self.n

    def resolved(self, k):
        m, e = self.mean[k].astype(float), np.maximum(self.se[k].astype(float), 1e-30)   # no spread at all (time 0): resolved
        return (m[1] / e[1]) ** 2 + (m[2] / e[2]) ** 2 >= self.nse ** 2

    def _full(self, a):
        out = np.zeros((self.L, self.L)); out[self.win] = a; return out

    def fields(self, k, one=False, mask=True):
        if one: return Run.fields(self, k, True)
        ok = self.resolved(k) if mask else 1.0
        return self._full(self.mean[k, 0]), self._full(self.mean[k, 1] * ok), self._full(self.mean[k, 2] * ok)

    def mean_rho(self, k):
        return self._full(self.mean[k, 0])

    def centroid(self, one=True):
        return Run.centroid(self, True) if one else (self.cen[:, 0], self.cen[:, 1])

    def report(self, floor, lo=1e-5, ks=None):
        """Over the frames ks: fraction of window sites with mean current above `floor` that are resolved, and the
        median relative standard error of the probability where it exceeds `lo`."""
        ks = range(self.mean.shape[0]) if ks is None else ks; a = b = 0; rel = []
        for k in ks:
            J = np.hypot(self.mean[k, 1], self.mean[k, 2]); m = J > floor; a += int((m & self.resolved(k)).sum()); b += int(m.sum())
            p = self.mean[k, 0] > lo; rel.append(np.median(self.se[k, 0][p] / self.mean[k, 0][p]) if p.any() else np.nan)
        return a / max(b, 1), float(np.nanmedian(rel))


def site_current(jx, jy):
    """Bond currents -> a vector at each site: the mean of the currents on the two bonds along each axis."""
    L = jx.shape[1]
    sx = np.zeros((L, L)); sy = np.zeros((L, L))
    sx[:-1] += 0.5 * jx; sx[1:] += 0.5 * jx
    sy[:, :-1] += 0.5 * jy; sy[:, 1:] += 0.5 * jy
    return sx, sy


def extrema(U, size=9, prominence=0.0):
    """Local maxima and minima of U over a (size x size) neighbourhood."""
    mx = (U == maximum_filter(U, size)); mn = (U == minimum_filter(U, size))
    return np.argwhere(mx), np.argwhere(mn)


def curl(sx, sy):
    """Lattice circulation density (d sy/dx - d sx/dy) at each site, central differences."""
    return np.gradient(sy, axis=0) - np.gradient(sx, axis=1)
