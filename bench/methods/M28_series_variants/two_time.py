"""Time-domain self-consistent Born KBE, and its conserving GKBA closure."""
from time import perf_counter
import sys

import numpy as np
from numba import njit
from scipy.fft import ifft2, irfft2, next_fast_len, rfft2
from scipy.special import jv

from shared import BENCH, RADII, W_GRID, result, save

TIMES = np.array([.25, .5, 1., 2., 4., 8.])


def dispersion(side):
    axis = 2*np.pi*np.arange(side)/side
    return -2*(np.cos(axis[:, None])+np.cos(axis)), axis


def retarded(energy, variance, step, count):
    """Trapezoid for the retarded Volterra equation, including its endpoint solve."""
    energy = energy.ravel()
    f = np.ones((count, len(energy)), complex)
    avg = np.ones(count, complex)
    derivative = -1j*energy
    end = variance*step*step/4
    diagonal = 1 + .5j*step*energy + end
    inverse = 1/diagonal
    for n in range(1, count):
        memory = avg[1:n] @ f[n-1:0:-1] if n > 1 else 0
        source = (f[n-1] + step*derivative/2 - 2*end*memory)*inverse
        avg[n] = source.mean()/(1 + end*inverse.mean())
        f[n] = source - end*inverse*avg[n]
        derivative = 2/step*(f[n]-f[n-1]) - derivative
    return f, avg


def momenta(side):
    return [(x, y, (1 if x in (0, side//2) else 2) *
                   (1 if y in (0, side//2) else 2) * (1 if x == y else 2))
            for x in range(side//2+1) for y in range(x+1)]


def box_weights(side, x, y, multiplicity):
    return np.array([np.cos(2*np.pi*x*np.arange(-r, r+1)/side).sum() *
                     np.cos(2*np.pi*y*np.arange(-r, r+1)/side).sum() *
                     multiplicity/side**2 for r in RADII])


def fft_convolve(a, b, out_size):
    pad = next_fast_len(a.shape[0] + b.shape[0] - 1)
    shape = (pad, pad)
    product = rfft2(a, shape)*rfft2(b, shape)
    return irfft2(product, shape)[:out_size, :out_size].copy()


def trapezoid_ladder(bubble, gamma):
    """Solve the product-trapezoid double Volterra equation in time.

    Half-weight the zero axes of each factor. Subtract the convolution on
    those axes because the exact double integral vanishes if either time is zero.
    Newton doubling in truncated causal convolution algebra inverts the kernel.
    """
    if gamma == 0:
        return bubble
    size = len(bubble)
    weighted = bubble.copy()
    weighted[0] *= .5
    weighted[:, 0] *= .5
    source = weighted.copy()
    boundary = np.convolve(weighted[0], weighted[0])[:size]
    source[0] -= gamma*boundary
    source[:, 0] -= gamma*boundary
    source[0, 0] += gamma*boundary[0]
    kernel = -gamma*weighted
    kernel[0, 0] += 1
    inverse = np.array([[1/kernel[0, 0]]])
    while len(inverse) < size:
        new = min(2*len(inverse), size)
        # Two Newton steps take an error in (x^m,y^m) to its fourth
        # power, which vanishes modulo (x^(2m), y^(2m)).
        for _ in range(2):
            pad = next_fast_len(new+2*len(inverse)-2)
            shape = (pad, pad)
            x = rfft2(inverse, shape)
            k = rfft2(kernel[:new, :new], shape)
            inverse = irfft2(x*(2 - k*x), shape)[:new, :new].copy()
    f = fft_convolve(source, inverse, size)
    f[0] *= 2
    f[:, 0] *= 2
    return f


@njit(cache=True, fastmath=True)
def gkba_block(energy_diff, count_weight, forward, backward, avg, variance, step):
    """Equal-time Schrödinger-picture collision equation for one q block."""
    count, nk = forward.shape
    f = np.ones((count, nk), np.complex128)
    averages = np.ones(count, np.complex128)
    derivative = -1j*energy_diff
    end = variance*step*step/2
    inverse = 1/(1+.5j*step*energy_diff+end)
    inverse_mean = np.sum(count_weight*inverse)
    for n in range(1, count):
        memory = np.zeros(nk, np.complex128)
        for lag in range(1, n+1):
            left, right = forward[lag], backward[lag]
            past = f[n-lag]
            a, b = 0.j, 0.j
            for k in range(nk):
                a += count_weight[k]*left[k]*past[k]
                b += count_weight[k]*right[k]*past[k]
            lag_weight = .5 if lag == n else 1.
            for k in range(nk):
                loss = avg[lag]*right[k] + avg[lag].conjugate()*left[k]
                memory[k] += lag_weight*(right[k]*a + left[k]*b - loss*past[k])
        source = (f[n-1]+step/2*derivative+end*memory)*inverse
        averages[n] = np.sum(count_weight*source)/(1-end*inverse_mean)
        f[n] = source+end*inverse*averages[n]
        derivative = 2/step*(f[n]-f[n-1])-derivative
    return averages


def time_run(side, w, step, times, gkba_stop=0.):
    energy, axis = dispersion(side)
    pairs = np.indices((side, side)).reshape(2, -1)
    steps = np.rint(times/step).astype(int)
    gkba_steps = steps[times <= gkba_stop]
    gkba_count = gkba_steps[-1]+1 if len(gkba_steps) else 0
    variance = w*w/12.
    start = perf_counter()
    ret, avg = retarded(energy, variance, step, steps[-1]+1)
    phase = (-1j)**pairs.sum(axis=0)
    phased = ifft2(ret.reshape(-1, side, side)).reshape(ret.shape)*phase
    assert np.max(abs(phased.imag)) < 1e-10
    u = np.ascontiguousarray(phased.real)
    n = len(times)
    kbe, gkba = np.zeros((n, 3)), np.zeros((len(gkba_steps), 3))
    mass_kbe, mass_gkba = np.zeros(n), np.zeros(len(gkba_steps))
    ward = 0.
    kbe_wall, gkba_wall = perf_counter()-start, perf_counter()-start
    for x, y, mult in momenta(side):
        weights = box_weights(side, x, y, mult)
        start = perf_counter()
        cosine = np.cos(x*axis[pairs[0]])*np.cos(y*axis[pairs[1]])
        bubble = (u*cosine) @ u.T
        f = trapezoid_ladder(bubble, variance*step*step)
        diag = f[steps, steps]
        kbe += diag[:, None]*weights
        kbe_wall += perf_counter()-start
        if x == y == 0:
            mass_kbe = diag - 1
            ward = np.max(abs(f[steps[:, None], steps] - avg[abs(steps[:, None]-steps)]))
        if not gkba_count:
            continue
        start = perf_counter()
        shifted = np.ravel_multi_index(((pairs[0]+x) % side, (pairs[1]+y) % side),
                                       (side, side))
        e = energy.ravel()
        _, keep, counts = np.unique(np.round(np.stack((e[shifted], e), axis=1), 12),
                                    axis=0, return_index=True, return_counts=True)
        a, b = shifted[keep], keep
        diff = e[a] - e[b]
        gp = gkba_block(diff, counts/len(e), np.ascontiguousarray(ret[:gkba_count, a]),
                        np.ascontiguousarray(ret[:gkba_count, b].conj()),
                        avg[:gkba_count], variance, step)[gkba_steps]
        assert np.max(abs(gp.imag)) < 5e-10
        gkba += gp.real[:, None]*weights
        gkba_wall += perf_counter()-start
        if x == y == 0:
            mass_gkba = gp.real - 1
    return dict(kbe=1-kbe, gkba=1-gkba, kbe_wall=kbe_wall, gkba_wall=gkba_wall,
                local=avg[steps].real, ward=ward, mass_kbe=mass_kbe, mass_gkba=mass_gkba)


def frequency_run(side, w, times, method, contour_order):
    """Run M06's frequency transform with a selectable local self-energy."""
    sys.path.insert(0, str(BENCH/'methods/M06_cpa_ladder'))
    import ladder
    from cpa import solve

    original_medium = ladder.medium
    original_vertex = ladder.uniform_vertex_diagonal
    original_ellipse = ladder.ellipse

    def medium(z, w, n):
        eps, _ = dispersion(n)

        def local(q):
            return np.mean(1/(q-eps))

        solutions = [solve(zi, w, method=method, local=local) for zi in z]
        sigma, green = np.array(solutions).T
        return sigma, green, 1/(z[:, None, None] - sigma[:, None, None] - eps)

    def ellipse(n, _, height):
        return original_ellipse(n, 4.75 + w/np.sqrt(3.), height)

    try:
        ladder.medium = medium
        ladder.ellipse = ellipse
        if method == 'scba':
            ladder.uniform_vertex_diagonal = lambda g, w: w*w/12
        (density, _, _), ward, wall = ladder.two_particle(w, side, contour_order, .9, times)
    finally:
        ladder.medium = original_medium
        ladder.uniform_vertex_diagonal = original_vertex
        ladder.ellipse = original_ellipse
        sys.path.pop(0)
    return 1-density[:3].T, float(ward), wall


def clean(times):
    return np.array([1 - (jv(np.arange(-r, r+1), 2*times[:, None])**2).sum(axis=1)**2
                     for r in RADII]).T


def discrete_test():
    """Compare the fast convolution solver with explicit chronological recursion."""
    rng = np.random.default_rng(202602)
    raw = rng.uniform(-.8, .8, size=(9, 9))
    bubble = (raw+raw.T)/2
    gamma = .04
    slow = bubble.copy()
    for i in range(1, len(bubble)):
        for j in range(1, len(bubble)):
            explicit = 0.
            for a in range(i+1):
                for b in range(j+1):
                    if a == i and b == j:
                        continue
                    weight = (.5 if a in (0, i) else 1.) * (.5 if b in (0, j) else 1.)
                    explicit += weight*bubble[i-a, j-b]*slow[a, b]
            slow[i, j] = (bubble[i, j]+gamma*explicit)/(1-.25*gamma*bubble[0, 0])
    defect = np.max(abs(slow-trapezoid_ladder(bubble, gamma)))
    assert defect < 3e-15
    return defect


def main(disorders):
    rows, diagnostics, refinements = [], [], []
    defect = discrete_test()
    clean_coarse = time_run(24, 0, 1/32, TIMES[:4], False)['kbe']
    clean_fine = time_run(24, 0, 1/64, TIMES[:4], False)['kbe']
    clean_error = np.max(abs((4*clean_fine-clean_coarse)/3-clean(TIMES[:4])))
    assert clean_error < 1e-5, clean_error
    for w in disorders:
        # Side 24 is common to the time-domain and contour implementations.
        # Check wrap separately on a larger torus before reporting the longer-time cells.
        runs = {}
        for side, step, times, gkba_stop in (
            (24, 1/16, TIMES, 4.),
            (24, 1/32, TIMES, 4.),
            (24, 1/64, TIMES[:4], 2.),
            (32, 1/32, TIMES, 2. if w in (1, 4, 16) else 0.),
        ):
            run = time_run(side, w, step, times, gkba_stop)
            runs[side, step] = run
            for solver in ('kbe', 'gkba'):
                refinements.extend(dict(W=w, R=r, t=t, side=side, dt=step, solver=solver,
                                        P_esc=run[solver][i,j], mass=run[f'mass_{solver}'][i],
                                        wall_s=run[f'{solver}_wall'])
                                   for i, t in enumerate(times[:len(run[solver])])
                                   for j, r in enumerate(RADII))
            print(f"D W={w} L={side} dt={step:g} KBE={run['kbe_wall']:.3g} s "
                  f"GKBA={run['gkba_wall']:.3g} s", flush=True)
        freq_born, ward_born, freq_wall = frequency_run(24, w, TIMES, 'scba', 256)
        freq_cpa, ward_cpa, cpa_wall = frequency_run(24, w, TIMES, 'cpa', 256)
        coarse = runs[24, 1/16]
        fine = runs[24, 1/32]
        finest = runs[24, 1/64]
        big = runs[32, 1/32]
        for j, r in enumerate(RADII):
            for i, t in enumerate(TIMES):
                for solver in ('kbe', 'gkba'):
                    lo_step, hi_step = (fine, finest) if i < len(finest[solver]) else (coarse, fine)
                    if i >= len(hi_step[solver]):
                        continue
                    base = hi_step[solver][i, j]
                    delta = base - lo_step[solver][i, j]
                    use_big = i < len(big[solver])
                    volume = big[solver][i, j] - fine[solver][i, j] if use_big else 0.
                    # Standard second-order Richardson comparison, plus observed size shift.
                    value = base + delta/3 + (volume if use_big else 0.)
                    diagnostics.append(dict(W=w, R=r, t=t, solver=solver, value=value,
                                            freq_scba=freq_born[i, j], freq_cpa=freq_cpa[i,j],
                                            step_change=delta, size_change=volume if use_big else '',
                                            time_domain_same_torus=base+delta/3,
                                            retarded_local=hi_step['local'][i],
                                            two_time_ward_max=fine['ward'], mass_defect=hi_step[f'mass_{solver}'][i],
                                            freq_ward_scba=ward_born, freq_ward_cpa=ward_cpa,
                                            freq_wall=freq_wall, cpa_wall=cpa_wall,
                                            discrete_check=defect, clean_check=clean_error))
                    notes = (f'SCBA, Richardson step change={delta:.6g}, '
                             f'L24-to-L32={volume if use_big else "unmeasured"}, volume_applied={use_big}, '
                             f'trace defect={hi_step[f"mass_{solver}"][i]:.6g}')
                    wall = sum(run[f'{solver}_wall'] for run in (lo_step, hi_step))
                    if use_big:
                        wall += big[f'{solver}_wall']
                    rows.append(result(f'D_SCBA_{solver}', w, r, t, value, wall, notes,
                                       'a-posteriori-estimate'))
    prefix = 'D' if len(disorders) > 1 else f'D{disorders[0]}'
    save(f'{prefix}_results.csv', rows)
    save(f'{prefix}_diagnostics.csv', diagnostics)
    save(f'{prefix}_refinement.csv', refinements)


if __name__ == '__main__':
    main(tuple(map(int, sys.argv[1:])) or W_GRID)
