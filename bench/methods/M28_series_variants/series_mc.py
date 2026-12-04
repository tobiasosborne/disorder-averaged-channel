"""Stratify the quenched hopping series by total order and analytically weight clean bridges."""
from math import comb, factorial, log, nextafter, inf
import json
from time import perf_counter

from flint import arb, ctx, fmpq
import numpy as np
from numba import njit
from scipy.integrate import quad
from scipy.special import j0

from shared import BENCH, result, save, taylor_data

HOP_CAP = 208
TIMES = (.25, .5, .75, 1., 1.25, 1.5, 1.75, 2., 2.25, 2.5, 3., 4., 8.)
DISORDERS = (0, 1, 4, 16)
ctx.prec = 256
ctx.threads = 1


def split_weights(h):
    total = [comb(a, a // 2)**2 * comb(h-a, (h-a)//2)**2 * comb(h, a)
             for a in range(0, h + 1, 2)]
    return sum(total) / factorial(h), np.cumsum(np.array(total, float) / sum(total))


@njit(cache=True)
def bridge(length, times, skip, center, side, sign, dwell, touched, num_touched):
    # The two rotated coordinates are independent one-dimensional bridges.
    up_u = length // 2
    up_v = up_u
    x = center
    for i in range(length + 1):
        if dwell[x] == 0:
            # The sentinel marks whether the site is already in touched,
            # even if the two histories exactly cancel its local time.
            if skip[x] == 0:
                touched[num_touched] = x
                num_touched += 1
                skip[x] = 1
        dwell[x] += sign * times[i]
        if i < length:
            remaining = length - i
            du = np.random.random() * remaining < up_u
            dv = np.random.random() * remaining < up_v
            up_u -= du
            up_v -= dv
            x += (1 if du else -1) * (side if du == dv else 1)
    return num_touched


@njit(cache=True)
def sample_order(h, cdf, z, samples, seed):
    np.random.seed(seed)
    side = 2 * h + 1
    center = (side * side) // 2
    dwell = np.zeros(side * side)
    skip = np.zeros(side * side, np.uint8)
    touched = np.empty(h + 2, np.int32)
    times = np.empty(h + 2)
    mean = np.zeros(len(z))
    absolute = np.zeros(len(z))
    squared_deviation = np.zeros(len(z))
    for trial in range(1, samples + 1):
        trial_weight = 1./trial
        a = 2 * np.searchsorted(cdf, np.random.random())
        b = h - a
        for start, count in ((0, a + 1), (a + 1, b + 1)):
            total = 0.
            for i in range(start, start + count):
                times[i] = -np.log1p(-np.random.random())
                total += times[i]
            for i in range(start, start + count):
                times[i] = times[i]/total if total else 1./count
        n = bridge(a, times, skip, center, side, 1., dwell, touched, 0)
        n = bridge(b, times[a + 1:], skip, center, side, -1., dwell, touched, n)
        for k in range(len(z)):
            value = 1.
            for j in range(n):
                x = z[k] * dwell[touched[j]]
                if abs(x) > 1e-8:
                    value *= np.sin(x) / x
            difference = value - mean[k]
            mean[k] += difference*trial_weight
            squared_deviation[k] += difference*(value-mean[k])
            absolute[k] += abs(value)
        for j in range(n):
            skip[touched[j]] = 0
            dwell[touched[j]] = 0.
    return mean, absolute/samples, squared_deviation/(samples-1)


def tail(t):
    first = HOP_CAP + 2
    z = 8. * t
    return np.exp(first*np.log(z) - np.log(np.arange(1, first + 1)).sum()) / (
        1 - z*z/((first + 1)*(first + 2)))


def extended_data():
    data = taylor_data()
    root = BENCH/'methods/M04_time_series'
    for name in ('hopping_low', 'hopping_high_R0'):
        for row in json.loads((root/f'{name}.json').read_text()):
            key = row['R'], row['h']
            if len(row['coefficients']) > len(data.get(key, ())):
                data[key] = row['coefficients']
    return {h: tuple(map(fmpq, coeffs)) for (r, h), coeffs in data.items() if r == 0}


def exact_phase(exact, z):
    """Approximate the order's phase integral and enclose its analytic tail."""
    if not exact:
        return 0., inf
    phase = arb(float(z))**2
    value = arb(0)
    for coef in reversed(exact[:-1]):
        value = value*phase + arb(coef)
    remainder = abs(arb(exact[-1])*phase**(len(exact)-1))
    return float(value), nextafter(float(remainder.upper()), inf)


def main():
    timings, results, diagnostics = [], [], []
    cases = [(w, t) for w in DISORDERS for t in TIMES]
    z = np.array([w*t/2 for w, t in cases])
    unique, inverse = np.unique(z, return_inverse=True)
    data = extended_data()
    accumulators = np.zeros((len(z), 11))
    accumulators[:, 4:6] = 1.
    for h in range(2, HOP_CAP + 1, 2):
        mass, cdf = split_weights(h)
        cdf[-1] = 1.
        samples = 100000 if h <= 36 else 10000 if h <= 96 else 2500
        start = perf_counter()
        mean, absolute, variance = sample_order(h, cdf, unique, samples, 982304 + h)
        if h == 2:
            analytic_means = np.array([quad(lambda x: 2*(1-x)*np.sinc(a*x/np.pi)**2,
                                           0, 1)[0] for a in unique])
            h2_delta = np.max(np.abs(mean-analytic_means))
            h2_zscore = np.max(abs(mean[1:]-analytic_means[1:]) /
                               np.sqrt(variance[1:]/samples))
            assert h2_zscore < 5
        elapsed = perf_counter() - start
        timings.append(elapsed)
        direction = (-1)**(h//2)
        for k, (w, t) in enumerate(cases):
            mu, amp, var = mean[inverse[k]], absolute[inverse[k]], variance[inverse[k]]
            weight = mass * t**h
            signed = direction * weight * mu
            residual = direction * weight * (mu - 1)
            se = weight * np.sqrt(var/samples)
            # M04 gives the integrated phase Taylor coefficients for escape.
            # The next absolute coefficient bounds its cosine Taylor tail.
            exact = data.get(h)
            exact_phase_part, exact_phase_error = exact_phase(exact, z[k])
            exact_error = exact_phase_error * t**h
            exact_value = -exact_phase_part*t**h - direction*weight
            use_exact = exact_error < 2e-8
            hybrid = exact_value if use_exact else residual
            # The residual ranges over an interval of width at most min(2, z^2/3).
            hw_arg = (weight*min(2., z[k]**2/3))**2/samples
            accumulators[k] += [signed, residual, hybrid, se**2, weight*amp,
                                weight, 0. if use_exact else se**2,
                                exact_error if use_exact else 0., int(use_exact),
                                hw_arg, 0. if use_exact else hw_arg]
            diagnostics.append(dict(W=w, t=t, hops=h, samples=samples, mass=weight,
                                    coefficient_sign=direction*mu/amp, abs_phase=amp,
                                    order_se=se, signed_order=signed, switches_to_exact=use_exact,
                                    wall_s=elapsed))
    for k, (w, t) in enumerate(cases):
        (signed, resid, hybrid, var, abs_mass, mass, hybrid_var,
         analytic, low, hoeffding, hybrid_hoeffding) = accumulators[k]
        clean = j0(2*t)**4
        if w == 0 and t <= 2:
            assert abs(1+signed-clean) < 1e-10
        values = (clean+resid, clean+hybrid)
        for variant, value, variance, phase_error, harg in (
            ('A_clean_control', values[0], var, 0., hoeffding),
            ('A_exact_low_hops', values[1], hybrid_var, analytic, hybrid_hoeffding),
        ):
            se = np.sqrt(variance)
            radius = 2.576 * se + 2*tail(t) + phase_error
            hoeffding_radius = np.sqrt(.5*log(200)*harg) + phase_error + 2*tail(t)
            notes = (f'K={HOP_CAP}, effective_se={se:.8g}, indicator99={radius:.8g}, '
                     f'ideal_hw99={hoeffding_radius:.8g}, '
                     f'abs_mass={abs_mass:.8g}, clean_abs_mass={mass:.8g}, '
                     f'sign_raw={(1+signed)/abs_mass:.8g}, '
                     f'sign_controlled={value/abs_mass:.8g}, tail={2*tail(t):.4g}, '
                     f'exact_low_orders={int(low) if phase_error else 0}, h2_max_error={h2_delta:.6g}, '
                     f'h2_max_zscore={h2_zscore:.6g}, varying N by order')
            results.append(result(variant, w, 0, t, 1-value, sum(timings), notes,
                                  'a-posteriori-estimate'))
    save('A_orders.csv', diagnostics)
    save('A_results.csv', results)


if __name__ == '__main__':
    main()
