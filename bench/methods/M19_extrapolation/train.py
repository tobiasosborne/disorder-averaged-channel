"""Chebyshev training trajectories, independent batches, and clean/matched checks."""
import argparse
import json
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from numba import njit
from scipy.special import jv

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import anderson

STEP = 0.25
TRAIN = 8
RADII = (0, 3, 10)
DISORDERS = (1, 2, 4, 8, 16)
CORE = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64])
TIMES = np.arange(round(TRAIN / STEP) + 1) * STEP
CROP = 27
DOMAIN = 45
DIRECTIONS = np.array([[0, 0], [1, 0], [0, 1]])
ROOT = Path(__file__).resolve().parent


def contour_tail(z, order):
    s = np.arccosh((order + 1) / z)
    return 2 * np.exp(z * np.sinh(s) - (order + 1) * s) / (-np.expm1(-s))


def coefficients(a):
    z = a * TIMES[-1]
    k = next(k for k in range(int(z) + 1, 2 * int(z) + 80)
             if contour_tail(z, k) < 1e-13)
    orders = np.arange(k + 1)
    cs = 2 * (-1j) ** (orders % 4) * jv(orders, a * TIMES[:, None])
    cs[:, 0] *= 0.5
    return (np.ascontiguousarray(cs[:, ::2].real), np.ascontiguousarray(cs[:, 1::2].imag),
            k, contour_tail(z, k))


@njit(cache=True)
def moments(v, k, a, ax, ay, width):
    """Retain the requested inner square, using the same stencil as anderson."""
    m = np.empty((k + 1, (2 * width + 1) ** 2))
    n = v.shape[0]
    h = n // 2
    previous = np.zeros_like(v)
    current = np.zeros_like(v)
    spare = np.zeros_like(v)
    current[h + ax, h + ay] = 1
    even_count = (k + 2)//2
    for degree in range(k + 1):
        row = degree//2 + (degree % 2)*even_count
        m[row] = current[h-width:h+width+1, h-width:h+width+1].flatten()
        if degree == k:
            break
        multiplier = (1.0 if degree == 0 else 2.0) / a
        for x in range(n):
            for y in range(n):
                value = v[x, y] * current[x, y]
                if x > 0:
                    value -= current[x-1, y]
                if x + 1 < n:
                    value -= current[x+1, y]
                if y > 0:
                    value -= current[x, y-1]
                if y + 1 < n:
                    value -= current[x, y+1]
                spare[x, y] = multiplier * value - previous[x, y]
        previous, current, spare = current, spare, previous
    return m


def wave(v, cs, a, source):
    re, im, order, _ = cs
    mom = moments(v, order, a, *source, CROP + 1)
    size = 2 * CROP + 3
    split = re.shape[1]
    return ((re @ mom[:split]).reshape(-1, size, size),
            (im @ mom[split:]).reshape(-1, size, size))


@njit(cache=True)
def accumulate(total, sums, sums_sq, re, im, ere, eim, radii):
    rt2 = np.sqrt(2.0)
    for t in range(re.shape[0]):
        inside = np.zeros(len(radii))
        for x in range(1, re.shape[1] - 1):
            for y in range(1, re.shape[2] - 1):
                r, i = re[t, x, y], im[t, x, y]
                er, ei = ere[t, x, y], eim[t, x, y]
                # Average the diagonals from the two input sites.
                p = (r*r + i*i + ere[t,x+1,y]**2 + eim[t,x+1,y]**2) / 2
                ix, iy = x-1, y-1
                total[t, 0, ix, iy] += p
                total[t, 1, ix, iy] += rt2 * (im[t,x+1,y]*r - re[t,x+1,y]*i)
                total[t, 2, ix, iy] += rt2 * (im[t,x,y+1]*r - re[t,x,y+1]*i)
                total[t, 3, ix, iy] += (
                    ere[t,x+1,y]*r + eim[t,x+1,y]*i - re[t,x+1,y]*er - im[t,x+1,y]*ei)
                total[t, 4, ix, iy] += (
                    ere[t,x,y+1]*r + eim[t,x,y+1]*i - re[t,x,y+1]*er - im[t,x,y+1]*ei)
                d = max(abs(ix - (re.shape[1]//2 - 1)), abs(iy - (re.shape[2]//2 - 1)))
                for j in range(len(radii)):
                    if d <= radii[j]:
                        inside[j] += p
        for j in range(len(radii)):
            sums[j, t] += inside[j]
            sums_sq[j, t] += inside[j]**2


def symmetry(raw):
    """Complete edge columns by axis exchange and apply exact D4/reciprocity."""
    shape = raw.shape
    full = np.zeros((shape[0], 3, 3, *shape[-2:]))
    full[:, 0, 0], full[:, 1, 0], full[:, 2, 0] = raw[:, 0], raw[:, 1], raw[:, 2]
    full[:, 1, 1], full[:, 2, 1] = raw[:, 3], raw[:, 4]
    full[:, 1, 2] = raw[:, 4].swapaxes(-2, -1)
    full[:, 2, 2] = raw[:, 3].swapaxes(-2, -1)
    full[:, 0, 1] = -raw[:, 1, ::-1, ::-1]
    full[:, 0, 2] = -raw[:, 2, ::-1, ::-1]
    coords = np.indices(shape[-2:]) - CROP
    sym = np.zeros_like(full)
    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):
                perm = [1, 0] if swap else [0, 1]
                signs = np.array([sx, sy])
                trans = lambda v: v[perm] * signs
                new = coords[perm] * signs[:, None, None]
                mapping = [0]
                weights = [1]
                shifts = [np.zeros(2, dtype=int)]
                for direction in DIRECTIONS[1:]:
                    transformed = trans(direction)
                    mapping.append(1 + np.argmax(np.abs(transformed)))
                    weights.append(transformed.sum())
                    shifts.append(np.minimum(transformed, 0))
                for b in range(3):
                    for a in range(3):
                        x, y = new + (shifts[b] - shifts[a] + CROP)[:, None, None]
                        valid = ((x >= 0) & (x < shape[-2]) & (y >= 0) & (y < shape[-1]))
                        sym[:, mapping[b], mapping[a], x[valid], y[valid]] += (
                            weights[b] * weights[a] * full[:, b, a][:, valid] / 8)
    signs = np.array([1, -1, -1])
    sym = (sym + sym.swapaxes(1, 2)[..., ::-1, ::-1]
           * (signs[:, None] * signs[None, :])[None, :, :, None, None]) / 2
    return sym


def check():
    a = 4.
    v = np.zeros((2*DOMAIN+1, 2*DOMAIN+1))
    wre, wim = wave(v, coefficients(a), a, (0, 0))
    ere, eim = wave(v, coefficients(a), a, (1, 0))
    amp = wre + 1j*wim
    coords = np.arange(-CROP-1, CROP+2)
    one_dim = 1j ** (coords[None, :] % 4) * jv(coords[None,:], 2*TIMES[:,None])
    exact_wave = one_dim[:, :, None] * one_dim[:, None, :]
    raw, sums, squares = empty()
    accumulate(raw, sums, squares, wre, wim, ere, eim, np.array(RADII))
    exact_pins = np.array([np.sum(np.abs(one_dim[:, np.abs(coords) <= r])**2, axis=1)**2
                           for r in RADII])
    bound_check = np.max(np.abs(sums - exact_pins))
    rng = np.random.default_rng(5919)
    W = 16
    v = anderson.sample_potential(v.shape, W, rng)
    a = anderson.spectral_radius_bound(W)
    cs = coefficients(a)
    out = sum(factor * part for factor, part in zip((1, 1j), wave(v, cs, a, (0, 0))))
    r = 3
    k = anderson.cheb_order(a * TIMES[-1])
    v = np.pad(v, (int(np.ceil((k - 1) / 2)) + r + 1 - DOMAIN,))
    m = anderson.cheb_box_moments(v, anderson.initial_state(r, "A"), r, k, a)
    common = anderson.pin_from_moments(m, TIMES, a)
    inner = slice(CROP + 1 - r, CROP + r + 2)
    matched = np.max(np.abs(np.sum(np.abs(out[:, inner, inner])**2, axis=(1, 2)) - common))
    result = {"free_wave": float(np.max(np.abs(amp - exact_wave))),
              "free_box": float(bound_check), "matched_common": float(matched)}
    assert max(result.values()) < 2e-12
    (ROOT / "validation.json").write_text(json.dumps(result) + "\n")


def empty():
    return (np.zeros((len(TIMES), 5, 2*CROP+1, 2*CROP+1)),
            np.zeros((len(RADII), len(TIMES))), np.zeros((len(RADII), len(TIMES))))


def generate(W, batch, count, warmup=False, shard=None):
    a = anderson.spectral_radius_bound(W)
    cs = coefficients(a)
    seed = [1900601, W, batch]
    if shard is not None:
        seed.append(shard + 1)
    rng = np.random.default_rng(seed)
    shape = (2 * DOMAIN + 1,) * 2
    raw, sums, squares = empty()
    if warmup:
        v = anderson.sample_potential(shape, W, rng)
        accumulate(raw, sums, squares, *wave(v, cs, a, (0, 0)),
                   *wave(v, cs, a, (1, 0)), np.array(RADII))
        raw, sums, squares = empty()
    start = perf_counter()
    for _ in range(count):
        v = anderson.sample_potential(shape, W, rng)
        accumulate(raw, sums, squares, *wave(v, cs, a, (0, 0)),
                   *wave(v, cs, a, (1, 0)), np.array(RADII))
    runtime = perf_counter() - start
    print(f"W={W} batch={batch} count={count} order={cs[2]} wall={runtime:.3f}", flush=True)
    return dict(raw=raw / count, sums=sums / count, squares=squares / count,
                n=count, wall=runtime, k=cs[2], tail=cs[3])


def save_training(path, **data):
    temporary = path.with_suffix(".tmp.npz")
    np.savez_compressed(temporary, **data)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--pilot", type=int)
    parser.add_argument("--batch", type=int, default=0)
    parser.add_argument("--count", type=int, default=2048)
    parser.add_argument("--shard", type=int)
    parser.add_argument("--combine", type=int)
    parser.add_argument("W", type=int, nargs="?")
    args = parser.parse_args()
    if args.check:
        check()
    elif args.pilot:
        generate(args.W, args.batch, args.pilot, warmup=True)
    else:
        base = f"train_W{args.W}_b{args.batch}"
        path = ROOT / (base + (f"_s{args.shard}" if args.shard is not None else "") + ".npz")
        if args.combine:
            shards = [ROOT / f"{base}_s{i}.npz" for i in range(args.combine)]
            chunks = [dict(np.load(shard)) for shard in shards]
            n = sum(int(chunk["n"]) for chunk in chunks)
            merged = {key: sum(chunk[key]*int(chunk["n"]) for chunk in chunks)/n
                      for key in ("raw", "sums", "squares")}
            save_training(path, **merged, n=n, wall=sum(float(c["wall"]) for c in chunks),
                                k=chunks[0]["k"], tail=chunks[0]["tail"])
            return
        if path.exists():
            with np.load(path) as old:
                if int(old["n"]) == args.count:
                    return
        save_training(path, **generate(args.W, args.batch, args.count, shard=args.shard))


if __name__ == "__main__":
    main()
