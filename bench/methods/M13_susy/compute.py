"""SCBA and the orthogonal diffusion sigma model for a delta source."""

import argparse
import csv
from dataclasses import dataclass
from time import perf_counter

import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipe, ellipk, erf, erfc, exp1, roots_legendre


DISORDERS = (1, 2, 4, 8, 16)
RADII = (0, 3, 10)
TIMES = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256)
HEADER = 'method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes'
BETA_COEFFICIENT = 1 / (2 * np.pi**2)


@dataclass
class Shells:
    energy: np.ndarray
    effective_energy: np.ndarray
    dx_to_dE: np.ndarray
    density: np.ndarray
    tau: np.ndarray
    diffusion: np.ndarray
    ell: np.ndarray
    g: np.ndarray
    weight: np.ndarray
    edge: float


def clean_bands(nodes):
    p, w = roots_legendre(nodes)
    epsilon = 2 * (1 + p)
    m = 1 - (epsilon / 4)**2
    rho = ellipk(m) / (2 * np.pi**2)
    transport = 4 / np.pi**2 * (ellipe(m) - (1 - m) * ellipk(m))
    return (np.r_[-epsilon, epsilon], np.tile(2 * w * rho, 2),
            np.tile(2 * w * transport, 2))


def solve_shells(W, nodes, energy_nodes, representative=None):
    variance = W**2 / 12
    epsilon, rho_weight, transport_weight = clean_bands(nodes)

    def edge_residual(x):
        return variance * np.sum(rho_weight / (x - epsilon)**2) - 1

    x_edge = brentq(edge_residual, 4, 4 + W)
    spectral_edge = x_edge + variance * np.sum(rho_weight / (x_edge - epsilon))
    p, w = roots_legendre(energy_nodes)
    if representative is None:
        effective_energies = x_edge * (p + 1) / 2
        # Factor 2 for the even integrands used below.
        weights = x_edge * w
    else:
        effective_energies = np.asarray(representative)
        weights = np.zeros_like(effective_energies)

    shell_data = []
    for x in effective_energies:
        offset = x - epsilon
        offset_sq = offset**2

        def width_residual(width):
            return variance * np.sum(rho_weight / (offset_sq + width**2)) - 1

        width = brentq(width_residual, 0, np.sqrt(variance) * 1.01, xtol=2e-14)
        denominator = offset_sq + width**2
        energy = x + variance * np.sum(rho_weight * offset / denominator)
        b = np.sum(rho_weight / denominator**2)
        a = np.sum(rho_weight * offset / denominator**2)
        jacobian = 2 * variance * (width**2 * b + a**2 / b)
        nu = width / (np.pi * variance)
        tau = 1 / (2 * width)
        diffusion = variance * width * np.sum(transport_weight / denominator**2)
        ell = np.sqrt(2 * diffusion * tau)
        shell_data.append((energy, x, jacobian, nu, tau, diffusion, ell, nu * diffusion))

    energy, x, jacobian, nu, tau, diffusion, ell, g = np.array(shell_data).T
    return Shells(energy, x, jacobian, nu, tau, diffusion, ell, g,
                  weights * jacobian * nu, spectral_edge)


def time_kernel(z):
    """Return F(z)=integral_0^z (1-exp(-v))/v dv and M(t)/t."""
    small = z < 1e-3
    f = np.empty_like(z)
    memory_average = np.empty_like(z)
    u = z[small]
    f[small] = u * (1 + u * (-1/4 + u * (1/18 - u/96)))
    memory_average[small] = u * (1/2 + u * (-1/12 + u * (1/72 - u/480)))
    u = z[~small]
    f[~small] = np.euler_gamma + np.log(u) + exp1(u)
    memory_average[~small] = f[~small] - 1 - np.expm1(-u) / u
    return f, memory_average


def arrest_ratio(g):
    """Solve 1-F(z)/(4 pi^2 g)=0 for the phenomenological clock cutoff."""
    target = 4 * np.pi**2 * g
    result = np.full(g.shape, np.inf)
    large = (target > 40) & (target < 700)
    result[large] = np.exp(target[large] - np.euler_gamma)
    for i in np.flatnonzero(target <= 40):
        result[i] = brentq(
            lambda z: float(time_kernel(np.array([z]))[0][0]) - target[i],
            0, np.exp(target[i]) + 1, xtol=1e-14,
        )
    return result


def late_clock(diffusion, cutoff_time, g, arrest):
    """Integrated clock at arrest, computed without subtracting large terms."""
    width = np.full(g.shape, np.inf)
    finite = np.isfinite(arrest)
    z = arrest[finite]
    integral = z + np.expm1(-z)
    small = z < 1e-3
    u = z[small]
    integral[small] = u**2 * (1/2 + u * (-1/6 + u * (1/24 - u/120)))
    width[finite] = diffusion[finite] * cutoff_time[finite] * (integral / (4 * np.pi**2 * g[finite]))
    return width


def escape_for_width(width, a):
    y = (a / 2) / np.sqrt(width)
    outside_1d = erfc(y)
    return outside_1d * (2 - outside_1d)


def finite_time_predictions(shells, R, t, kappa, arrest, time_quad):
    """A circular Cooperon cutoff q_max=kappa/ell and a continuum box."""
    a = R + 0.5
    cutoff_time = 2 * shells.tau / kappa**2
    z = t / cutoff_time
    f, memory_average = time_kernel(z)
    c = 1 / (4 * np.pi**2 * shells.g)
    width = shells.diffusion * t
    diffusion = escape_for_width(width, a)
    v, weight = time_quad
    y = a / (2 * np.sqrt(width[:, None] * v))
    derivative = 2 * erf(y) * y * np.exp(-y**2) / np.sqrt(np.pi)
    memory = -np.expm1(-z[:, None] * (1 - v)) / (1 - v)
    one_loop = diffusion - c * np.sum(memory * derivative * weight, axis=1)

    running_g = shells.g - BETA_COEFFICIENT * f / 2
    stop = z >= arrest
    width[~stop] *= 1 - (c * memory_average)[~stop]
    if np.any(stop):
        width[stop] = late_clock(shells.diffusion, cutoff_time, shells.g, arrest)[stop]
    rg = escape_for_width(width, a)
    return diffusion, one_loop, rg, running_g


def grid(shells, kappa, time_quad):
    normalized = shells.weight / shells.weight.sum()
    arrest = arrest_ratio(shells.g)
    probabilities = {}
    diagnostics = {}
    for R in RADII:
        for t in TIMES:
            diffusion, one_loop, rg, running_g = finite_time_predictions(shells, R, t, kappa, arrest, time_quad)
            probabilities[R, t] = normalized @ np.array([diffusion, one_loop, rg]).T
            if kappa != 1:
                continue
            # Conservative indicators, not necessary-and-sufficient conditions.
            long_time = t >= 8 * shells.tau
            coarse_box = R + 0.5 >= 2 * shells.ell
            metallic = running_g > 1
            late_metal = long_time & metallic
            diagnostics[R, t] = (normalized @ long_time, normalized @ late_metal,
                                 normalized @ (late_metal & coarse_box),
                                 normalized @ (one_loop < 0), normalized @ (running_g <= 0))
        plateau = late_clock(shells.diffusion, 2 * shells.tau / kappa**2, shells.g, arrest)
        probabilities[R, np.inf] = (np.nan, np.nan, normalized @ escape_for_width(plateau, R + 0.5))
    return probabilities, diagnostics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--nodes', type=int, default=2048, help='clean DOS nodes per half-band')
    parser.add_argument('--energy-nodes', type=int, default=384, help='SCBA nodes per half-band')
    parser.add_argument('--time-nodes', type=int, default=192, help='one-loop time-convolution nodes')
    parser.add_argument('--suffix', default='', help='suffix for all CSV outputs')
    args = parser.parse_args()

    variants = ('diffuson', 'one_loop', 'rg_clock')
    results = []
    diagnostics = []
    representative = []
    spectral_summary = []
    temporal_nodes, temporal_weights = roots_legendre(args.time_nodes)
    u = (1 + temporal_nodes) / 2
    time_quad = (u**2, temporal_weights * u)
    for W in DISORDERS:
        start = perf_counter()
        shells = solve_shells(W, args.nodes, args.energy_nodes)
        weights = shells.weight / shells.weight.sum()
        center_data = solve_shells(W, args.nodes, 1, [0, 2, 3.8, 3.99])
        for x, E, nu, tau, D, ell, g in zip(center_data.effective_energy, center_data.energy, center_data.density,
                                           center_data.tau, center_data.diffusion, center_data.ell, center_data.g):
            representative.append((W, x, E, nu, tau, D, ell, g, 2 * np.pi**2 * g / np.log(10)))
        onsets = np.flatnonzero(np.diff(shells.g > 1))
        crossings = [str(shells.energy[i] + (1 - shells.g[i]) * (shells.energy[i + 1] - shells.energy[i])
                         / (shells.g[i + 1] - shells.g[i])) for i in onsets]
        by_cutoff = {cutoff: grid(shells, cutoff, time_quad) for cutoff in (0.5, 1, 2)}
        central, grid_checks = by_cutoff[1]
        wall = perf_counter() - start
        spectral_summary.append((W, shells.weight.sum(), shells.edge, shells.g.max(), weights @ (shells.g > 1),
                                 ';'.join(crossings), wall))
        rows = 3 * len(RADII) * len(TIMES) + len(RADII)
        print(f'W={W:g} wall={wall:.3f}s SCBA mass={shells.weight.sum():.10f} support=±{shells.edge:.6f} '
              f'peak_g={shells.g.max():.6f} weight_g>1={weights @ (shells.g > 1):.6f}', flush=True)
        for (R, t), probabilities in central.items():
            for i, (variant, p) in enumerate(zip(variants, probabilities)):
                if np.isnan(p):
                    continue
                cutoff_range = [by_cutoff[k][0][R, t][i] for k in (0.5, 1, 2)]
                notes = 'SCBA variance only;continuum box'
                if variant != 'diffuson':
                    notes += f';cutoff=1/ell;cutoff_spread={max(cutoff_range)-min(cutoff_range):.5g}'
                if t == np.inf:
                    notes += ';arrest_closure'
                results.append(('M13_susy', variant, 'uniform', W, R, 'A', f'{t:g}', f'{p:.12g}', '', '',
                                'heuristic', f'{wall / rows:.6g}', notes))
            if t != np.inf:
                diagnostics.append((W, R, t, *grid_checks[R, t],
                                    *by_cutoff[0.5][0][R, t][1:], *by_cutoff[2][0][R, t][1:]))

    csv_outputs = {
        'results': (HEADER, results),
        'diagnostics': ('W,R,t,mass_t_ge_8tau,mass_late_g_gt_1,mass_late_g_gt_1_coarse_box,'
                        'mass_one_loop_negative_esc,mass_rg_arrested,one_loop_kappa_0.5,rg_kappa_0.5,'
                        'one_loop_kappa_2,rg_kappa_2', diagnostics),
        'shells': ('W,x,E,nu,tau,D0,ell,g0,log10_xi_over_ell_extrapolated', representative),
        'spectral_summary': ('W,mass,E_edge,peak_g,mass_g_gt_1,E_crossings_g_eq_1,wall_s', spectral_summary),
    }
    for name, (header, rows) in csv_outputs.items():
        with open(f'{name}{args.suffix}.csv', 'w', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(header.split(','))
            writer.writerows(rows)


if __name__ == '__main__':
    main()
