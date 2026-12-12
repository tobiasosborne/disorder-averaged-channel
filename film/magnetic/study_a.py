"""Study A: the synoptic weather chart. Isobars are lines of equal energy of a lowest-Landau-level packet in
one potential; stations carry the probability current as wind barbs. SAMPLED data, one potential or the mean."""
import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.colors import ListedColormap
from matplotlib.colors import BoundaryNorm
from scipy.ndimage import zoom, gaussian_filter
import mag
from mag import F_SERIF, F_BOLD, F_ITAL, F_FAT, F_MONO

PAPER = '#EDF1EE'; INK = '#161514'; BROWN = '#A8644A'; BROWN_L = '#C9A08C'
GREEN = ['#DDE9D6', '#C6DDBD', '#A9CDA1', '#88BA85', '#63A46A', '#3E8B50']     # one potential alone: probability, per decade
ROSE = ['#F3DEDD', '#EFC6CB', '#E9A9B7', '#E0859F', '#D25E86', '#B9366A']      # mean over the potentials
CYAN = '#1F8FB8'                                                                # the same launch with no disorder
W, H, DPI = 2400, 1350, 150
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Old Standard TT', 'mathtext.it': 'Old Standard TT:italic',
                     'mathtext.bf': 'Old Standard TT:bold'})


def fine(r, Z, f=6):
    """A smooth field on a grid f times finer (cubic interpolation), for drawing its level lines."""
    n = (r.L - 1) * f + 1; x = np.linspace(-r.R, r.R, n)
    X, Y = np.meshgrid(x, x, indexing='ij')
    return X, Y, zoom(Z, n / r.L, order=3, mode='nearest', grid_mode=False)


def px(fig, x, y, w, h, **kw):
    return fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H], **kw)


def txt(fig, x, y, s, size, style=F_SERIF, color=INK, **kw):
    return fig.text(x / W, 1 - y / H, s, fontsize=size * 72 / DPI, color=color, **style, **kw)


def barbs(ax, X, Y, sx, sy, floor, step=3, color=INK, length=5.2, lw=0.55, rho=None):
    """Wind barbs at every `step`-th site whose current exceeds `floor`: the shaft points to where the
    current comes from; one full feather per decade of current above the floor, a half feather per half decade."""
    sl = (slice(step // 2, None, step), slice(step // 2, None, step))
    x, y, u, v = X[sl].ravel(), Y[sl].ravel(), sx[sl].ravel(), sy[sl].ravel()
    m = np.hypot(u, v); keep = m > floor
    x, y, u, v, m = x[keep], y[keep], u[keep], v[keep], m[keep]
    n = np.floor(2 * np.log10(m / floor)) + 1            # half-decades above the floor, >= 1
    code = 5.0 * n + 0.1
    ax.barbs(x, y, u / m * code, v / m * code, length=length, linewidth=lw, color=color, pivot='tip',
             sizes=dict(emptybarb=0.0, spacing=0.17, height=0.42, width=0.25),
             barb_increments=dict(half=5, full=10, flag=1e9), zorder=6)
    ax.scatter(x, y, s=5.5, facecolor=PAPER, edgecolor=color, linewidth=0.5, zorder=7)
    if rho is not None:
        p = rho[sl].ravel()[keep]; (xa, xb), (ya, yb) = ax.get_xlim(), ax.get_ylim()
        for a, b, q in zip(x, y, p):
            if q > 1e-5 and xa + 1 < a < xb - 1 and ya + 1 < b < yb - 1:
                ax.text(a + 0.42, b - 0.38, ('%.1f' % np.log10(q)).replace('-', '\u2212'), fontsize=7.6 * 72 / DPI, color=color,
                        ha='left', va='top', zorder=7, **F_MONO)
    return len(x)


def chart(fig, box, r, k, one=True, crop=None, levels=None, wash=None, floor=None, step=3, track=True, label_every=60, numerals=True, lo=-6):
    x0, y0, w, h = box
    ax = px(fig, x0, y0, w, h); ax.set_facecolor(PAPER)
    xa, xb, ya, yb = crop
    rho, sx, sy = r.fields(k, one=one)
    # base map, in brown: the lattice (a dot per site), the graticule every ten sites
    gx, gy = np.meshgrid(np.arange(xa, xb + 1), np.arange(ya, yb + 1))
    ax.scatter(gx.ravel(), gy.ravel(), s=0.9, color=BROWN, linewidth=0, zorder=3)
    for g in range(-200, 201, 10):
        if xa <= g <= xb: ax.plot([g, g], [ya, yb], color=BROWN, lw=0.7, zorder=3)
        if ya <= g <= yb: ax.plot([xa, xb], [g, g], color=BROWN, lw=0.7, zorder=3)
    # probability, as a stepped wash: one square per site, one tone per decade
    cm = ListedColormap([PAPER] + list(wash)); cm.set_under(PAPER); cm.set_over(wash[-1])
    ax.imshow(np.log10(np.maximum(rho, 1e-30)).T, origin='lower', extent=(-r.R - .5, r.R + .5, -r.R - .5, r.R + .5), cmap=cm,
              norm=BoundaryNorm(np.arange(lo - 1, lo + len(wash) + 1), cm.N), interpolation='nearest', zorder=2)
    if one:
        U = r.landscape() * 100.0                      # hundredths of J
        cs = ax.contour(*fine(r, U), levels=levels, colors=INK, linewidths=0.95, linestyles='solid', zorder=4)
        lab = ax.clabel(cs, levels=cs.levels[::2], fmt=lambda v: ('%d' % round(v)).replace('-', '−'), fontsize=15 * 72 / DPI,
                        inline=True, inline_spacing=6)
        for t in lab:
            t.set(**F_FAT); t.set_color(INK)
        mx, mn = mag.extrema(U, size=13)
        for pts, s in ((mx, 'H'), (mn, 'L')):
            for i, j in pts:
                X_, Y_ = i - r.R, j - r.R
                if xa + 2 < X_ < xb - 2 and ya + 2 < Y_ < yb - 2:
                    t = ax.text(X_, Y_, s, fontsize=21 * 72 / DPI, ha='center', va='center', color=PAPER, zorder=5, **F_BOLD)
                    t.set_path_effects([pe.withStroke(linewidth=1.5, foreground=INK)])
    else:
        cs = ax.contour(*fine(r, gaussian_filter(np.log10(np.maximum(rho, 1e-30)), 0.8)), levels=np.arange(-6, 0), colors=INK, linewidths=0.95,
                        linestyles='solid', zorder=4)
        lab = ax.clabel(cs, fmt=lambda v: r'$\mathbf{10^{%d}}$' % v, fontsize=13 * 72 / DPI, inline=True, inline_spacing=5)
        for t in lab:
            t.set(**F_BOLD); t.set_color(INK)
    if track:
        cx, cy = r.centroid(one=one)
        ax.plot(cx[:k + 1], cy[:k + 1], color=INK, lw=1.6, zorder=8, solid_capstyle='round')
        for q in range(0, k + 1, label_every):
            ax.scatter([cx[q]], [cy[q]], s=46, facecolor=PAPER, edgecolor=INK, linewidth=1.3, zorder=9)
            t = ax.text(cx[q], cy[q] + 2.3, '%d' % round(r.t[q]), fontsize=11.5 * 72 / DPI, ha='center', va='bottom', zorder=9, color=INK, **F_ITAL)
            t.set_path_effects([pe.withStroke(linewidth=2.2, foreground=PAPER)])
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.set_aspect('equal')
    nb = barbs(ax, r.X, r.Y, sx, sy, floor, step=step, rho=rho if numerals else None)
    ax.set_xticks(range(-200, 201, 10)); ax.set_yticks(range(-200, 201, 10)); ax.set_xlim(xa, xb); ax.set_ylim(ya, yb)
    ax.tick_params(length=0, labelsize=13 * 72 / DPI, labelcolor=BROWN, pad=5)
    for l in ax.get_xticklabels() + ax.get_yticklabels(): l.set(**F_MONO)
    for s in ax.spines.values(): s.set_color(INK); s.set_linewidth(1.3)
    return ax, nb


def key(fig, x, y, floor, one=True, wash=None, lo=-6):
    """How to read the chart."""
    txt(fig, x, y, 'How to read', 17, F_BOLD)
    ax = px(fig, x, y + 18, 420, 330); ax.set_xlim(0, 42); ax.set_ylim(33, 0); ax.axis('off')
    yy = 3.5
    for n, lab in ((1, 'half a decade'), (2, 'one decade'), (5, 'two and a half'), (8, 'four decades')):
        ax.barbs([4.5], [yy], [-(5.0 * n + 0.1)], [0], length=5.2, linewidth=0.6, color=INK, pivot='tip',
                 sizes=dict(emptybarb=0.0, spacing=0.17, height=0.42, width=0.25), barb_increments=dict(half=5, full=10, flag=1e9))
        ax.scatter([4.5], [yy], s=5.5, facecolor=PAPER, edgecolor=INK, linewidth=0.5, zorder=4)
        ax.text(9.5, yy, lab, va='center', fontsize=12 * 72 / DPI, color=INK, **F_SERIF); yy += 3.1
    ax.text(0, yy + 0.3, 'Probability current at a site. It flows from the\nfeathered end to the circle; feathers count decades\nabove $10^{%d}$ per unit time. The small figure is the\nlogarithm of the probability there.' % round(np.log10(floor)),
            va='top', fontsize=11.5 * 72 / DPI, color=INK, linespacing=1.25, **F_SERIF)
    yy += 10.2
    for i, c in enumerate(wash):
        ax.add_patch(plt.Rectangle((i * 3.4, yy), 3.4, 1.7, facecolor=c, edgecolor='none'))
    ax.text(0, yy + 2.3, '$10^{%d}$' % lo, va='top', fontsize=11 * 72 / DPI, **F_SERIF); ax.text(3.4 * len(wash), yy + 2.3, '1', va='top', ha='right', fontsize=11 * 72 / DPI, **F_SERIF)
    ax.text(22.2, yy + 0.85, 'probability at a site,\none tone per decade', va='center', fontsize=11.5 * 72 / DPI, linespacing=1.2, **F_SERIF)
    yy += 6.4
    if one:
        ax.plot([0, 6], [yy, yy], color=INK, lw=0.95); ax.text(3, yy, ' 20 ', ha='center', va='center', fontsize=13 * 72 / DPI, backgroundcolor=PAPER, **F_FAT)
        ax.text(8, yy, 'isobar: the energy of the packet at that\nplace, in hundredths of J', va='center', fontsize=11.5 * 72 / DPI, linespacing=1.2, **F_SERIF)
    else:
        ax.plot([0, 6], [yy, yy], color=INK, lw=0.95)
        ax.text(8, yy, 'line of equal probability, one per decade', va='center', fontsize=11.5 * 72 / DPI, **F_SERIF)


def plate_hall(k=None, out='study/A_hall.png'):
    r = mag.Run('hall'); ks = (60, 210) if k is None else (60, k)
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
    crop = (-62, 46, -15, 15)
    cw = 1740; ch = cw * (crop[3] - crop[2]) / (crop[1] - crop[0])
    floor = 1e-5; lo = -5; nb = 0; G5 = GREEN[1:]
    for n, k in enumerate(ks):
        y0 = 205 + n * (ch + 58)
        ax, m = chart(fig, (80, y0, cw, ch), r, k, one=True, crop=crop, levels=np.arange(-200, 201, 10), wash=G5, floor=floor, lo=lo); nb += m
        if n == 0: ax.set_xticklabels([])
        txt(fig, 80 + cw, y0 - 14, 'time %d / J' % round(r.t[k]), 22, F_BOLD, ha='right')
        txt(fig, 80, y0 - 14, ('Chart I a.' if n == 0 else 'Chart I b.  The same potential, later.'), 16, F_ITAL)
    txt(fig, 80, 92, 'The weather of a charged particle', 44, F_SERIF)
    txt(fig, 80, 142, 'One potential.  A packet of the lowest Landau level, pushed by a uniform force, does not fall: it drifts along the isobars.', 19, F_ITAL)
    x = 80 + cw + 50
    key(fig, x, 205, floor, one=True, wash=G5, lo=lo)
    txt(fig, x, 640, 'The force points up the chart; the\nparticle goes across it, to the right:\nthe Hall drift, speed $F/\\varphi$ = %.3f sites\nper unit time with no disorder.\n\nIn a field the packet cannot roll\ndownhill. It keeps the high ground\non one hand, as the wind keeps\nlow pressure on its left. Closed\nisobars round an H or an L hold\nwhat enters them.' % (r.force / abs(r.phi)), 13.2, F_SERIF, va='top', linespacing=1.32)
    txt(fig, x, 1010, 'Track of the centre of the packet,\nmarked every %d units of time.' % round(r.t[60] - r.t[0]), 12.5, F_ITAL, va='top', linespacing=1.3)
    m = r.meta
    txt(fig, 80, H - 62, 'SAMPLED, NOT A THEOREM.  one potential of %d  \u00b7  flux 1/%d per plaquette  \u00b7  disorder %.1f J  \u00b7  force %.2f J per site  \u00b7  open patch %d \u00d7 %d  \u00b7  %d stations' %
        (m['samples'], round(1 / abs(m['alpha'])), m['sigma'], m['force'], r.L, r.L, nb), 11.5, F_MONO)
    txt(fig, 80, H - 34, 'Isobar: the potential smoothed over the packet, less the work of the force.  After the U.S. Weather Bureau surface analyses of 1940.', 11.5, F_MONO, color='#55504A')
    fig.savefig(out, dpi=DPI, facecolor=PAPER); plt.close(fig); print(out)


def plate_site(k=None, out='study/A_site.png'):
    r = mag.Run('site'); k = len(r.t) - 1 if k is None else k
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
    crop = (-34, 34, -34, 34); cw = 1090
    floor = 1e-7
    ax, nb = chart(fig, (80, 190, cw, cw), r, k, one=False, crop=crop, wash=ROSE, floor=floor, step=2, track=False)
    txt(fig, 80, 92, 'The weather of a charged particle', 44, F_SERIF)
    txt(fig, 80, 142, 'Chart II.  The mean over %d potentials of a launch from one site.  The probability has stopped spreading; the current still goes round.' % r.meta['samples'], 19, F_ITAL)
    x = 80 + cw + 60
    txt(fig, x, 232, 'time %d / J' % round(r.t[k]), 30, F_BOLD)
    key(fig, x, 290, floor, one=False, wash=ROSE)
    fig.savefig(out, dpi=DPI, facecolor=PAPER); plt.close(fig); print(out)


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'hall'
    {'hall': plate_hall, 'site': plate_site}[which](*([int(sys.argv[2])] if len(sys.argv) > 2 else []))
