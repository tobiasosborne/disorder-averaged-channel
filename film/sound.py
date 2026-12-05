#!/usr/bin/env python3
"""The film's sound, computed from the same arrays as the picture.

One rule for the whole film. For a probability distribution p on the lattice let L_j be the radius
(in sites, sup-norm, plus one, interpolated) beyond which the particle is found with probability
10^-j:  P(|x| > L_j - 1) = 10^-j,  j = 1, ..., 6.  This is the project's escape probability read
backwards. Each j is one voice, and its pitch is that of a string of length r0 + L_j:

    f_j = F0 / (1 + L_j / r0),        F0 = 880 Hz, r0 = 40 sites.

At time zero every L_j is zero and the six voices are in unison. As the distribution spreads the
voices sink and part; where the distribution stops, they hold. An exponentially localised profile
has L_j in arithmetic progression, so its chord is a piece of an undertone series. A voice falls
silent when its radius reaches the edge of the computed patch. A thinner tone follows the front of
the same particle with no disorder, L = 2 J t, until it leaves the sheet. A short high tick marks
J t = 1, 10, 100, 1000; its pitch is 2640 Hz in one dimension, 3300 Hz in two and 3960 Hz in three.

  sound.py            writes film/sound.wav (48 kHz stereo), in the order and lengths of render.SHOTS
"""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000; FPS = 24; SPF = SR // FPS
F0 = 880.0; R0 = 40.0
STUDY = bool(os.environ.get('STUDY'))
ALIAS = {'d2_s2309': 'd2_study', 'd2_s1000': 'd2_study', 'd2_s6000': 'd2_study', 'd1_s2309': 'd1_study',
         'd1_s1000': 'd1_study', 'd1_s0500': 'd1_study', 'd3_s2309': 'd3_study', 'd3_s8000': 'd3_study'}
JS = (1, 2, 3, 4, 5, 6)


def load(name):
    if STUDY: name = ALIAS.get(name, name)
    d = os.path.join(HERE, 'data', name)
    meta = json.load(open(os.path.join(d, 'meta.json')))
    return meta, np.load(os.path.join(d, 'mean.npy'), mmap_mode='r'), np.array(meta['times']), d


def shells(shape):
    R = shape[0] // 2; x = np.abs(np.arange(-R, R + 1))
    if len(shape) == 1: return x
    if len(shape) == 2: return np.maximum(x[:, None], x[None, :])
    return np.maximum(np.maximum(x[:, None, None], x[None, :, None]), x[None, None, :])


def radii(p, idx, js=JS):
    """L_j for one distribution; idx = sup-norm shell index of every site."""
    R = p.shape[0] // 2
    s = np.bincount(idx.ravel(), weights=np.asarray(p, dtype=np.float64).ravel(), minlength=R + 1)
    tot = s.sum(); tail = np.maximum(tot - np.cumsum(s), 0.0) / tot
    lt = np.log10(np.maximum(np.concatenate([[1.0], tail]), 1e-300))     # lt[r + 1] = log10 P(|x| > r)
    out = np.zeros(len(js))
    for n, j in enumerate(js):
        hit = lt <= -j
        k = int(np.argmax(hit)) if hit.any() else len(lt) - 1
        if k == 0: continue
        a, b = lt[k - 1], lt[k]
        out[n] = (k - 1) + ((a + j) / (a - b) if a > b else 1.0)
    return out


def radii_track(mean, js=JS):
    idx = shells(mean.shape[1:])
    return np.array([radii(mean[f], idx, js) for f in range(mean.shape[0])])     # (frames, voices)


def rms_track(mean):
    R = mean.shape[1] // 2; x = np.arange(-R, R + 1); dim = mean.ndim - 1
    out = np.zeros(mean.shape[0])
    for f in range(mean.shape[0]):
        p = np.asarray(mean[f], dtype=np.float64)
        if dim == 1: r2 = (p * x ** 2).sum()
        elif dim == 2: r2 = (p * (x[:, None] ** 2 + x[None, :] ** 2)).sum()
        else: r2 = (p * (x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2)).sum()
        out[f] = np.sqrt(r2 / p.sum())
    return out


# ---- synthesis -------------------------------------------------------------------------------
def up(track):
    """Per-film-frame values to audio rate: linear interpolation, then a 40 ms smoothing."""
    n = len(track)
    y = np.interp(np.arange(n * SPF) / SPF, np.arange(n) + 0.5, track)
    w = int(0.04 * SR); ker = np.hanning(w); ker /= ker.sum()
    return np.convolve(np.pad(y, (w // 2, w - w // 2 - 1), mode='edge'), ker, mode='valid')


def voice(L, amp, pan, thin=False, phase=0.0):
    """One string. L, amp: per film frame. Returns stereo samples."""
    f = F0 / (1.0 + up(L) / R0)
    a = up(amp)
    ph = 2 * np.pi * np.cumsum(f) / SR + phase
    if thin:
        y = np.sin(ph)
    else:
        low = np.clip((260.0 - f) / 200.0, 0.0, 1.0)            # low strings get more overtone, to stay audible
        y = np.sin(ph) + (0.10 + 0.35 * low) * np.sin(2 * ph) + (0.03 + 0.22 * low) * np.sin(3 * ph)
        y *= 1.0 + 0.05 * np.sin(2 * np.pi * (0.11 + 0.07 * pan) * np.arange(len(y)) / SR + 5 * pan)
    y = y * a * np.clip((f / 330.0) ** -0.35, 0.6, 1.6)
    th = (pan + 1) * np.pi / 4
    return np.stack([np.cos(th) * y, np.sin(th) * y], axis=1)


def tick(n_samples, at_frame, gain=0.05, hz=2640.0):
    out = np.zeros((n_samples, 2)); i0 = int(at_frame * SPF)
    if i0 >= n_samples: return out
    n = min(int(0.5 * SR), n_samples - i0); t = np.arange(n) / SR
    y = gain * np.sin(2 * np.pi * hz * t) * np.exp(-t / 0.07) * np.minimum(1.0, t / 0.002)
    out[i0:i0 + n] += y[:, None]
    return out


def edge_fade(L, Rmax):
    """A voice is silent before its radius exists and after it reaches the edge of the patch."""
    return np.clip(L / 0.6, 0, 1) * np.clip((Rmax - L) / (0.08 * Rmax), 0, 1)


def env(n, fin=6, fout=6):
    e = np.ones(n)
    if fin: e[:fin] = np.linspace(0, 1, fin)
    if fout: e[-fout:] = np.minimum(e[-fout:], np.linspace(1, 0, fout))
    return e


def activity(L, floor=0.3, release=60):
    """A string sounds at full strength while its radius is moving and rings down to a quiet floor when
    the radius has stopped: 1 while |dL| over half a second exceeds half a site, then a release of 2.5 s."""
    n = len(L); d = np.zeros(n)
    d[12:] = np.abs(L[12:] - L[:-12]); d[:12] = np.abs(L[:12] - L[0]) + 1.0
    hit = np.clip(d / 0.5, 0, 1); a = np.zeros(n); cur = 1.0
    for k in range(n):
        cur = max(hit[k], cur * np.exp(-1.0 / release)); a[k] = cur
    return floor + (1 - floor) * a


def chord(Ltrack, Rmax, pans, gain, e, js_sel=None, unison_start=False, ring=True):
    """Voices for the columns of Ltrack (film frames x voices)."""
    n = Ltrack.shape[0]; out = np.zeros((n * SPF, 2))
    cols = range(Ltrack.shape[1]) if js_sel is None else js_sel
    for m, c in enumerate(cols):
        L = Ltrack[:, c]
        a = np.clip((Rmax - L) / (0.08 * Rmax), 0, 1) if unison_start else edge_fade(L, Rmax)
        if ring: a = a * activity(L)
        out += voice(L, gain * a * e, pans[m], phase=1.7 * m)
    return out


def ticks_for(times_of_frame, n, hz=2640.0):
    out = np.zeros((n * SPF, 2))
    for T in (1, 10, 100, 1000):
        k = np.argmax(times_of_frame >= T) if (times_of_frame >= T).any() else None
        if k is not None and 0 < k < n - 1 and times_of_frame[k - 1] < T:
            out += tick(n * SPF, k, hz=hz)
    return out


PAN6 = np.linspace(-0.55, 0.55, 6)


def s_overture(n):
    # the particle appears at frame 60: all six strings at length zero, in unison
    L = np.zeros((n, 6)); e = np.clip((np.arange(n) - 60) / 48.0, 0, 1)
    return chord(L, 1e9, PAN6, 0.035, e, unison_start=True, ring=False)


def s_one(n):
    meta, mean, times, d = load('d2_s2309')
    fs = meta.get('snap_frame') or int(np.argmin(abs(times - 64)))
    src = mean if STUDY else np.load(os.path.join(d, 'first_sample.npy'), mmap_mode='r')
    tr = radii_track(src[:fs + 1])
    fr = np.minimum(np.arange(n), fs)
    L = tr[fr]; R = meta['R']
    out = chord(L, R, PAN6, 0.035, env(n, 0, 8), unison_start=True)
    Lf = 2 * times[fr]
    out += voice(Lf, 0.02 * np.clip(Lf / 0.6, 0, 1) * np.clip((64 - Lf) / 10.0, 0, 1), 0.0, thin=True)
    return out + ticks_for(times[fr], n, hz=3300.0), tr[-1]


def n_schedule(k, nmax, n_frames=168):
    return int(min(nmax, max(1, round(np.exp(np.log(nmax) * min(1.0, k / n_frames) ** 1.15)))))


def s_avg(n):
    meta, mean, times, d = load('d2_s2309')
    fs = meta.get('snap_frame') or int(np.argmin(abs(times - 64)))
    snaps = np.asarray(mean[fs])[None] if STUDY else np.load(os.path.join(d, 'snaps.npy'), mmap_mode='r')
    idx = shells(snaps.shape[1:]); R = meta['R']
    cs = None; done = 0; cache = {}
    Ls = np.zeros((n, 6))
    for k in range(n):
        N = n_schedule(k, snaps.shape[0])
        if N not in cache:
            add = np.asarray(snaps[done:N], dtype=np.float64).sum(axis=0)
            cs = add if cs is None else cs + add; done = N
            cache[N] = radii(cs / N, idx)
        Ls[k] = cache[N]
    L1 = np.repeat(radii(snaps[0], idx)[None], n, axis=0)
    e = env(n, 8, 10)
    return chord(L1, R, PAN6 * 0.4 - 0.6, 0.022, e) + chord(Ls, R, PAN6 * 0.4 + 0.6, 0.03, e)


def s_plate1(n):
    out = np.zeros((n * SPF, 2)); fr = np.minimum(np.arange(n), 320); e = env(n, 6, 12)
    for nm, pan, half in (('d1_s0500', -0.75, 300), ('d1_s1000', 0.0, 300), ('d1_s2309', 0.75, 300)):
        meta, mean, times, d = load(nm)
        tr = radii_track(mean, (1, 2, 3)); f2 = np.minimum(fr, len(times) - 1)
        out += chord(tr[f2], meta['R'], pan + np.array([-.12, 0, .12]), 0.03, e, unison_start=True)
    Lf = 2 * times[f2]
    out += voice(Lf, 0.016 * np.clip(Lf / 0.6, 0, 1) * np.clip((half - Lf) / 40.0, 0, 1) * e, 0.0, thin=True)
    return out + ticks_for(times[f2], n)


def s_plate2(n):
    meta, mean, times, d = load('d2_s2309'); fr = np.minimum(np.arange(n), len(times) - 1)
    tr = radii_track(mean); e = env(n, 6, 12)
    out = chord(tr[fr], meta['R'], PAN6, 0.035, e, unison_start=True)
    Lf = 2 * times[fr]
    out += voice(Lf, 0.02 * np.clip(Lf / 0.6, 0, 1) * np.clip((96 - Lf) / 14.0, 0, 1) * e, 0.0, thin=True)
    return out + ticks_for(times[fr], n, hz=3300.0)


def s_plate3(n):
    out = np.zeros((n * SPF, 2)); e = env(n, 6, 12)
    kf = np.minimum(np.arange(n), 300) * 200.0 / 300.0
    for nm, pan in (('d3_s2309', -0.6), ('d3_s8000', 0.6)):
        meta, mean, times, d = load(nm); F = len(times) - 1
        tr = radii_track(mean); q = np.minimum(kf * F / 200.0, F)
        L = np.stack([np.interp(q, np.arange(F + 1), tr[:, c]) for c in range(6)], axis=1)
        out += chord(L, meta['R'], PAN6 * 0.4 + pan, 0.03, e, unison_start=True)
        tt = np.interp(q, np.arange(F + 1), times)
    return out + ticks_for(tt, n, hz=3960.0)


def s_finale(n):
    out = np.zeros((n * SPF, 2))
    prog = np.minimum(1.0, np.arange(n) / 132.0); tcut = 0.3 * (1000 / 0.3) ** prog
    e = env(n, 8, 0) * np.clip((n - np.arange(n)) / 84.0, 0, 1) ** 1.5
    for nm, pan in (('d1_s2309', -0.5), ('d2_s2309', 0.0), ('d3_s2309', 0.5)):
        meta, mean, times, d = load(nm)
        rms = rms_track(mean)
        L = np.interp(np.minimum(tcut, times[-1]), times, rms)
        out += voice(L, 0.04 * e, pan)
    return out


def reverb(x, seconds=2.4, mix=0.22, seed=7):
    from scipy.signal import fftconvolve
    rng = np.random.default_rng(seed); n = int(seconds * SR); t = np.arange(n) / SR
    out = np.zeros((len(x) + n - 1, 2))
    for c in range(2):
        ir = rng.standard_normal(n) * np.exp(-t / (seconds / 5.5)) * np.minimum(1, t / 0.012)
        ir /= np.sqrt((ir ** 2).sum())
        out[:, c] = fftconvolve(x[:, c], ir)
    y = np.zeros_like(out); y[:len(x)] = x
    return (1 - mix) * y + mix * out


def main():
    sys.path.insert(0, HERE)
    lengths = dict(overture=132, one=226, avg=228, plate1=380, plate2=392, plate3=372, finale=336)
    try:
        import render
        lengths = {k: v[1] for k, v in render.SHOTS.items()}
    except Exception as ex:
        print('render.py not imported, using built-in lengths:', ex)
    parts = []
    for nm, fn in (('overture', s_overture), ('one', s_one), ('avg', s_avg), ('plate1', s_plate1),
                   ('plate2', s_plate2), ('plate3', s_plate3), ('finale', s_finale)):
        y = fn(lengths[nm])
        if isinstance(y, tuple): y = y[0]
        assert y.shape == (lengths[nm] * SPF, 2), (nm, y.shape)
        parts.append(y); print(nm, lengths[nm], f'peak {abs(y).max():.3f}', flush=True)
    x = reverb(np.concatenate(parts))[:sum(lengths.values()) * SPF + SR]
    x = x[:sum(lengths.values()) * SPF]                 # exactly the length of the picture
    x[-SR // 2:] *= np.linspace(1, 0, SR // 2)[:, None]
    x *= 0.5 / max(1e-9, abs(x).max())
    import wave
    out = os.path.join(HERE, 'sound_study.wav' if STUDY else 'sound.wav')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
    print(out, f'{len(x) / SR:.1f} s')


if __name__ == '__main__':
    main()
