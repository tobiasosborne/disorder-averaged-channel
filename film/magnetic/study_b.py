"""Study B: the bubble-chamber photograph and its reading. One track per potential: the centre of the packet,
a bubble at every frame time. After the Berkeley hydrogen bubble-chamber plates of 1959 and the line
drawings printed beside them. SAMPLED data."""
import sys
import numpy as np
import matplotlib.pyplot as plt
import mag
from mag import F_SERIF, F_BOLD, F_ITAL, F_MONO

BLACK = '#0B0B0C'; WHITE = '#F4F2EC'; PAPER = '#F4F2EC'; INK = '#141414'; GREY = '#8A8A86'
F_CAPS = dict(family='Film Jost')
W, H, DPI = 2400, 1350, 150
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Old Standard TT', 'mathtext.it': 'Old Standard TT:italic',
                     'mathtext.bf': 'Old Standard TT:bold'})


def plate(name='hall', out='study/B_chamber.png', crop=(-50, 46, -18, 30)):
    r = mag.Run(name); c = np.load(r.dir + '/centroids.npy')          # potentials, frames, 2
    n, nf, _ = c.shape; xa, xb, ya, yb = crop
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); fig.patch.set_facecolor(PAPER)
    pw = 1190; ph = pw * (yb - ya) / (xb - xa); top = 250
    # --- the photograph
    ax = fig.add_axes([70 / W, 1 - (top + ph) / H, pw / W, ph / H]); ax.set_facecolor(BLACK)
    rng = np.random.default_rng(3)
    for i in range(n):
        ax.scatter(c[i, :, 0], c[i, :, 1], s=0.9, color=WHITE, linewidth=0, alpha=0.9, zorder=3)
    for gx in range(-200, 201, 20):
        for gy in range(-200, 201, 20):
            if xa < gx < xb and ya < gy < yb:
                ax.plot([gx - 1.1, gx + 1.1], [gy, gy], color=WHITE, lw=0.9, zorder=4); ax.plot([gx, gx], [gy - 1.1, gy + 1.1], color=WHITE, lw=0.9, zorder=4)
    ax.set_xlim(xa, xb); ax.set_ylim(ya, yb); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(xa + 1.5, ya + 1.5, 'PLATE %s-%d   %d TRACKS   %d BUBBLES EACH   STEP %.2f / J' % (name.upper(), r.meta['seed0'] % 10000, n, nf, r.t[1] - r.t[0]),
            color=WHITE, fontsize=9.5 * 72 / DPI, alpha=0.85, **F_MONO)
    # --- the reading
    bx = fig.add_axes([(70 + pw + 60) / W, 1 - (top + ph) / H, (W - 70 - pw - 60 - 70) / W, ph / H]); bx.set_facecolor(PAPER)
    m = c.mean(0); q1 = np.quantile(c, 0.25, axis=0); q3 = np.quantile(c, 0.75, axis=0)
    bx.plot(m[:, 0], m[:, 1], color=INK, lw=3.0, solid_capstyle='round', zorder=4)
    v = r.force / abs(r.phi) if r.phi else 0.0
    sgn = np.sign(m[-1, 0] - m[0, 0]) or 1.0
    bx.plot([m[0, 0], m[0, 0] + sgn * v * r.t[-1]], [m[0, 1], m[0, 1]], color=INK, lw=1.6, dashes=(7, 4), zorder=3)
    # three tracks drawn alone: the one that went farthest, the median one, the one that stayed
    order = np.argsort(c[:, -1, 0] * sgn); pick = [order[-1], order[n // 2], order[0]]
    for j, i in enumerate(pick):
        bx.plot(c[i, :, 0], c[i, :, 1], color=INK, lw=1.15, zorder=3)
    bx.scatter([m[0, 0]], [m[0, 1]], s=30, color=INK, zorder=5)
    def lab(x, y, s, **kw):
        bx.text(x, y, s, fontsize=12.5 * 72 / DPI, color=INK, ha=kw.pop('ha', 'left'), va=kw.pop('va', 'center'), linespacing=1.25, **F_CAPS, **kw)
    def lead(x0, y0, x1, y1, s):
        bx.plot([x0, x1], [y0, y1], color=INK, lw=0.6, zorder=2)
        lab(x1, y1 + (1.6 if y1 > y0 else -1.6), s, ha='center', va='bottom' if y1 > y0 else 'top')
    lab(m[0, 0] - 1.5, m[0, 1] - 3.5, '(1)  LAUNCH', ha='center')
    lead(m[-1, 0], m[-1, 1], m[-1, 0] + 4, m[-1, 1] - 9, '(2)  MEAN OF %d' % n)
    lead(m[0, 0] + sgn * v * r.t[-1] * 0.6, m[0, 1], m[0, 0] + sgn * v * r.t[-1] * 0.6, m[0, 1] - 8, '(3)  NO DISORDER\n(NOT SEEN)')
    for j, (i, s_) in enumerate(zip(pick, ('(4)  FARTHEST', '(5)  MEDIAN', '(6)  HELD'))):
        dx, dy = ((-6, 9), (-14, 13), (-4, 12))[j]
        lead(c[i, -1, 0], c[i, -1, 1], c[i, -1, 0] + dx, c[i, -1, 1] + dy, s_)
    ang = np.degrees(np.arctan2(m[-1, 1] - m[0, 1], abs(m[-1, 0] - m[0, 0])))
    lab(xa + 9, yb - 5, 'THE MEAN TRACK CLIMBS %.1f\u00b0 TOWARDS THE FORCE' % ang)
    # force and field
    fx, fy = xa + 3, ya + 2
    bx.annotate('', xy=(fx, fy + 12), xytext=(fx, fy), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=16))
    lab(fx + 2, fy + 6, 'FORCE')
    bx.scatter([fx + 22], [fy + 6], s=260, facecolor=PAPER, edgecolor=INK, linewidth=1.6); bx.scatter([fx + 22], [fy + 6], s=14, color=INK)
    lab(fx + 26, fy + 6, 'FIELD')
    bx.set_xlim(xa, xb); bx.set_ylim(ya, yb); bx.set_aspect('equal'); bx.axis('off')
    # --- words
    fig.text(70 / W, 1 - 110 / H, 'One hundred and ninety-two potentials, one plate' if n == 192 else '%d potentials, one plate' % n, fontsize=42 * 72 / DPI, color=INK, **F_SERIF)
    fig.text(70 / W, 1 - 168 / H, 'Each track is the centre of the same packet of the lowest Landau level in a different potential. The force points up the plate; the tracks go across it.',
             fontsize=17.5 * 72 / DPI, color=INK, **F_ITAL)
    yb_ = top + ph + 70
    fig.text(70 / W, 1 - yb_ / H, 'The photograph.  A bubble marks the centre of the packet at each of %d times, equally spaced: where bubbles crowd, the packet is slow or held.\nCrosses stand every twenty sites.' % nf,
             fontsize=13.5 * 72 / DPI, color=INK, va='top', linespacing=1.4, **F_SERIF)
    fig.text((70 + pw + 60) / W, 1 - yb_ / H, 'The reading.  Mean track; the drift $F/\\varphi$ = %.3f sites per unit time\nof the same packet with no disorder; three tracks drawn alone.' % v,
             fontsize=13.5 * 72 / DPI, color=INK, va='top', linespacing=1.4, **F_SERIF)
    mt = r.meta
    fig.text(70 / W, 1 - (H - 46) / H, 'SAMPLED, NOT A THEOREM.  flux 1/%d per plaquette  ·  disorder %.1f J  ·  force %.2f J per site  ·  open patch %d × %d  ·  time 0 to %d / J' %
             (round(1 / abs(mt['alpha'])), mt['sigma'], mt['force'], r.L, r.L, round(r.t[-1])), fontsize=11.5 * 72 / DPI, color='#55504A', **F_MONO)
    fig.savefig(out, dpi=DPI, facecolor=PAPER); plt.close(fig); print(out)


if __name__ == '__main__':
    plate(*sys.argv[1:2])
