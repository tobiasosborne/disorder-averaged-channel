import numpy as np, sys
from chart import *
meta, mean = load('d2_study'); times = np.array(meta['times']); R = meta['R']
print('frames', len(times), 'samples', meta['samples_done'])
for tag, f in (('a', int(np.argmin(abs(times-3.0)))), ('b', int(np.argmin(abs(times-40)))), ('c', len(times)-1)):
    p = sym2(np.array(mean[f], dtype=np.float64)); L = lg(p)
    fig = new_frame()
    ax = px_axes(fig, 130, 120, 860, 860)
    half = 80
    frame_axes(ax, half)
    isolines(ax, L, R)
    t = times[f]
    if 2*t < half + 1:
        ax.plot([-2*t, 2*t, 2*t, -2*t, -2*t], [-2*t, -2*t, 2*t, 2*t, -2*t], color=CYAN, lw=1.2)
    text(fig, 130, 84, 'ISOLINES OF THE AVERAGED PROBABILITY', size=22, style=T_TITLE, spacing=2)
    text(fig, 990, 84, 'Plate II · two dimensions', size=15, ha='right', color=MUTED, style=T_LABEL)
    text(fig, 1080, 200, f'J t = {t:7.2f}', size=34, style=T_NUM)
    # section
    ax2 = px_axes(fig, 1080, 300, 700, 260)
    ax2.set_facecolor(PAPER)
    x = np.arange(-R, R+1)
    ax2.plot(x, L[:, R], color=INK, lw=1.0)
    ax2.set_xlim(-half, half); ax2.set_ylim(-9, 0.3)
    for k in range(-7, 0): ax2.axhline(k, color=ROSE[k+7], lw=1.2, zorder=0)
    for s in ax2.spines.values(): s.set_linewidth(.8)
    fig.savefig(f'study/study2d_{tag}.png', dpi=DPI, facecolor=PAPER)
    print(tag, t, 'p0', p[R, R], 'r(1e-6)', [int(np.argmax(p[R:, R] < 10.0**k)) for k in (-2,-4,-6,-7)])
