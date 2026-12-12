#!/usr/bin/env python3
"""Weather and climate of a charged particle: the film.

Two ways of drawing, used side by side. On pale paper, the weather chart of ONE potential (isobars = the
energy landscape felt by a packet of the lowest Landau level, wind barbs = probability current, green wash =
probability). On slate, the wind map of the MEAN over the potentials (streaks carried by the mean current,
rose lines of equal mean probability). Every frame is drawn from the sampled runs of sim_mag.py.

    film_mag.py still <scene> <frame>     one frame, to study/
    film_mag.py render [scene ...]        all frames of the scenes, to frames/<scene>/
    film_mag.py encode                    frames -> out/magnetic.mp4
"""
import os, sys, subprocess
import numpy as np
import multiprocessing as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.collections import LineCollection
from matplotlib.colors import ListedColormap, BoundaryNorm, to_rgb
from scipy.ndimage import zoom, gaussian_filter, map_coordinates
import mag
from mag import F_SERIF, F_BOLD, F_ITAL, F_FAT, F_MONO

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, DPI, FPS = 1920, 1080, 100, 24
PAPER = '#EDF1EE'; INK = '#161514'; BROWN = '#A8644A'; MUTED = '#55504A'
GREEN = ['#C6DDBD', '#A9CDA1', '#88BA85', '#63A46A', '#3E8B50']        # one potential: probability, one tone per decade
SLATE = '#20252B'; CHALK = '#F1EEE6'; DIM = '#9AA0A6'; ROSE = '#E88AA6'  # mean over the potentials
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Old Standard TT', 'mathtext.it': 'Old Standard TT:italic',
                     'mathtext.bf': 'Old Standard TT:bold'})
BARB = dict(sizes=dict(emptybarb=0.0, spacing=0.17, height=0.42, width=0.25), barb_increments=dict(half=5, full=10, flag=1e9))


def fs(px):
    return px * 72 / DPI


def axes(fig, box, zorder=0, face='none'):
    x, y, w, h = box
    ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H], zorder=zorder)
    ax.patch.set_facecolor(face); ax.patch.set_alpha(0 if face == 'none' else 1)
    return ax


def text(fig, x, y, s, size, style=F_SERIF, color=INK, **kw):
    return fig.text(x / W, 1 - y / H, s, fontsize=fs(size), color=color, **style, **kw)


def fine(r, Z, f=6):
    n = (r.L - 1) * f + 1; x = np.linspace(-r.R, r.R, n)
    X, Y = np.meshgrid(x, x, indexing='ij')
    return X, Y, zoom(Z, n / r.L, order=3, mode='nearest', grid_mode=False)


# ---------------------------------------------------------------- the weather chart (one potential)

def overlay(r, crop, w, h, dlev, label_every=2, hl_size=13, lw=1.0, hl_font=19, lab_font=15):
    """What does not change in a chart: graticule, a dot per site, isobars with their figures, H and L, frame."""
    xa, xb, ya, yb = crop
    fig = plt.figure(figsize=(w / DPI, h / DPI), dpi=DPI); fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1]); ax.patch.set_alpha(0)
    gx, gy = np.meshgrid(np.arange(np.ceil(xa), xb + 1), np.arange(np.ceil(ya), yb + 1))
    ax.scatter(gx.ravel(), gy.ravel(), s=0.7, color=BROWN, linewidth=0)
    for g in range(-200, 201, 10):
        if xa <= g <= xb: ax.plot([g, g], [ya, yb], color=BROWN, lw=0.6)
        if ya <= g <= yb: ax.plot([xa, xb], [g, g], color=BROWN, lw=0.6)
    U = r.landscape() * 100.0
    lev = np.arange(np.floor(U.min() / dlev) * dlev, U.max() + dlev, dlev)
    cs = ax.contour(*fine(r, U), levels=lev, colors=INK, linewidths=lw, linestyles='solid')
    lab = ax.clabel(cs, levels=cs.levels[::label_every], fmt=lambda v: ('%d' % round(v)).replace('-', '−'), fontsize=fs(lab_font), inline=True, inline_spacing=5)
    for t in lab: t.set(**F_FAT); t.set_color(INK)
    mx, mn = mag.extrema(U, size=hl_size)
    for pts, s in ((mx, 'H'), (mn, 'L')):
        for i, j in pts:
            X_, Y_ = i - r.R, j - r.R
            if xa + 2 < X_ < xb - 2 and ya + 2 < Y_ < yb - 2:
                t = ax.text(X_, Y_, s, fontsize=fs(hl_font), ha='center', va='center', color=PAPER, **F_BOLD)
                t.set_path_effects([pe.withStroke(linewidth=1.4, foreground=INK)])
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.axis('off')
    ax.add_patch(plt.Rectangle((xa, ya), xb - xa, yb - ya, fill=False, edgecolor=INK, linewidth=2.6))
    fig.canvas.draw(); arr = np.asarray(fig.canvas.buffer_rgba()).copy(); plt.close(fig)
    return arr


def a_panel(fig, box, S, k):
    r = S['one']; crop = S['cropA']; xa, xb, ya, yb = crop; x, y, w, h = box
    rho, sx, sy = r.fields(k, one=True)
    ax = axes(fig, box, zorder=0, face=PAPER)
    cm = ListedColormap([PAPER] + GREEN); cm.set_under(PAPER); cm.set_over(GREEN[-1]); lo = S['lo']
    ax.imshow(np.log10(np.maximum(rho, 1e-30)).T, origin='lower', extent=(-r.R - .5, r.R + .5, -r.R - .5, r.R + .5), cmap=cm,
              norm=BoundaryNorm(np.arange(lo - 1, lo + len(GREEN) + 1), cm.N), interpolation='nearest')
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.axis('off')
    fig.figimage(S['overlay'], xo=x, yo=H - (y + h), origin='upper', zorder=1)
    ax = axes(fig, box, zorder=2)
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb)
    st = S['step']; sl = (slice(st // 2, None, st), slice(st // 2, None, st))
    X, Y, u, v = r.X[sl].ravel(), r.Y[sl].ravel(), sx[sl].ravel(), sy[sl].ravel()
    m = np.hypot(u, v); keep = (m > S['floorA']) & (X > xa) & (X < xb) & (Y > ya) & (Y < yb)
    X, Y, u, v, m = X[keep], Y[keep], u[keep], v[keep], m[keep]
    if len(X):
        code = 5.0 * (np.floor(2 * np.log10(m / S['floorA'])) + 1) + 0.1
        ax.barbs(X, Y, u / m * code, v / m * code, length=S.get('barb', 5.6), linewidth=0.75, color=INK, pivot='tip', zorder=3, **BARB)
        ax.scatter(X, Y, s=7, facecolor=PAPER, edgecolor=INK, linewidth=0.6, zorder=4)
    if S.get('track'):
        cx, cy = S['cen']
        ax.plot(cx[:k + 1], cy[:k + 1], color=INK, lw=2.0, zorder=5, solid_capstyle='round')
        for q in range(0, k + 1, S['mark']):
            ax.scatter([cx[q]], [cy[q]], s=50, facecolor=PAPER, edgecolor=INK, linewidth=1.5, zorder=6)
            t = ax.text(cx[q], cy[q] + S.get('markdy', 1.6), '%d' % round(r.t[q]), fontsize=fs(14), ha='center', va='bottom', zorder=6, color=INK, **F_ITAL)
            t.set_path_effects([pe.withStroke(linewidth=2.5, foreground=PAPER)])
    ax.set_xticks([g for g in range(-200, 201, 10) if xa <= g <= xb]); ax.set_yticks([g for g in range(-200, 201, 10) if ya <= g <= yb])
    ax.tick_params(length=0, labelsize=fs(12), labelcolor=BROWN, pad=5)
    for l in ax.get_xticklabels() + ax.get_yticklabels(): l.set(**F_MONO)
    for s in ax.spines.values(): s.set_visible(False)
    return len(X)


def a_key(fig, x, y, S, wide=False):
    text(fig, x, y, 'How to read the chart', 17, F_BOLD)
    ax = axes(fig, (x, y + 14, 300, 300)); ax.set_xlim(0, 30); ax.set_ylim(30, 0); ax.axis('off')
    yy = 3.0
    for n, lab in ((1, 'half a decade'), (2, 'one decade'), (6, 'three decades')):
        ax.barbs([5.5], [yy], [-(5.0 * n + 0.1)], [0], length=5.6, linewidth=0.75, color=INK, pivot='tip', **BARB)
        ax.scatter([5.5], [yy], s=7, facecolor=PAPER, edgecolor=INK, linewidth=0.6, zorder=4)
        ax.text(9.5, yy, lab, va='center', fontsize=fs(14), color=INK, **F_SERIF); yy += 3.0
    ax.text(0, yy, 'Current of probability at a\nsite. It flows from the feathers\nto the circle; feathers count\ndecades above $10^{%d}$.' % round(np.log10(S['floorA'])),
            va='top', fontsize=fs(14), color=INK, linespacing=1.3, **F_SERIF)
    yy += 9.6
    for i, c in enumerate(GREEN):
        ax.add_patch(plt.Rectangle((i * 3.0, yy), 3.0, 1.6, facecolor=c, edgecolor='none'))
    ax.text(0, yy + 2.1, '$10^{%d}$' % S['lo'], va='top', fontsize=fs(13), **F_SERIF); ax.text(15, yy + 2.1, '1', va='top', ha='right', fontsize=fs(13), **F_SERIF)
    ax.text(16.2, yy + 0.8, 'probability,\na tone a decade', va='center', fontsize=fs(13), linespacing=1.2, **F_SERIF)
    yy += 6.0
    ax.plot([0, 5.5], [yy, yy], color=INK, lw=1.0); ax.text(2.75, yy, ' 20 ', ha='center', va='center', fontsize=fs(14), backgroundcolor=PAPER, **F_FAT)
    ax.text(7, yy, 'isobar: energy of the\npacket there, in J/100', va='center', fontsize=fs(13), linespacing=1.2, **F_SERIF)


# ---------------------------------------------------------------- the wind map (mean over the potentials)

def make_streaks(r, ks, crop, floor, decades, n, vmax=0.45, life=90, seed=1, trail=26):
    """Positions of n points carried by the mean current, one row per film frame. A point moves, per frame,
    vmax sites times the number of decades of current above `floor` (as a fraction of `decades`, at most 1)."""
    rng = np.random.default_rng(seed); xa, xb, ya, yb = crop; nf = len(ks)
    p = np.column_stack([rng.uniform(xa, xb, n), rng.uniform(ya, yb, n)])
    age = rng.integers(0, life, n)
    pos = np.zeros((nf, n, 2), np.float32); birth = np.zeros((nf, n), np.int32); spd = np.zeros((nf, n), np.float32)
    b = np.zeros(n, np.int32); last = None; fld = None
    for f, k in enumerate(ks):
        if k != last:
            _, sx, sy = r.fields(k); fld = (sx, sy); last = k
        def field(q):
            c = [q[:, 0] + r.R, q[:, 1] + r.R]
            u = map_coordinates(fld[0], c, order=1, mode='nearest'); v = map_coordinates(fld[1], c, order=1, mode='nearest')
            m = np.hypot(u, v) + 1e-300; s = np.clip(np.log10(m / floor) / decades, 0, 1)
            return np.column_stack([u / m, v / m]) * s[:, None], s
        d1, s = field(p); d2, _ = field(p + 0.5 * vmax * d1); p = p + vmax * d2
        age += 1
        dead = (age > life) | (p[:, 0] < xa) | (p[:, 0] > xb) | (p[:, 1] < ya) | (p[:, 1] > yb)
        nd = int(dead.sum())
        if nd:
            p[dead] = np.column_stack([rng.uniform(xa, xb, nd), rng.uniform(ya, yb, nd)]); age[dead] = 0; b[dead] = f
        pos[f] = p; birth[f] = b; spd[f] = s
    return dict(pos=pos, birth=birth, spd=spd, trail=trail)


def c_panel(fig, box, r, k, f, crop, st, lo, color=CHALK):
    xa, xb, ya, yb = crop
    ax = axes(fig, box, face=SLATE)
    rho = r.mean_rho(k)
    Z = gaussian_filter(np.log10(np.maximum(rho, 1e-30)), 1.0)
    ax.contour(r.X, r.Y, Z, levels=np.arange(lo, 0), colors=ROSE, linewidths=0.8, alpha=0.8, zorder=2, linestyles='solid')
    T = st['trail']; f0 = max(0, f - T); P = st['pos'][f0:f + 1]; b = st['birth'][f]; base = np.array(to_rgb(color))
    segs = []; cols = []; wid = []
    for q in range(len(P) - 1):
        ok = (b <= f0 + q) & (st['spd'][f] > 0.03)
        a = (q + 1) / max(len(P) - 1, 1)
        seg = np.stack([P[q][ok], P[q + 1][ok]], axis=1); segs.append(seg)
        al = (0.05 + 0.75 * a ** 1.8) * (0.3 + 0.7 * st['spd'][f][ok])
        cols.append(np.column_stack([np.tile(base, (int(ok.sum()), 1)), al])); wid.append(np.full(int(ok.sum()), 0.55 + 0.75 * a))
    if segs:
        ax.add_collection(LineCollection(np.concatenate(segs), colors=np.concatenate(cols), linewidths=np.concatenate(wid), capstyle='round', zorder=3))
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(INK); s.set_linewidth(2.6)
    return ax


def c_key(fig, x, y, S, color=INK):
    text(fig, x, y, 'How to read the wind map', 17, F_BOLD, color=color)
    text(fig, x, y + 30, 'Each streak is a point carried by\nthe mean current of probability,\nbright at its head. The faster it\nruns, the larger the current: full\nspeed is $10^{%d}$ per unit time, and\nit stops below $10^{%d}$.' %
         (round(np.log10(S['floorC'])) + S['decades'], round(np.log10(S['floorC']))), 14, F_SERIF, color=color, va='top', linespacing=1.3)
    ax = axes(fig, (x, y + 178, 300, 30)); ax.set_xlim(0, 30); ax.set_ylim(0, 3); ax.axis('off')
    ax.plot([0, 5.5], [1.5, 1.5], color='#C9547A', lw=1.4)
    ax.text(7, 1.5, 'equal mean probability,\none line per decade', va='center', fontsize=fs(13), color=color, linespacing=1.2, **F_SERIF)
    text(fig, x, y + 226, 'Streaks run only where the average\ncurrent is resolved: beyond three\nstandard errors of the estimate.', 14, F_SERIF, color=color, va='top', linespacing=1.3)


# ---------------------------------------------------------------- scenes

def kmap(nf, nk, hold0=18, hold1=36):
    f = np.arange(nf); u = np.clip((f - hold0) / max(nf - hold0 - hold1 - 1, 1), 0, 1)
    return np.round(u * (nk - 1)).astype(int)


SCENES = {}


def scene(name):
    def deco(fn):
        SCENES[name] = fn; return fn
    return deco


def footer(fig, s, color=MUTED):
    text(fig, 70, H - 34, 'SAMPLED, NOT A THEOREM.  ' + s, 13, F_MONO, color=color)


def head(fig, num, title, sub, t):
    text(fig, 70, 78, num, 20, F_ITAL, color=MUTED)
    text(fig, 70 + 14 * len(num) + 16, 78, title, 40, F_SERIF)
    text(fig, 70, 118, sub, 19, F_ITAL)
    text(fig, W - 70, 78, 'time %d / J' % round(t), 28, F_BOLD, ha='right')


@scene('hall')
def _hall():
    one = mag.Run('hall'); ch = mag.Chan('hall'); crop = (-62, 46, -15, 15); w = 1380; h = round(w * 30 / 108); nf = 20 * FPS
    S = dict(name='hall', nf=nf, one=one, cropA=crop, lo=-5, floorA=1e-5, step=3, track=True, mark=60, cen=one.centroid(one=True),
             floorC=1e-7, decades=4, w=w, h=h, ks=kmap(nf, len(one.t)))
    S['overlay'] = overlay(one, crop, w, h, 10)
    S['st'] = make_streaks(ch, S['ks'], crop, S['floorC'], S['decades'], 5200)
    def frame(f):
        k = S['ks'][f]; fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
        head(fig, 'I.', 'The Hall drift', 'A packet of the lowest Landau level is pushed up the chart. It goes across.', one.t[k])
        y1 = 178; y2 = y1 + h + 60
        text(fig, 70, y1 - 10, 'Weather: one potential', 17, F_BOLD); text(fig, 70, y2 - 10, 'Climate: the average over the potentials, from %s of them' % format(ch.samples, ','), 17, F_BOLD)
        a_panel(fig, (70, y1, w, h), S, k); c_panel(fig, (70, y2, w, h), ch, k, f, crop, S['st'], S['lo'])
        a_key(fig, 70 + w + 44, y1 + 6, S); c_key(fig, 70 + w + 44, y2 + 6, S)
        footer(fig, 'flux 1/16 per plaquette  ·  disorder 0.5 J  ·  force 0.05 J per site  ·  open patch %d × %d  ·  with no disorder the packet drifts %.3f sites per unit time' % (one.L, one.L, one.force / one.phi))
        return fig
    return S, frame


@scene('flip')
def _flip():
    a = mag.Chan('hall'); b = mag.Chan('hallm'); crop = (-62, 62, -15, 15); w = 1430; h = round(w * 30 / 124); nf = 9 * FPS
    S = dict(name='flip', nf=nf, floorC=1e-7, decades=4, lo=-5, ks=kmap(nf, len(a.t)))
    S['sa'] = make_streaks(a, S['ks'], crop, 1e-7, 4, 5200, seed=2); S['sb'] = make_streaks(b, S['ks'], crop, 1e-7, 4, 5200, seed=3)
    def frame(f):
        k = S['ks'][f]; fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
        head(fig, 'II.', 'Turn the field over', 'The same push, the same strength of disorder, the field reversed. The mean goes the other way.', a.t[k])
        y1 = 190; y2 = y1 + h + 70
        text(fig, 70, y1 - 10, 'Field out of the page: the average, from %s potentials' % format(a.samples, ','), 17, F_BOLD)
        text(fig, 70, y2 - 10, 'Field into the page: the average, from %s potentials' % format(b.samples, ','), 17, F_BOLD)
        c_panel(fig, (70, y1, w, h), a, k, f, crop, S['sa'], S['lo']); c_panel(fig, (70, y2, w, h), b, k, f, crop, S['sb'], S['lo'])
        c_key(fig, 70 + w + 44, y1 + 6, S)
        text(fig, 70 + w + 44, y2 + 6, 'In both the mean also creeps up\nthe chart, with the force. That\npart does not change sign: it is\nwhat the disorder adds.', 14, F_SERIF, va='top', linespacing=1.3)
        footer(fig, 'flux 1/16 per plaquette, both signs  ·  disorder 0.5 J  ·  force 0.05 J per site  ·  open patch %d × %d' % (a.L, a.L))
        return fig
    return S, frame


def _square(name, run, num, title, sub, cropA, cropC, dlev, lo, floorA, floorC, decades, step, secs, foot, track=False, mark=40, n=6000, label_every=2, hl=13, barb=5.6, vmax=0.45, note='', hl_font=19, lab_font=15, lw=1.0):
    one = mag.Run(run); ch = mag.Chan(run); s = 800; nf = secs * FPS
    S = dict(name=name, nf=nf, one=one, cropA=cropA, lo=lo, floorA=floorA, step=step, track=track, mark=mark, floorC=floorC, decades=decades,
             ks=kmap(nf, len(one.t)), barb=barb, markdy=0.5)
    if track: S['cen'] = one.centroid(one=True)
    S['overlay'] = overlay(one, cropA, s, s, dlev, label_every=label_every, hl_size=hl, hl_font=hl_font, lab_font=lab_font, lw=lw)
    S['st'] = make_streaks(ch, S['ks'], cropC, floorC, decades, n, vmax=vmax)
    def frame(f):
        k = S['ks'][f]; fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
        head(fig, num, title, sub, one.t[k])
        y = 186
        text(fig, 70, y - 10, 'Weather: one potential', 17, F_BOLD); text(fig, 70 + s + 40, y - 10, 'Climate: the average, from %s potentials' % format(ch.samples, ','), 17, F_BOLD)
        a_panel(fig, (70, y, s, s), S, k); c_panel(fig, (70 + s + 40, y, s, s), ch, k, f, cropC, S['st'], lo)
        x = 70 + 2 * s + 40 + 26
        text(fig, x, y + 24, note, 14, F_SERIF, va='top', linespacing=1.3)
        footer(fig, foot % dict(L=one.L))
        return fig
    return S, frame


@scene('orbit')
def _orbit():
    return _square('orbit', 'orbit2', 'III.', 'The orbit', 'Given a kick, the packet goes round. Disorder winds the circle down.', (-9, 19, -14, 14), (-9, 19, -14, 14),
                   1, -4, 1e-4, 1e-6, 4, 2, 11, 'flux 1/64 per plaquette  ·  disorder 0.2 J  ·  no force  ·  open patch %(L)d × %(L)d', track=True, mark=40, n=5000,
                   label_every=2, hl=9, barb=6.4, vmax=0.3,
                   note='No push here,\nonly a kick.\n\nIn the mean\nthe current\nkeeps going\nround after\nthe packet\nhas stopped\nmoving.')


@scene('coast')
def _coast():
    return _square('coast', 'ring', 'IV.', 'The coast', 'At the wall the flow is one-way. It goes round the whole patch and does not turn back.', (-40.5, 40.5, -40.5, 40.5), (-40.5, 40.5, -40.5, 40.5),
                   5, -5, 1e-5, 1e-6, 3.3, 3, 20, 'flux 1/16 per plaquette  ·  disorder 0.3 J  ·  no force  ·  open patch %(L)d × %(L)d  ·  the packet is launched at the wall, at an energy between the two lowest Landau levels',
                   n=7000, label_every=3, hl=17, barb=5.0, hl_font=15, lab_font=12, lw=0.8,
                   note='The frame is\nthe wall of\nthe patch.\n\nNothing\npushes. The\ninterior is\nnearly still;\nthe edge\ncarries the\nflow, one\nway round.')


def card(lines, nf, ground=PAPER, ink=INK):
    def frame(f):
        fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(ground)
        for (y, s, size, style, col) in lines:
            text(fig, 150, y, s, size, style, color=ink if col is None else col, va='top', linespacing=1.4)
        return fig
    return dict(name='card', nf=nf), frame


@scene('title')
def _title():
    return card([(300, 'Weather and climate\nof a charged particle', 84, F_SERIF, None),
                 (560, 'One particle on a square lattice, in a magnetic field and a random potential.\nWeather is what it does in one potential. Climate is the average over all potentials: the disorder-averaged channel.', 25, F_ITAL, None),
                 (700, 'H = −J A + disorder.  A: hopping to the four neighbours, with a fixed magnetic flux through every plaquette.\nDisorder: an independent Gaussian energy on every site.', 17, F_MONO, MUTED),
                 (H - 80, 'EVERYTHING HERE IS SAMPLED, NOT A THEOREM: THE AVERAGE IS AN ESTIMATE FROM THOUSANDS OF POTENTIALS, ON FINITE OPEN PATCHES.', 15, F_MONO, MUTED)], 5 * FPS)


@scene('end')
def _end():
    return card([(300, 'Drawn from simulation', 60, F_SERIF, None),
                 (410, 'Each frame is computed, not illustrated: Chebyshev propagation of the lattice Schrödinger equation,\nexact to rounding on a finite open patch, for each potential. The average is taken over thousands of them,\nin pairs v and −v, and its standard error is kept at every site.', 22, F_ITAL, None),
                 (560, 'The charts follow the surface analyses of the U.S. Weather Bureau, 1940. The analogy is exact: a charged packet in a\nmagnetic field drifts along lines of equal energy as the wind blows along isobars on a turning Earth.', 22, F_ITAL, None),
                 (680, 'The wind maps follow Fernanda Viégas and Martin Wattenberg, Wind Map, 2012.', 22, F_ITAL, None),
                 (H - 80, 'SAMPLED, NOT A THEOREM.  film/magnetic/  ·  sim_mag.py  ·  chan.c  ·  film_mag.py', 15, F_MONO, MUTED)], 5 * FPS)


ORDER = ['title', 'hall', 'flip', 'orbit', 'coast', 'end']
_S = {}


def _render(args):
    name, f = args
    S, frame = _S[name]
    fig = frame(f); out = os.path.join(HERE, 'frames', name, '%05d.png' % f)
    fig.savefig(out, dpi=DPI, facecolor=fig.get_facecolor()); plt.close(fig)
    return f


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'still':
        name = sys.argv[2]; S, frame = SCENES[name]()
        for f in [int(a) for a in sys.argv[3:]] or [S['nf'] // 2]:
            fig = frame(f); out = os.path.join(HERE, 'study', 'film_%s_%04d.png' % (name, f))
            fig.savefig(out, dpi=DPI, facecolor=fig.get_facecolor()); plt.close(fig); print(out)
    elif cmd == 'render':
        names = sys.argv[2:] or ORDER; nw = int(os.environ.get('W', 8))
        for name in names:
            os.makedirs(os.path.join(HERE, 'frames', name), exist_ok=True)
            _S[name] = SCENES[name]()
            nf = _S[name][0]['nf']
            with mp.get_context('fork').Pool(nw) as pool:
                for i, f in enumerate(pool.imap_unordered(_render, [(name, f) for f in range(nf)], chunksize=4)):
                    if (i + 1) % 48 == 0: print(name, i + 1, '/', nf, flush=True)
            print(name, 'done', flush=True)
    elif cmd == 'encode':
        os.makedirs(os.path.join(HERE, 'out'), exist_ok=True); parts = []
        for name in ORDER:
            p = os.path.join(HERE, 'out', name + '.mp4'); parts.append(p)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(HERE, 'frames', name, '%05d.png'),
                            '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', p], check=True)
        lst = os.path.join(HERE, 'out', 'list.txt'); open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(HERE, 'out', 'magnetic.mp4')], check=True)
        print(os.path.join(HERE, 'out', 'magnetic.mp4'))
