"""Study C: the wind map. Streaks follow the mean probability current; their length and brightness count
decades of current. After Fernanda Viegas and Martin Wattenberg's Wind Map (2012). SAMPLED data."""
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from scipy.ndimage import map_coordinates
import mag
from mag import F_SERIF, F_BOLD, F_ITAL, F_MONO

GROUND = '#20252B'; CHALK = '#F1EEE6'; DIM = '#8E949B'; ROSE = '#E88AA6'; CYAN = '#58B7D6'
W, H, DPI = 2400, 1350, 150
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Old Standard TT', 'mathtext.it': 'Old Standard TT:italic',
                     'mathtext.bf': 'Old Standard TT:bold'})


def streaks(ax, r, sx, sy, floor, decades, n=14000, steps=30, ds=0.13, seed=1, crop=None, color=CHALK, lw=0.42):
    """n streaks, each the path of a point carried along the current for `steps` steps. The step length is
    proportional to the number of decades of current above `floor` (0 below it, 1 at `decades` decades)."""
    rng = np.random.default_rng(seed); xa, xb, ya, yb = crop
    p = np.column_stack([rng.uniform(xa, xb, n), rng.uniform(ya, yb, n)])
    def field(p):
        c = [p[:, 0] + r.R, p[:, 1] + r.R]
        u = map_coordinates(sx, c, order=1, mode='nearest'); v = map_coordinates(sy, c, order=1, mode='nearest')
        m = np.hypot(u, v) + 1e-300
        s = np.clip(np.log10(m / floor) / decades, 0, 1)
        return np.column_stack([u / m, v / m]) * s[:, None], s
    path = [p.copy()]; sp = None
    for _ in range(steps):
        d1, s = field(p); d2, _ = field(p + 0.5 * ds * 6 * d1)   # midpoint rule
        p = p + ds * 6 * d2; path.append(p.copy()); sp = s if sp is None else np.maximum(sp, s)
    path = np.array(path)                                   # steps+1, n, 2
    segs = []; cols = []; wid = []
    base = np.array(plt.matplotlib.colors.to_rgb(color))
    for q in range(steps):
        a = (q + 1) / steps                                 # the head is brightest
        seg = np.stack([path[q], path[q + 1]], axis=1); keep = sp > 0.02
        segs.append(seg[keep]); al = (0.04 + 0.5 * a ** 2.0) * (0.25 + 0.75 * sp[keep])
        cols.append(np.column_stack([np.tile(base, (keep.sum(), 1)), al])); wid.append(np.full(keep.sum(), lw * (0.5 + 0.8 * a)))
    ax.add_collection(LineCollection(np.concatenate(segs), colors=np.concatenate(cols), linewidths=np.concatenate(wid), capstyle='round', zorder=3))
    return int((sp > 0.02).sum())


def panel(fig, box, r, k, crop, floor, decades, title, sub, color=CHALK, n=9000):
    x0, y0, w, h = box
    ax = fig.add_axes([x0 / W, 1 - (y0 + h) / H, w / W, h / H]); ax.set_facecolor(GROUND)
    rho, sx, sy = r.fields(k)
    ns = streaks(ax, r, sx, sy, floor, decades, crop=crop, color=color)
    # the density, as faint rose level lines, one per decade
    ax.contour(r.X, r.Y, np.log10(np.maximum(rho, 1e-30)), levels=np.arange(-6, 0), colors=ROSE, linewidths=0.55, alpha=0.75, zorder=2)
    ax.set_xlim(crop[0], crop[1]); ax.set_ylim(crop[2], crop[3]); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(DIM); s.set_linewidth(0.8)
    fig.text(x0 / W, 1 - (y0 - 44) / H, title, fontsize=22 * 72 / DPI, color=CHALK, **F_SERIF)
    fig.text(x0 / W, 1 - (y0 - 14) / H, sub, fontsize=13 * 72 / DPI, color=DIM, **F_ITAL)
    return ns


def plate(out='study/C_wind.png'):
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(GROUND)
    a = mag.Run('site'); k = len(a.t) - 1
    s = 900; crop = (-36, 36, -36, 36)
    na = panel(fig, (90, 300, s, s), a, k, crop, 1e-8, 5.0, 'Flux 1/16 per plaquette', 'outward, in braided streams')
    try:
        b = mag.Run('site0')
        nb = panel(fig, (90 + s + 70, 300, s, s), b, len(b.t) - 1, crop, 1e-8, 5.0, 'No field', 'the same launch with no field', color=CYAN)
    except FileNotFoundError:
        nb = 0
    fig.text(90 / W, 1 - 120 / H, 'Where the probability is going', fontsize=40 * 72 / DPI, color=CHALK, **F_SERIF)
    fig.text(90 / W, 1 - 172 / H, 'A launch from one site, mean over %d potentials, at time %d / J.  Rose lines: equal probability, one per decade.  The braiding is what %d potentials leave; more would smooth it.' % (a.meta['samples'], round(a.t[k]), a.meta['samples']),
             fontsize=17 * 72 / DPI, color=DIM, **F_ITAL)
    x = 90 + 2 * s + 140
    fig.text(x / W, 1 - 330 / H, 'How to read', fontsize=17 * 72 / DPI, color=CHALK, **F_BOLD)
    fig.text(x / W, 1 - 370 / H, 'Each streak is the path of a\npoint carried by the mean\nprobability current, bright\nat its head.\n\nIts length counts decades of\ncurrent above $10^{-8}$ per unit\ntime: five decades for the\nlongest.\n\n%d streaks.' % na,
             fontsize=13.5 * 72 / DPI, color=CHALK, va='top', linespacing=1.35, **F_SERIF)
    fig.text(90 / W, 1 - (H - 50) / H, 'SAMPLED, NOT A THEOREM.  disorder %.1f J  ·  open patch %d × %d' % (a.meta['sigma'], a.L, a.L),
             fontsize=11.5 * 72 / DPI, color=DIM, **F_MONO)
    fig.savefig(out, dpi=DPI, facecolor=GROUND); plt.close(fig); print(out, na, nb)


if __name__ == '__main__':
    plate()
