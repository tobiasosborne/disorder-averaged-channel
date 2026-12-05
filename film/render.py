#!/usr/bin/env python3
"""Render the frames of the film. Every mark is computed from the sampled data in film/data.

  render.py list                      shot table with frame ranges
  render.py still <shot> <k> [out]    one frame of one shot
  render.py frames <shot> [n_workers] all frames of one shot into film/frames/<shot>/
"""
import sys, os, json
import numpy as np
from chart import *
from matplotlib.patches import Polygon, Rectangle
from matplotlib.lines import Line2D

STUDY = os.environ.get('STUDY') == '1'
ALIAS = dict(d1_s0500='d1_study', d1_s1000='d1_study', d1_s2309='d1_study', d2_s2309='d2_study',
             d2_s6000='d2_study', d2_s1000='d2_study', d3_s2309='d3_study', d3_s8000='d3_study') if STUDY else {}
_cache = {}


def data(name):
    name = ALIAS.get(name, name)
    if name not in _cache:
        meta, mean = load(name)
        _cache[name] = (meta, mean, np.array(meta['times']))
    return _cache[name]


def extra(name, fname):
    name = ALIAS.get(name, name)
    return np.load(os.path.join(HERE, 'data', name, fname), mmap_mode='r')


def clock_str(t):
    if t < 9.995: return f'{t:.2f}'
    if t < 99.95: return f'{t:.1f}'
    return f'{t:.0f}'


def header(fig, plate, title, right):
    text(fig, 70, 66, plate, size=15, color=MUTED, style=T_LABEL, spacing=1)
    text(fig, W / 2, 66, title, size=21, ha='center', style=T_TITLE, spacing=3)
    text(fig, W - 70, 66, right, size=15, color=MUTED, ha='right', style=T_TEXT)
    fig.add_artist(Line2D([70 / W, 1 - 70 / W], [1 - 84 / H] * 2, color=INK, lw=.8))
    fig.add_artist(Line2D([70 / W, 1 - 70 / W], [1 - 88 / H] * 2, color=INK, lw=.3))


def footer(fig, left, right='SAMPLED · NOT A THEOREM'):
    fig.add_artist(Line2D([70 / W, 1 - 70 / W], [1 - 1022 / H] * 2, color=INK, lw=.3))
    text(fig, 70, 1046, left, size=14.5, color=MUTED, style=T_TEXT)
    text(fig, W - 70, 1046, right, size=13.5, color=MUTED, ha='right', style=T_LABEL, spacing=2)


def clock(fig, x, y, t, label='TIME · UNITS OF 1/J'):
    text(fig, x, y, label, size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    text(fig, x, y + 46, clock_str(t), size=40, style=T_NUM)


def legend_decades(fig, x, y, lo=-7, wash=ROSE, title='PROBABILITY AT A SITE', free=True, w=44, hgt=20, side=False):
    text(fig, x, y, title, size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    ax = px_axes(fig, x, y + 12, w * (-lo), hgt)
    ax.set_xlim(0, -lo); ax.set_ylim(0, 1); ax.axis('off')
    cols = wash[-(-lo):]
    for i in range(-lo):
        ax.add_patch(Rectangle((i, 0), 1, 1, fc=cols[::-1][i], ec='none'))
        ax.plot([i, i], [0, 1], color=INK, lw=.9)
    ax.plot([-lo, -lo], [0, 1], color=INK, lw=.9)
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    for i in range(-lo + 1):
        if i == 0: lab = '1'
        else: lab = '10' + '⁻'.translate({}) + str(i).translate(sup)
        if i > 0: lab = '10ˉ' + str(i).translate(sup)
        text(fig, x + i * w, y + 12 + hgt + 19, lab, size=13.5, color=MUTED, ha='center', style=T_TEXT)
    if side:
        x0 = x; x = x + w * (-lo) + 46; yy = y + 14
        for j, (c, lw_, al, lab) in enumerate(((INK, .9, 1, 'a factor of ten'), (INK, .35, .7, 'half of one'),
                                                (CYAN, 1.3, 1, 'with no disorder'))):
            fig.add_artist(Line2D([x / W, (x + 34) / W], [1 - (yy + 25 * j) / H] * 2, color=c, lw=lw_, alpha=al))
            text(fig, x + 44, yy + 25 * j + 4, lab, size=14.5, color=MUTED)
        return
    yy = y + 12 + hgt + 46
    fig.add_artist(Line2D([x / W, (x + 34) / W], [1 - yy / H] * 2, color=INK, lw=.9))
    text(fig, x + 44, yy + 4, 'a factor of ten', size=14.5, color=MUTED)
    fig.add_artist(Line2D([(x + 190) / W, (x + 224) / W], [1 - yy / H] * 2, color=INK, lw=.35, alpha=.7))
    text(fig, x + 234, yy + 4, 'half of one', size=14.5, color=MUTED)
    if free:
        yy += 26
        fig.add_artist(Line2D([x / W, (x + 34) / W], [1 - yy / H] * 2, color=CYAN, lw=1.3))
        text(fig, x + 44, yy + 4, 'where the particle would be with no disorder', size=14.5, color=MUTED)


def ride_labels(ax, L, R, half, lo=-7, size=12.5):
    """A label on every decade line, where it crosses the upper half of the vertical axis."""
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    col = L[R, R:]                       # along +y from the origin
    for kk in range(lo, 0):
        below = np.nonzero(col < kk)[0]
        if len(below) == 0 or below[0] == 0: continue
        i = below[0]
        r = (i - 1) + (col[i - 1] - kk) / max(col[i - 1] - col[i], 1e-12)
        if r < 2.5 or r > half - 4: continue
        ax.text(0, r, '10ˉ' + str(-kk).translate(sup), fontsize=size * 72 / DPI, color=INK, ha='center', va='center',
                family='Film Comm', zorder=6, bbox=dict(boxstyle='square,pad=0.12', fc=PAPER, ec='none', alpha=.92))


def free_front(ax, t, half, **kw):
    r = 2.0 * t
    if r < half * 1.5:
        ax.plot([-r, r, r, -r, -r], [-r, -r, r, r, -r], color=CYAN, lw=1.3, zorder=5, clip_on=True, **kw)


def small_axes(ax, size=13):
    ax.set_facecolor(PAPER)
    for k, s in ax.spines.items():
        s.set_linewidth(.8); s.set_color(INK)
    ax.tick_params(length=4, width=.6, labelsize=size * 72 / DPI, labelcolor=MUTED, color=INK)
    for l in ax.get_xticklabels() + ax.get_yticklabels():
        l.set_family('Cutive Mono')


def time_axis(ax, meta, tmark=None):
    """x axis = the film's own time scale s in [0,1]; ticks at round values of J t."""
    tau = meta['tmax'] / np.expm1(meta['kappa'])
    s_of = lambda t: np.log1p(np.asarray(t, float) / tau) / meta['kappa']
    ticks = [t for t in (0, 1, 10, 100, 1000) if t <= meta['tmax'] * 1.001]
    ax.set_xlim(0, 1)
    ax.set_xticks([s_of(t) for t in ticks]); ax.set_xticklabels([str(t) for t in ticks])
    minor = [m * 10 ** e for e in range(0, 3) for m in range(2, 10) if m * 10 ** e <= meta['tmax']]
    ax.set_xticks([s_of(t) for t in minor], minor=True)
    ax.tick_params(which='minor', length=2.5, width=.4, color=INK)
    return s_of


# ---------------------------------------------------------------------------------------------
# Plate II: two dimensions
# ---------------------------------------------------------------------------------------------
def escape_curve(mean, R, r0):
    """Probability outside the square of radius r0, at every stored time."""
    inside = np.array(mean[:, R - r0:R + r0 + 1, R - r0:R + r0 + 1], dtype=np.float64).sum(axis=(1, 2))
    return 1.0 - inside


def free_escape(times, r0):
    x = np.arange(-r0, r0 + 1)
    one = np.array([(jv(x, 2 * t) ** 2).sum() for t in times])
    return 1 - one ** 2


_pre = {}


def plate2_pre():
    if 'p2' not in _pre:
        meta, mean, times = data('d2_s2309')
        R = meta['R']
        _pre['p2'] = dict(esc=escape_curve(mean, R, 10), fesc=free_escape(times, 10))
    return _pre['p2']


def plate2(k, hold=False):
    meta, mean, times = data('d2_s2309'); R = meta['R']
    f = min(k, len(times) - 1); t = times[f]
    pre = plate2_pre()
    fig = new_frame()
    header(fig, 'PLATE II', 'TWO DIMENSIONS', 'σ = 2.309 J')
    half = 96
    ax = px_axes(fig, 134, 124, 836, 836)
    frame_axes(ax, half)
    L = lg(sym2(np.array(mean[f], dtype=np.float64)))
    isolines(ax, L, R)
    free_front(ax, t, half)
    ride_labels(ax, L, R, half)
    text(fig, 134, 1008, 'Isolines of the averaged probability of finding the particle at each site. '
         'Axes: sites from the start.', size=14.5, color=MUTED)
    X = 1066
    clock(fig, X, 150, t)
    legend_decades(fig, X + 330, 150)
    # section through the origin
    text(fig, X, 318, 'SECTION THROUGH THE ORIGIN', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    a2 = px_axes(fig, X + 46, 334, 736, 190); small_axes(a2)
    x = np.arange(-R, R + 1)
    for kk in range(-7, 0):
        a2.axhline(kk, color=ROSE[kk + 8] if kk + 8 < len(ROSE) else ROSE[-1], lw=1.0, zorder=0, alpha=.9)
    fr = lg(free_density(R, t, 1) * jv(0, 2 * t) ** 2)
    a2.plot(x, fr, color=CYAN, lw=.6, alpha=.75)
    a2.plot(x, L[:, R], color=INK, lw=1.1)
    a2.set_xlim(-half, half); a2.set_ylim(-7.6, 0.2)
    a2.set_yticks([-1, -3, -5, -7]); a2.set_yticklabels(['10ˉ¹', '10ˉ³', '10ˉ⁵', '10ˉ⁷'], family='Film Comm')
    a2.set_xticks(np.arange(-96, 97, 32)); a2.set_xticklabels([str(abs(v)) for v in np.arange(-96, 97, 32)])
    # escape from the square of radius ten
    text(fig, X, 578, 'PROBABILITY OUTSIDE THE SQUARE OF RADIUS 10', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    a3 = px_axes(fig, X + 46, 594, 736, 150); small_axes(a3)
    s_of = time_axis(a3, meta)
    s = np.linspace(0, 1, len(times))
    a3.plot(s[:f + 1], pre['fesc'][:f + 1], color=CYAN, lw=1.1)
    a3.plot(s[:f + 1], pre['esc'][:f + 1], color=INK, lw=1.3)
    a3.plot([s[f]], [pre['esc'][f]], 'o', ms=4.5, color=INK)
    a3.axvline(s[f], color=INK, lw=.4, alpha=.6)
    a3.set_ylim(0, 1.04); a3.set_yticks([0, .5, 1]); a3.set_yticklabels(['0', '0.5', '1'])
    if s[f] > .45: a3.text(.012, .86, 'with no disorder', fontsize=14 * 72 / DPI, color=CYAN, family='Film Comm')
    text(fig, X + 46 + 736, 782, 'J t', size=14.5, color=MUTED, ha='right')
    a3.text(min(s[f] + .012, .90), pre['esc'][f] + .06, f'{pre["esc"][f]:.3f}', fontsize=15 * 72 / DPI, color=INK,
            family='Cutive Mono')
    text(fig, X, 232, 'The clock runs evenly at first,\nthen by factors.', size=14.5, color=MUTED, va='top',
         linespacing=1.5)
    # two subsidiary sheets
    for i, (nm, lab, hh) in enumerate((('d2_s1000', 'σ = 1 J', 96), ('d2_s6000', 'σ = 6 J', 96))):
        m2, mean2, t2 = data(nm); R2 = m2['R']
        f2 = min(f, len(t2) - 1)
        ax4 = px_axes(fig, X + 46 + i * 250, 800, 196, 196)
        frame_axes(ax4, hh, major=32, minor=16, labels=False, lw=.8)
        L2 = lg(sym2(np.array(mean2[f2], dtype=np.float64)))
        isolines(ax4, L2, R2, lw=.7, half_decades=False)
        free_front(ax4, t2[f2], hh)
        text(fig, X + 46 + i * 250, 784, lab, size=14.5, color=MUTED, style=T_TEXT)
    text(fig, X + 560, 830, 'The same instant\nat weaker and at\nstronger disorder,\non the same scale.', size=14.5,
         color=MUTED, va='top', linespacing=1.5)
    footer(fig, f'{meta["samples_done"]} potentials on a patch of {2 * R + 1} × {2 * R + 1} sites, and the eight '
           'symmetries of the square. Each sample propagated by a Chebyshev expansion.')
    return fig


# ---------------------------------------------------------------------------------------------
# Plate I: one dimension. Space runs across, time runs up.
# ---------------------------------------------------------------------------------------------
P1 = (('d1_s0500', 'σ = 0.5 J'), ('d1_s1000', 'σ = 1 J'), ('d1_s2309', 'σ = 2.309 J'))


def plate1_pre():
    if 'p1' not in _pre:
        out = []
        for nm, lab in P1:
            meta, mean, times = data(nm)
            m = np.array(mean, dtype=np.float64)
            m = 0.5 * (m + m[:, ::-1])
            out.append((meta, lg(m), times, lab, _p1_chart(meta, lg(m), times)))
        _pre['p1'] = out
    return _pre['p1']


P1_HALF, P1_LO, P1_W, P1_H = 300, -7, 520, 610


def _p1_chart(meta, L, times):
    """The whole space-time chart of one chain, contoured once, as an image of exactly the panel's size.
    A frame of the film shows the part of it below the present time."""
    F = len(times) - 1; R = meta['R']; lev = np.arange(P1_LO, 1)
    fig = plt.figure(figsize=(P1_W / DPI, P1_H / DPI), dpi=DPI); fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.patch.set_alpha(0)
    ax.set_xlim(-P1_HALF, P1_HALF); ax.set_ylim(0, 1)
    s = np.linspace(0, 1, F + 1)
    x = np.arange(-R, R + 1); sel = (x >= -P1_HALF - 2) & (x <= P1_HALF + 2)
    Z = L[:, sel]
    ax.contourf(x[sel], s, Z, levels=list(lev), colors=ROSE[-(len(lev) - 1):])
    ax.contour(x[sel], s, Z, levels=list(lev[:-1] + .5), colors=[INK], linewidths=.3, alpha=.5, linestyles='solid')
    ax.contour(x[sel], s, Z, levels=list(lev[:-1]), colors=[INK], linewidths=.8, alpha=.9, linestyles='solid')
    ax.plot(2 * times, s, color=CYAN, lw=1.3)
    ax.plot(-2 * times, s, color=CYAN, lw=1.3)
    fig.canvas.draw()
    img = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)
    return img


def plate1(k):
    pre = plate1_pre()
    fig = new_frame()
    header(fig, 'PLATE I', 'ONE DIMENSION', 'space runs across, time runs up')
    half = P1_HALF; lo = P1_LO
    lev = np.arange(lo, 1)
    t_now = None
    for i, (meta, L, times, lab, chart) in enumerate(pre):
        F = len(times) - 1; f = max(1, min(k, F)); R = meta['R']
        t_now = times[min(k, F)]
        x0 = 150 + i * 582
        ax = px_axes(fig, x0, 128, 520, 610); small_axes(ax)
        ax.set_xlim(-half, half); ax.set_ylim(0, 1)
        tau = meta['tmax'] / np.expm1(meta['kappa'])
        s_of = lambda t: np.log1p(np.asarray(t, float) / tau) / meta['kappa']
        ticks = [1, 10, 100, 1000]
        ax.set_yticks([s_of(t) for t in ticks]); ax.set_yticklabels([str(t) for t in ticks] if i == 0 else [])
        minor = [m * 10 ** e for e in range(0, 3) for m in range(2, 10)]
        ax.set_yticks([s_of(t) for t in minor], minor=True)
        ax.tick_params(which='minor', length=2.5, width=.4, color=INK)
        ax.set_xticks(np.arange(-300, 301, 100)); ax.set_xticklabels([str(abs(v)) for v in np.arange(-300, 301, 100)])
        for v in np.arange(-300, 301, 100): ax.axvline(v, color=RULE, lw=.4, alpha=.55, zorder=.5)
        for t in ticks: ax.axhline(s_of(t), color=RULE, lw=.4, alpha=.55, zorder=.5)
        s = np.linspace(0, 1, F + 1)
        x = np.arange(-R, R + 1); sel = (x >= -half - 2) & (x <= half + 2)
        r0 = int(round((1 - s[f]) * P1_H))                 # image rows below the present time
        ax.imshow(chart[r0:], extent=[-half, half, 0, 1 - r0 / P1_H], aspect='auto', interpolation='none', zorder=2)
        ax.set_xlim(-half, half); ax.set_ylim(0, 1)
        ax.axhline(s[f], color=INK, lw=.6, zorder=6)
        text(fig, x0 + 260, 118, lab, size=14, ha='center', style=T_SEMI)
        # the section at this instant
        a2 = px_axes(fig, x0, 770, 520, 104); small_axes(a2)
        for kk in range(lo, 0): a2.axhline(kk, color=ROSE[kk + 8], lw=.9, zorder=0)
        a2.plot(x[sel], L[min(k, F)][sel], color=INK, lw=1.0)
        a2.set_xlim(-half, half); a2.set_ylim(lo - .6, .2)
        a2.set_xticks(np.arange(-300, 301, 100)); a2.set_xticklabels([])
        a2.set_yticks([-1, -4, -7]); a2.set_yticklabels(['10ˉ¹', '10ˉ⁴', '10ˉ⁷'] if i == 0 else [], family='Film Comm')
    text(fig, 70, 112, 'TIME, J t', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    text(fig, 70, 782, 'NOW', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    clock(fig, 150, 922, t_now)
    legend_decades(fig, 400, 922, lo=lo, w=38, side=True)
    text(fig, 1010, 916, 'The averaged probability of finding the particle at each site of a chain,\ndrawn as isolines in space and time. With no disorder it would run out\nalong the blue lines. Weak disorder lets it spread before it stops;\nstrong disorder stops it close to where it began.',
         size=13, color=MUTED, va='top', linespacing=1.5)
    m0, m1, m2 = pre[0][0], pre[1][0], pre[2][0]
    footer(fig, f'Chains of {2 * m0["R"] + 1}, {2 * m1["R"] + 1} and {2 * m2["R"] + 1} sites; '
           f'{m0["samples_done"]}, {m1["samples_done"]} and {m2["samples_done"]} potentials, and the reflection.')
    return fig


# ---------------------------------------------------------------------------------------------
# Plate III: three dimensions, as floors.
# ---------------------------------------------------------------------------------------------
P3 = (('d3_s2309', 'σ = 2.309 J'), ('d3_s8000', 'σ = 8 J'))
FLOORS = (0, 8, 16, 24, 32, 40)


def plate3_pre():
    if 'p3' not in _pre:
        out = []
        for nm, lab in P3:
            meta, mean, times = data(nm); R = meta['R']
            F = len(times)
            x = np.arange(-R, R + 1)
            r2 = (x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2).astype(np.float64)
            rms = np.zeros(F); fl = {}
            for f in range(F):
                p = np.array(mean[f], dtype=np.float64)
                rms[f] = np.sqrt((p * r2).sum() / p.sum())
                # floors: slices at height z, averaged over the 48 symmetries of the cube
                for z in FLOORS:
                    if z > R: continue
                    acc = 0
                    for axn in range(3):
                        for sgn in (1, -1):
                            sl = np.take(p, R + sgn * z, axis=axn)
                            acc = acc + sym2(sl)
                    fl[(f, z)] = lg(acc / 6.0)
            out.append((meta, times, lab, rms, fl))
        _pre['p3'] = out
    return _pre['p3']


def plate3(kf):
    """kf: fractional data-frame index (the film plays 200 stored instants over more frames)."""
    pre = plate3_pre()
    fig = new_frame()
    header(fig, 'PLATE III', 'THREE DIMENSIONS', 'horizontal sections at six heights')
    half = 40; lo = -6
    c_, s_, g = 0.80, 0.25, 4.6
    for i, (meta, times, lab, rms, fl) in enumerate(pre):
        R = meta['R']; F = len(times) - 1
        f0 = int(min(np.floor(kf), F)); f1 = min(f0 + 1, F); w = min(kf, F) - f0
        t = times[f0] * (1 - w) + times[f1] * w
        ax = px_axes(fig, 96 + i * 600, 104, 560, 900)
        ax.set_xlim(-2 * half * c_ - 6, 2 * half * c_ + 22); ax.set_aspect('equal')
        ax.set_ylim(-2 * half * s_ - 6, FLOORS[-1] * g + 2 * half * s_ + 6); ax.axis('off')
        for z in FLOORS:
            tr = Affine2D.from_values(c_, s_, -c_, s_, 0, z * g) + ax.transData
            hh = min(half, R)
            ax.add_patch(Polygon([[-half, -half], [half, -half], [half, half], [-half, half]], closed=True, fc=PAPER,
                                 ec=INK, lw=.8, transform=tr, zorder=1 + z, alpha=.9))
            for v in (-20, 0, 20):
                ax.plot([v, v], [-half, half], color=RULE, lw=.4, alpha=.6, transform=tr, zorder=1.1 + z)
                ax.plot([-half, half], [v, v], color=RULE, lw=.4, alpha=.6, transform=tr, zorder=1.1 + z)
            if z <= R and (f0, z) in fl:
                Lz = fl[(f0, z)] * (1 - w) + fl[(f1, z)] * w
                if Lz.max() > lo:
                    xs = np.arange(-R, R + 1); sel = slice(R - hh, R + hh + 1)
                    lev = np.arange(lo, 1)
                    kw = dict(transform=tr)
                    cs = ax.contourf(xs[sel], xs[sel], Lz[sel, sel].T, levels=list(lev), colors=ROSE[-(len(lev) - 1):],
                                     zorder=1.2 + z, **kw)
                    ax.contour(xs[sel], xs[sel], Lz[sel, sel].T, levels=list(lev[:-1] + .5), colors=[INK],
                               linewidths=.3, alpha=.5, linestyles='solid', zorder=1.3 + z, **kw)
                    ax.contour(xs[sel], xs[sel], Lz[sel, sel].T, levels=list(lev[:-1]), colors=[INK], linewidths=.8,
                               alpha=.9, linestyles='solid', zorder=1.4 + z, **kw)
            r = 2 * t
            if r < half and z <= r:
                ax.plot([-r, r, r, -r, -r], [-r, -r, r, r, -r], color=CYAN, lw=1.1, transform=tr, zorder=1.5 + z)
            ax.text(2 * half * c_ + 4, z * g, f'{z}', fontsize=14 * 72 / DPI, color=MUTED, family='Cutive Mono',
                    va='center', ha='left')
        text(fig, 96 + i * 600 + 250, 1006, lab, size=15, ha='center', style=T_SEMI)
    text(fig, 96 + 520, 150, 'HEIGHT', size=13.5, color=MUTED, style=T_LABEL, spacing=2, ha='center')
    X = 1330
    meta, times, lab, rms, fl = pre[0]
    F = len(times) - 1; f0 = int(min(np.floor(kf), F)); f1 = min(f0 + 1, F); w = min(kf, F) - f0
    t = times[f0] * (1 - w) + times[f1] * w
    clock(fig, X, 150, t)
    text(fig, X + 200, 150, 'Each sheet is the lattice plane at one\nheight above the starting site; forty sites\n'
         'to each side. The sheets below it mirror\nthese.', size=14.5, color=MUTED, va='top', linespacing=1.5)
    legend_decades(fig, X, 300, lo=lo, w=44)
    text(fig, X, 470, 'ROOT MEAN SQUARE DISTANCE FROM THE START, IN SITES', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    a3 = px_axes(fig, X + 40, 488, 470, 300); small_axes(a3)
    s_of = time_axis(a3, meta)
    s = np.linspace(0, 1, F + 1); sn = s[f0] * (1 - w) + s[f1] * w
    ymax = max(p[3].max() for p in pre) * 1.08
    for (m_, t_, lab_, rms_, _), ls in zip(pre, ('-', '-')):
        Fi = len(t_) - 1
        si = np.linspace(0, 1, Fi + 1)
        sel = si <= sn + 1e-9
        a3.plot(si[sel], rms_[sel], color=INK, lw=1.3)
        yv = np.interp(sn, si, rms_)
        a3.plot([sn], [yv], 'o', ms=4.5, color=INK)
        yv_all = [np.interp(sn, np.linspace(0, 1, len(q[1])), q[3]) for q in pre]
        apart = abs(yv_all[0] - yv_all[1]) > 0.11 * ymax
        top = yv >= max(yv_all) - 1e-12
        if not apart and not top: continue
        hi = yv > .86 * ymax
        va_ = 'top' if hi else 'bottom'
        a3.text(min(sn + .02, .62), yv + ymax * (-.03 if hi else .03), f'{lab_}:  {yv:.1f}', fontsize=14.5 * 72 / DPI, color=INK,
                family='Film Comm', va=va_)
    a3.plot(s[s <= sn + 1e-9], np.sqrt(6.0) * times[s <= sn + 1e-9], color=CYAN, lw=1.1)
    a3.set_ylim(0, ymax); a3.axvline(sn, color=INK, lw=.4, alpha=.6)
    text(fig, X + 40 + 470, 826, 'J t', size=14.5, color=MUTED, ha='right')
    text(fig, X, 870, 'At the disorder of the other plates the particle is still\nspreading when the run ends. '
         'At a disorder three and a half\ntimes stronger it has moved less than four sites, and still creeps.', size=14.5, color=MUTED, va='top',
         linespacing=1.55)
    ma, mb = pre[0][0], pre[1][0]
    footer(fig, f'Cubes of {2 * ma["R"] + 1}³ and {2 * mb["R"] + 1}³ sites; {ma["samples_done"]} and '
           f'{mb["samples_done"]} potentials, and the 48 symmetries of the cube. Single precision.')
    return fig


# ---------------------------------------------------------------------------------------------
# Overture, one potential, the average
# ---------------------------------------------------------------------------------------------
HALF_O = 64


def potential_dots(ax, alpha=1.0):
    v = np.array(extra('d2_s2309', 'first_potential.npy')) if not STUDY else \
        np.random.default_rng(3).standard_normal((257, 257))
    R = v.shape[0] // 2
    x = np.arange(-HALF_O, HALF_O + 1)
    X, Y = np.meshgrid(x, x, indexing='ij')
    vv = v[R - HALF_O:R + HALF_O + 1, R - HALF_O:R + HALF_O + 1]
    sz = (np.abs(vv) * 2.1) ** 2
    pos = vv > 0
    ax.scatter(X[pos], Y[pos], s=sz[pos], c=MUTED, lw=0, alpha=.75 * alpha, zorder=1)
    ax.scatter(X[~pos], Y[~pos], s=sz[~pos], facecolors='none', edgecolors=MUTED, lw=.45, alpha=.75 * alpha, zorder=1)


def para(fig, x, y, s, size=17, color=INK, **kw):
    return text(fig, x, y, s, size=size, color=color, va='top', linespacing=1.6, **kw)


def overture(k):
    fig = new_frame()
    header(fig, 'THE DISORDER-AVERAGED CHANNEL', '', 'H = −J·A + σ·diag(v)')
    ax = px_axes(fig, 122, 128, 836, 836); frame_axes(ax, HALF_O)
    a = min(1.0, k / 36.0)
    potential_dots(ax, alpha=a)
    if k > 60:
        ax.scatter([0], [0], s=90, c=ROSE_INK, zorder=5, lw=0, alpha=min(1, (k - 60) / 12))
    X = 1066
    text(fig, X, 190, 'A PARTICLE IN A', size=30, style=T_TITLE, spacing=4)
    text(fig, X, 240, 'RANDOM POTENTIAL', size=30, style=T_TITLE, spacing=4)
    para(fig, X, 290, 'averaged over the potential,\nin one, two and three dimensions', size=19, color=MUTED)
    if k > 24:
        para(fig, X, 470, 'The lattice. At every site the potential\nis an independent Gaussian number.', size=17)
        a2 = px_axes(fig, X, 572, 600, 44); a2.axis('off'); a2.set_xlim(0, 600); a2.set_ylim(0, 44)
        for j, vv in enumerate((0.5, 1.0, 2.0)):
            a2.scatter([8 + j * 20], [22], s=(vv * 2.1) ** 2 * 2.2, c=MUTED, lw=0)
            a2.scatter([198 + j * 20], [22], s=(vv * 2.1) ** 2 * 2.2, facecolors='none', edgecolors=MUTED, lw=.6)
        text(fig, X + 66, 599, 'above zero', size=13, color=MUTED)
        text(fig, X + 256, 599, 'below zero', size=13, color=MUTED)
        text(fig, X + 380, 599, 'the size is its magnitude', size=13, color=MUTED)
    if k > 60:
        para(fig, X, 660, 'The particle starts on one site and hops\nto neighbouring sites.', size=17)
        a3 = px_axes(fig, X, 742, 30, 30); a3.axis('off'); a3.scatter([0], [0], s=90, c=ROSE_INK, lw=0)
    footer(fig, 'The potential shown is the first of the sampled ones.', '')
    return fig


def one_potential(k):
    meta, mean, times = data('d2_s2309'); R = meta['R']
    fs = meta.get('snap_frame') or int(np.argmin(abs(times - 64)))
    f = min(k, fs); t = times[f]
    fig = new_frame()
    header(fig, 'ONE POTENTIAL', '', 'σ = 2.309 J')
    ax = px_axes(fig, 122, 128, 836, 836); frame_axes(ax, HALF_O)
    potential_dots(ax, alpha=.45)
    p = np.array(extra('d2_s2309', 'first_sample.npy')[f], dtype=np.float64) if not STUDY else np.array(mean[f], dtype=np.float64)
    isolines(ax, lg(p), R, wash=GREEN, ink=GREEN_INK, alpha=.92)
    free_front(ax, t, HALF_O)
    X = 1066
    clock(fig, X, 150, t)
    legend_decades(fig, X + 330, 150, wash=GREEN)
    text(fig, 958, 1008, 'SITES FROM THE START', size=13.5, color=MUTED, style=T_LABEL, spacing=2, ha='right')
    para(fig, X, 330, 'In one potential the particle spreads\nalong the valleys it happens to find,\nmore and more slowly.', size=17)
    para(fig, X, 470, 'The lines join sites where the probability\nof finding it is the same: one line for each\n'
         'factor of ten.', size=17, color=MUTED)
    footer(fig, f'One potential on a patch of {2 * R + 1} × {2 * R + 1} sites; the inner {2 * HALF_O + 1} × {2 * HALF_O + 1} shown.', '')
    return fig


def n_schedule(k, nmax, n_frames=168):
    return int(min(nmax, max(1, round(np.exp(np.log(nmax) * min(1.0, k / n_frames) ** 1.15)))))


def averaging(k):
    meta, mean, times = data('d2_s2309'); R = meta['R']
    fs = meta.get('snap_frame') or int(np.argmin(abs(times - 64)))
    t = times[fs]
    fig = new_frame()
    header(fig, 'THE AVERAGE', 'ONE POTENTIAL, AND THE AVERAGE OVER MANY', 'σ = 2.309 J')
    if STUDY:
        snaps = np.array(mean[fs])[None]
    else:
        snaps = extra('d2_s2309', 'snaps.npy')
    N = n_schedule(k, snaps.shape[0])
    axl = px_axes(fig, 110, 150, 780, 780); frame_axes(axl, HALF_O)
    isolines(axl, lg(np.array(snaps[0], dtype=np.float64)), R, wash=GREEN, ink=GREEN_INK)
    axr = px_axes(fig, 1030, 150, 780, 780); frame_axes(axr, HALF_O)
    avg = np.array(snaps[:N], dtype=np.float64).mean(axis=0)
    isolines(axr, lg(avg), R)
    text(fig, 110, 126, 'one potential', size=15, color=GREEN_INK, style=T_SEMI)
    text(fig, 1030, 126, 'the average over', size=15, color=ROSE_INK, style=T_SEMI)
    text(fig, 1030 + 168, 127, f'{N:d}', size=19, color=ROSE_INK, style=T_NUM)
    text(fig, 1030 + 168 + 14 * len(str(N)) + 10, 126, 'potentials' if N > 1 else 'potential', size=15, color=ROSE_INK, style=T_SEMI)
    text(fig, 110, 978, f'The same instant in both, J t = {clock_str(t)}. Averaging over the potential turns the evolution of '
         'one particle into a map of states: a quantum channel.', size=14.5, color=MUTED)
    footer(fig, 'No symmetry is used in this shot: the right-hand sheet is the plain mean of the first N samples.', '')
    return fig


# ---------------------------------------------------------------------------------------------
# Finale: the same disorder in one, two and three dimensions
# ---------------------------------------------------------------------------------------------
def finale_pre():
    if 'fin' not in _pre:
        out = []
        for nm, dim in (('d1_s2309', 1), ('d2_s2309', 2), ('d3_s2309', 3)):
            meta, mean, times = data(nm); R = meta['R']; x = np.arange(-R, R + 1)
            if nm.startswith('d3') and 'p3' in _pre:
                rms = _pre['p3'][0][3]
            else:
                rms = np.zeros(len(times))
                for f in range(len(times)):
                    p = np.array(mean[f], dtype=np.float64)
                    if dim == 1: r2 = (p * x ** 2).sum()
                    elif dim == 2: r2 = (p * (x[:, None] ** 2 + x[None, :] ** 2)).sum()
                    else: r2 = (p * (x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2)).sum()
                    rms[f] = np.sqrt(r2 / p.sum())
            out.append((times, rms, dim))
        _pre['fin'] = out
    return _pre['fin']


def finale(k):
    pre = finale_pre()
    fig = new_frame()
    header(fig, 'THE SAME DISORDER', 'ONE, TWO AND THREE DIMENSIONS', 'σ = 2.309 J')
    ax = px_axes(fig, 150, 170, 1060, 700); small_axes(ax, size=13)
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(0.3, 1000); ax.set_ylim(0.5, 300)
    prog = min(1.0, k / 132.0)
    tcut = 0.3 * (1000 / 0.3) ** prog
    names = {1: 'one dimension', 2: 'two dimensions', 3: 'three dimensions'}
    tt = np.geomspace(0.3, 1000, 200)
    for dim in (1, 2, 3):
        sel = tt <= tcut
        ax.plot(tt[sel], np.sqrt(2.0 * dim) * tt[sel], color=CYAN, lw=.9, alpha=.8)
    for times, rms, dim in pre:
        sel = (times <= tcut) & (times > 0)
        if sel.sum() < 2: continue
        ax.plot(times[sel], rms[sel], color=INK, lw=1.6)
        ax.plot([times[sel][-1]], [rms[sel][-1]], 'o', ms=5, color=INK)
        ax.text(times[sel][-1] * 1.12, rms[sel][-1], f'{names[dim]}   {rms[sel][-1]:.1f}', fontsize=15 * 72 / DPI,
                color=INK, family='Film Comm', va='center', clip_on=False)
    for v in (1, 10, 100): ax.axhline(v, color=RULE, lw=.4, alpha=.6, zorder=0)
    for v in (1, 10, 100): ax.axvline(v, color=RULE, lw=.4, alpha=.6, zorder=0)
    ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(['1', '10', '100', '1000'])
    ax.set_yticks([1, 10, 100]); ax.set_yticklabels(['1', '10', '100'])
    text(fig, 190, 150, 'DISTANCE FROM THE START, ROOT MEAN SQUARE, IN SITES', size=14.5, color=MUTED, style=T_LABEL, spacing=2)
    text(fig, 1250, 922, 'TIME · UNITS OF 1/J', size=14.5, color=MUTED, style=T_LABEL, spacing=2, ha='right')
    if k > 150:
        para(fig, 1490, 250, 'One dimension: the\ndistance stops\nat 2.5 sites.', size=17)
        para(fig, 1490, 370, 'Two dimensions:\nstill creeping\nat J t = 1000.', size=17)
        para(fig, 1490, 490, 'Three dimensions:\nnot stopped when the\nrun ends, at J t = 150.', size=17)
        para(fig, 1490, 640, 'Blue: with no disorder.', size=14, color=MUTED)
    if k > 176:
        para(fig, 190, 956, 'Every mark in this film is computed from sampled potentials on finite patches. '
             'It shows what the samples did; it proves nothing.\nThe plates follow the isoline charts of '
             "Berghaus' Physikalischer Atlas (Gotha, Justus Perthes).", size=15, color=MUTED)
    footer(fig, 'The disorder-averaged channel on the square lattice · film/ in the project repository', 'SAMPLED · NOT A THEOREM')
    return fig


SHOTS = {}


def shot(name, n):
    def deco(fn):
        SHOTS[name] = (fn, n)
        return fn
    return deco


@shot('overture', 132)
def _overture(k): return overture(k)


@shot('one', 196 + 30)
def _one(k): return one_potential(k)


@shot('avg', 168 + 60)
def _avg(k): return averaging(k)


@shot('plate1', 320 + 60)
def _plate1(k): return plate1(min(k, 320))


@shot('plate2', 320 + 72)
def _plate2(k): return plate2(min(k, 320))


@shot('plate3', 300 + 72)
def _plate3(k): return plate3(min(k, 300) * 200.0 / 300.0)


@shot('finale', 336)
def _finale(k): return finale(k)


def render(name, k, out):
    fn, n = SHOTS[name]
    fig = fn(k)
    fig.savefig(out, dpi=DPI, facecolor=PAPER)
    plt.close(fig)


def _job(a):
    name, k, out = a
    if not os.path.exists(out):
        render(name, k, out)
    return k


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'list':
        for nme, (fn, n) in SHOTS.items(): print(nme, n, f'{n / FPS:.1f} s')
    elif cmd == 'still':
        nme, k = sys.argv[2], int(sys.argv[3])
        out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(HERE, 'study', f'{nme}_{k:04d}.png')
        render(nme, k, out); print(out)
    elif cmd == 'frames':
        from multiprocessing import Pool
        nme = sys.argv[2]; nw = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        d = os.path.join(HERE, 'frames', nme); os.makedirs(d, exist_ok=True)
        jobs = [(nme, k, os.path.join(d, f'{k:05d}.png')) for k in range(SHOTS[nme][1])]
        with Pool(nw) as p:
            for i, _ in enumerate(p.imap_unordered(_job, jobs, chunksize=4)):
                if i % 50 == 0: print(nme, i, '/', len(jobs), flush=True)
