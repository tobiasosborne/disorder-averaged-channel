"""Shared drawing code for the film: palette, type, data loading, isoline charts."""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.transforms import Affine2D
from scipy.special import jv

HERE = os.path.dirname(os.path.abspath(__file__))
for f in os.listdir(os.path.join(HERE, 'fonts')):
    fm.fontManager.addfont(os.path.join(HERE, 'fonts', f))

# One meaning per colour, for the whole film.
PAPER = '#F3F1EB'; INK = '#1C1B1A'; RULE = '#B9B4A9'; MUTED = '#4F4B46'
ROSE = ['#F4E3E1', '#F2D2D5', '#EFBDC6', '#EAA3B4', '#E3859F', '#D96388', '#C7406E', '#A7224F']  # averaged probability
ROSE_INK = '#B5214F'
CYAN = '#2496BF'       # the same particle with no disorder
GREEN = ['#E6EEDF', '#D5E5CC', '#C0D9B6', '#A7CB9D', '#8BBB83', '#6CA96A', '#4C9453', '#2F7B40']  # one potential alone
GREEN_INK = '#17713B'

T_TITLE = dict(family='Film Jost Medium')
T_LABEL = dict(family='Film Jost')
T_TEXT = dict(family='Film Comm')
T_SEMI = dict(family='Film Comm Semi')
T_NUM = dict(family='Cutive Mono')

W, H, DPI = 1920, 1080, 100
FPS = 24


def new_frame():
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    fig.patch.set_facecolor(PAPER)
    return fig


def px_axes(fig, x, y, w, h, **kw):
    """Axes placed in pixels from the top-left corner of the frame."""
    ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H], **kw)
    return ax


def text(fig, x, y, s, size=18, color=INK, ha='left', va='baseline', style=T_TEXT, spacing=0, **kw):
    """Text placed in pixels from the top-left corner. spacing: letterspacing as a thin-space hack."""
    if spacing:
        s = (' ' * spacing).join(s)
    return fig.text(x / W, 1 - y / H, s, fontsize=size * 72 / DPI, color=color, ha=ha, va=va, **style, **kw)


def load(name):
    d = os.path.join(HERE, 'data', name)
    meta = json.load(open(os.path.join(d, 'meta.json')))
    mean = np.load(os.path.join(d, 'mean.npy'), mmap_mode='r')
    return meta, mean


def sym2(p):
    """Average over the eight symmetries of the square (they preserve the law of the potential)."""
    q = p + p[::-1, :] + p[:, ::-1] + p[::-1, ::-1]
    return (q + q.T) / 8.0


def sym1(p):
    return 0.5 * (p + p[::-1])


def sym3(p):
    q = p
    for ax in range(3):
        q = q + np.flip(q, ax)
    q = q + q.transpose(1, 2, 0) + q.transpose(2, 0, 1)
    q = q + q.transpose(1, 0, 2)
    return q / 48.0


def lg(p, floor=1e-30):
    return np.log10(np.maximum(p, floor))


def free_density(R, t, dim):
    x = np.arange(-R, R + 1)
    b = jv(x, 2.0 * t) ** 2
    if dim == 1: return b
    if dim == 2: return np.outer(b, b)
    return b[:, None, None] * b[None, :, None] * b[None, None, :]


def frame_axes(ax, half, major=16, minor=4, labels=True, size=13, lw=1.0):
    """Neatline with lattice ticks, in the manner of an atlas sheet."""
    ax.set_xlim(-half - .5, half + .5); ax.set_ylim(-half - .5, half + .5)
    ax.set_aspect('equal')
    ax.set_facecolor(PAPER)
    for s in ax.spines.values():
        s.set_linewidth(lw); s.set_color(INK)
    tk = np.arange(-(half // major) * major, half + 1, major)
    mk = np.arange(-(half // minor) * minor, half + 1, minor)
    ax.set_xticks(tk); ax.set_yticks(tk)
    ax.set_xticks(mk, minor=True); ax.set_yticks(mk, minor=True)
    ax.tick_params(which='major', length=7, width=.8, color=INK, direction='out', top=True, right=True,
                   labelsize=size * 72 / DPI, labelcolor=MUTED, pad=4)
    ax.tick_params(which='minor', length=3.5, width=.5, color=INK, direction='out', top=True, right=True)
    if labels:
        ax.set_xticklabels([str(abs(int(v))) for v in tk], **T_NUM)
        ax.set_yticklabels([str(abs(int(v))) for v in tk], **T_NUM)
    else:
        ax.set_xticklabels([]); ax.set_yticklabels([])
    for v in tk:
        ax.axhline(v, color=RULE, lw=.4, alpha=.55, zorder=0.5)
        ax.axvline(v, color=RULE, lw=.4, alpha=.55, zorder=0.5)


def isolines(ax, logp, R, lo=-7, wash=ROSE, ink=INK, half_decades=True, lw=1.0, transform=None, alpha=1.0,
             zorder=2):
    """Washes between decades of probability, an ink line at every decade, a hairline at every half."""
    x = np.arange(-R, R + 1)
    kw = {} if transform is None else dict(transform=transform)
    lev = np.arange(lo, 1)                                  # lo .. 0
    cols = wash[-(len(lev) - 1):] if len(lev) - 1 <= len(wash) else wash
    ax.contourf(x, x, logp.T, levels=list(lev), colors=cols[:len(lev) - 1], zorder=zorder, alpha=alpha,
                antialiased=True, **kw)
    if half_decades:
        ax.contour(x, x, logp.T, levels=list(lev[:-1] + .5), colors=[ink], linewidths=.35 * lw, linestyles='solid', alpha=.55 * alpha,
                   zorder=zorder + .1, **kw)
    ax.contour(x, x, logp.T, levels=list(lev[:-1]), colors=[ink], linewidths=.9 * lw, linestyles='solid', alpha=.9 * alpha,
               zorder=zorder + .2, **kw)
