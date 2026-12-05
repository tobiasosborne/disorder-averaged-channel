"""Joint field/stratum bootstrap, exact-window diagnostics, and paper tables."""
import argparse
import csv
import json

from run import CELLS, LOG_TIME, NT, PLAIN_INDEX, RAW, ROOT, rng_for, targeted_fields

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import solve_triangular

FIG = ROOT / 'fig'
FRACTIONS = np.array([.1, .25, .5, .75, .9])
BRIDGE = np.array([1.07094201, 1.21812767, 1.41276228, 1.64021446, 1.87015702])
MODELS = ['log', '1/3', '1/2', '1']


def load(label, method, paired):
    groups = {}
    for path in sorted(RAW.glob(f'{label}_{method}_*.npz')):
        _, _, stratum, first, count, has_pair = path.stem.split('_')
        if paired and has_pair != '1':
            continue
        with np.load(path) as piece:
            if not np.array_equal(piece['log_time'], LOG_TIME):
                raise ValueError(f'Time grid mismatch in {path.name}')
            group = groups.setdefault(int(stratum), {})
            arrays = piece['fields']
            if method == 'plain' and 'half_plane_directions' not in piece:
                # Early archives summed the four rotated masks with factor 1/2.
                arrays[:, :, 0] *= .5
            if len(arrays) != int(count):
                raise ValueError(f'Block length mismatch in {path.name}')
            if method == 'plain':
                plane = arrays[:, :, 0, :, NT+1]
                square = arrays[:, :, 1, :, NT+1]
                if np.any(plane < square / 4 - 1e-14) or np.any(plane > square / 2 + 1e-14):
                    raise ValueError(f'Inconsistent ordinary masks in {path.name}')
            meta = piece['meta']
            if method == 'tilt' and 'path_denominator' not in piece:
                # Earlier files use the weight conditional on the drawn path.
                sigma, side, cross_side, dmax, _, _ = CELLS[label]
                for i, (r, k, _, weight) in enumerate(meta):
                    if k == 0 or weight == 0:
                        continue
                    rng = rng_for(label, method, int(stratum), int(first) + i)
                    rr, kk, _, _, _, balance = targeted_fields(
                        rng, sigma, dmax, int(stratum), max(side, cross_side)//2, method)
                    if (rr, kk) != (r, k):
                        raise ValueError(f'Seed replay mismatch in {path.name}')
                    arrays[i] *= balance / weight
                    meta[i, 3] = balance
            for i, row in enumerate(zip(arrays, piece['controls'], meta)):
                sample = int(first) + i
                if sample not in group or len(row[0]) > len(group[sample][0]):
                    group[sample] = row
    if not groups or method != 'plain' and len(groups) != CELLS[label][3] + 1:
        return []
    batches = []
    size_count = 2 if paired else 1
    for _, group in sorted(groups.items()):
        rows = [group[i] for i in sorted(group)]
        fields, controls, meta = zip(*rows)
        batches.append((np.stack([f[:size_count] for f in fields]),
                        np.stack([c[:size_count] for c in controls]), np.stack(meta)))
    return batches


def multiplicities(r, k, dmax):
    d = np.arange(1, dmax+1)
    reach_r, reach_k = r[:, None] >= d, k[:, None] >= d
    plane = np.where(k[:, None] == 0, reach_r,
                     np.where(k[:, None] == r[:, None], 2*reach_r, 2*(reach_r + reach_k.astype(int))))
    square = np.where(((k == 0) | (k == r))[:, None], 4, 8) * reach_r
    return np.stack((plane, square), axis=1)


def ensemble(label, method, paired, draws, rng):
    groups = load(label, method, paired)
    if not groups:
        return None
    mean = boot = total_square = largest = None
    clock_min = phase_min = float('inf')
    worst_residual = 0.
    stratum_counts = []
    dmax = CELLS[label][3] if method == 'plain' else CELLS[label][1] // 2
    for fields, control, meta in groups:
        if method != 'plain':
            coeff = multiplicities(meta[:, 0], meta[:, 1], dmax)
            fields = fields[:, :, None, None, :] * coeff[:, None, :, :, None]
        n = len(fields)
        stratum_counts.append(n)
        clock_min = min(clock_min, float(np.min(control[..., 0])))
        phase_min = min(phase_min, float(np.min(control[..., 1])))
        denom = fields[..., NT+1]
        worst_residual = max(worst_residual, float(np.max(
            abs(fields[..., NT+3]) / np.where(denom > 1e-250, denom, np.inf))))
        contribution = denom / n
        m = fields.mean(axis=0)
        s = (contribution ** 2).sum(axis=0)
        l = contribution.max(axis=0)
        counts = rng.multinomial(n, np.full(n, 1/n), size=draws)
        b = (counts @ fields.reshape(n, -1) / n).reshape(draws, *fields.shape[1:])
        if mean is None:
            mean, boot, total_square, largest = m, b, s, l
        else:
            mean += m
            boot += b
            total_square += s
            largest = np.maximum(largest, l)
    return dict(mean=mean, boot=boot, ess=mean[..., NT+1] ** 2 / total_square,
                largest=largest / mean[..., NT+1], clock_min=clock_min,
                phase_min=phase_min, worst_residual=worst_residual, counts=stratum_counts,
                use=PLAIN_INDEX if method == "plain" else np.arange(NT), method=method)


def extract(data, use, step=1):
    use = use[::step]
    fractions = data[..., use] / data[..., NT+1, None]
    clock = LOG_TIME[use]
    above = fractions[..., None, :] >= FRACTIONS[:, None]
    index = np.argmax(above, axis=-1)
    ll = np.maximum(index - 1, 0)
    last = np.take_along_axis(fractions[..., None, :], ll[..., None], axis=-1)[..., 0]
    first = np.take_along_axis(fractions[..., None, :], index[..., None], axis=-1)[..., 0]
    denominator = np.where(index > 0, first - last, np.nan)
    location = clock[ll] + (clock[index] - clock[ll]) * (FRACTIONS - last) / denominator
    repeats = np.count_nonzero(above[..., 1:] & ~above[..., :-1], axis=-1)
    return location, fractions, repeats


def quantiles(samples):
    return np.nanquantile(samples, [.025, .975], axis=0).transpose(*range(1, samples.ndim), 0)


def summarize(data, side_index=0):
    mean = data['mean'][side_index]
    boot = data['boot'][:, side_index]
    pt = mean[..., NT+1]
    bt = boot[..., NT+1]
    use = data['use']
    seconds, curves, repeats = extract(mean, use)
    b_seconds = extract(boot, use)[0]
    grid_shift = np.nanmax(abs(extract(mean, use, 2)[0] - seconds), axis=-1)
    stable = np.isfinite(b_seconds).mean(axis=0)
    se = bt.std(axis=0, ddof=1) / pt
    ess = data['ess'][side_index]
    plain = data['method'] == 'plain'
    count = data['counts'][0]
    ess_min = min(50, .75 * count) if plain else 50
    share_max = max(.10, 2 / count) if plain else .10
    share = data['largest'][side_index]
    # The final trustworthy grid node is limited by the smallest phase cap.
    usable = use[LOG_TIME[use] <= np.log(data['phase_min'])][-1]
    y_end = LOG_TIME[usable]
    remainder = mean[..., NT+2] * np.exp(-y_end) / pt
    tail_boot = np.quantile(boot[..., NT+2] * np.exp(-y_end) / bt, .975, axis=0)
    upper = np.isfinite(seconds[..., -1]) & (seconds[..., -1] < y_end)
    return dict(plateau=pt, b_plateau=bt, y=seconds, b_y=b_seconds, curves=curves,
                repeats=repeats, grid_shift=grid_shift, stable=stable, se=se, ess=ess,
                share=share, remainder=remainder, tail_boot=tail_boot, y_end=y_end, grid=LOG_TIME[use],
                absolute_weight=mean[..., NT+4] / pt,
                usable=(se <= .15) & (ess >= ess_min) & (share <= share_max) & (remainder <= .01)
                       & (not plain or count >= 12)
                       & (np.min(stable, axis=-1) >= .99) & upper,
                min_gap=data['clock_min'], residual=data['worst_residual'])


def whiten(samples, shrink=.10):
    covariance = np.cov(samples, rowvar=False)
    covariance = (1-shrink)*covariance + shrink*np.diag(np.diag(covariance))
    covariance += 1e-12 * np.eye(len(covariance))
    return solve_triangular(np.linalg.cholesky(covariance), np.eye(len(covariance)), lower=True)


def compare(x, b, designs, shrink=.10):
    good = np.isfinite(b).all(axis=1)
    b = b[good]
    if len(b) < 80:
        return {}
    white = whiten(b, shrink=shrink)
    target = white @ x
    deltas = (b - b.mean(axis=0)) @ white.T
    sampled = b @ white.T
    choices, out = [], {}
    for name, design in designs.items():
        q = np.linalg.qr(white @ design, mode='reduced')[0]
        residual = target - q @ (q.T @ target)
        rss = residual @ residual
        noise = deltas - (deltas @ q) @ q.T
        null_rss = np.sum(noise**2, axis=1)
        sample_rss = np.sum((sampled - (sampled @ q) @ q.T)**2, axis=1)
        choices.append(sample_rss)
        coeff = np.linalg.lstsq(white @ design, target, rcond=None)[0]
        out[name] = dict(p=(1 + np.sum(null_rss >= rss)) / (len(b)+1), rss=rss,
                         coefficients=coeff.tolist())
    winners = np.argmin(choices, axis=0)
    for i, name in enumerate(designs):
        out[name]['win_share'] = float(np.mean(winners == i))
    return out


def fixed(values, samples, prediction):
    good = np.isfinite(samples).all(axis=1)
    samples = samples[good]
    if len(samples) < 80:
        return None
    white = whiten(samples)
    res = white @ (values - prediction)
    deviations = (samples - samples.mean(axis=0)) @ white.T
    return float((1 + (np.sum(deviations**2, axis=1) >= res @ res).sum()) / (len(samples)+1))



def free_power(d, values, bootstrap):
    good = np.isfinite(bootstrap).all(axis=1)
    bootstrap = bootstrap[good]
    if len(bootstrap) < 80:
        return None
    whitening = whiten(bootstrap)
    constant = whitening @ np.ones(len(d))
    constant /= np.linalg.norm(constant)
    exponents = np.linspace(-1.5, 1.5, 301)
    nonzero = exponents != 0
    features = np.empty((len(d), len(exponents)))
    features[:, nonzero] = np.expm1(np.log(d[:, None]) * exponents[nonzero]) / exponents[nonzero]
    features[:, ~nonzero] = np.log(d[:, None])
    bases = whitening @ features
    bases -= constant[:, None] * (constant @ bases)
    bases /= np.linalg.norm(bases, axis=0)
    responses = np.vstack([values, bootstrap]) @ whitening.T
    locations = exponents[np.argmax((responses @ bases) ** 2, axis=1)]
    return dict(estimate=locations[0], interval=np.quantile(locations[1:], [.025,.975]).tolist(),
                boundary_share=float(np.mean(abs(locations[1:]) == 1.5)))

def fit_cell(result, obs, label, size_mask=None):
    d_all = np.arange(1, result['y'].shape[1]+1)
    first_failure = np.flatnonzero(~result['usable'][obs])
    last = int(first_failure[0]) if len(first_failure) else len(d_all)
    outcomes = {'first_invalid': last+1}
    windows = [(4, last, ''), (7, last, ''), (4, last-1, ''), (2, last, '')]
    if size_mask is not None:
        size_failure = np.flatnonzero(~size_mask)
        size_last = int(size_failure[0]) if len(size_failure) else len(d_all)
        outcomes['last_volume_agreement_prefix'] = size_last
        if min(size_last, last) < last:
            windows.append((4, min(size_last, last), 'volume_'))
    loose = (result['se'][obs] <= .35) & (result['ess'][obs] >= 12)
    loose &= (result['share'][obs] <= .25) & (result['remainder'][obs] <= .01)
    loose &= (np.min(result['stable'][obs], axis=-1) >= .99)
    loose &= np.all(result['y'][obs] <= result['y_end'], axis=-1)
    failures = np.flatnonzero(~loose[3:])
    exploration_end = int(failures[0])+3 if len(failures) else len(d_all)
    if exploration_end > last:
        windows.append((4, exploration_end, 'exploratory_'))
    selections = {f'{prefix}{low}-{high}': np.arange(low-1, high)
                  for low, high, prefix in windows if high-low >= 2}
    precision_ids = np.flatnonzero(result['usable'][obs] & (d_all >= 4))
    if len(precision_ids) >= 3 and precision_ids[-1] >= last:
        selections['discontinuous_precision'] = precision_ids
    if CELLS[label][0] >= 12 and 'exploratory_4-8' not in selections and last < 8:
        selections['concentration_diagnostic_4-8'] = np.arange(3, 8)
    for name, ids in selections.items():
        d = d_all[ids]
        y = result['y'][obs, ids]
        b = result['b_y'][:, obs, ids]
        designs = dict(zip(MODELS, [np.column_stack((d**0, feature)) for feature in
                        (np.log(d), np.cbrt(d), np.sqrt(d), d)]))
        fits = [compare(y[:, f], b[:, :, f], designs) for f in range(5)]
        median_sensitivity = {str(shrink): compare(y[:, 2], b[:, :, 2], designs, shrink)
                              for shrink in (.025, .25)}
        f_idx = [0, 1, 3, 4]
        ratio = (y[:, f_idx] / y[:, 2, None]).ravel()
        boot_ratio = b[:, :, f_idx] / b[:, :, 2, None]
        affine = (y[:, 1:4] - y[:, :1]) / (y[:, -1:] - y[:, :1])
        b_affine = (b[:, :, 1:4] - b[:, :, :1]) / (b[:, :, -1:] - b[:, :, :1])
        bridge_affine = (BRIDGE[1:4] - BRIDGE[0]) / (BRIDGE[-1] - BRIDGE[0])
        ell = np.log(CELLS[label][0])
        expected = ell * np.sqrt(d[:, None]) * BRIDGE
        widths = (y[:, f_idx] - y[:, 2, None]).ravel()
        b_widths = b[:, :, f_idx] - b[:, :, 2, None]
        repeated = np.tile(np.eye(4), (len(d), 1))
        collapses = {label: repeated * np.repeat(factor, 4)[:, None] for label, factor in
                     [('translation', d**0), ('1/3', np.cbrt(d)), ('1/2', np.sqrt(d)), ('1', d)]}
        norm_designs = np.tile(np.eye(4), (len(d), 1))
        def unroll(values):
            return values.reshape(len(b), -1)
        outcomes[name] = dict(
            distances=d.tolist(), fits=fits, median_shrink=median_sensitivity,
            free_median_power=free_power(d, y[:,2], b[:,:,2]) if len(d) >= 5 else None,
            bridge_ratio_p=fixed(ratio, unroll(boot_ratio), np.tile((BRIDGE / BRIDGE[2])[f_idx], len(d))),
            affine_bridge_p=fixed(affine.ravel(), unroll(b_affine), np.tile(bridge_affine, len(d))),
            strict_bridge_p=fixed(y.ravel(), unroll(b), expected.ravel()),
            distance_independence=compare(ratio, unroll(boot_ratio), {'ratios': norm_designs}),
            width_collapse=compare(widths, unroll(b_widths), collapses))
    return outcomes


def paired_summary(paired, ref, large):
    small = summarize(paired, ref)
    big = summarize(paired, large)
    plateau = big['plateau'] / small['plateau'] - 1
    p_ci = quantiles(big['b_plateau'] / small['b_plateau'] - 1)
    dy = big['y'] - small['y']
    y_ci = quantiles(big['b_y'] - small['b_y'])
    equivalent = (p_ci[..., 0] > -.10) & (p_ci[..., 1] < .10)
    equivalent &= (y_ci[..., 2, 0] > -.35) & (y_ci[..., 2, 1] < .35)
    return plateau, p_ci, dy, y_ci, equivalent


def register_rows(label, result, paired, table):
    _, side, cross_side, _, _, _ = CELLS[label]
    dmax = result['plateau'].shape[-1]
    p_ci = quantiles(result['b_plateau'])
    time_ci = quantiles(result['b_y'])
    y = result['y']
    spread = (y[..., 4] - y[..., 0]) / y[..., 2]
    sample = result['b_y']
    spread_ci = quantiles((sample[..., 4] - sample[..., 0]) / sample[..., 2])
    if paired:
        shifts, shift_p_ci, time_shifts, shift_y_ci, equiv = paired
    for i, obs in enumerate(['Q', 'P']):
        for j in range(dmax):
            row = dict(status='SAMPLED', sigma=CELLS[label][0], obs=obs, d=j+1, side=side,
                       margin=side//2-j-1, plateau=result['plateau'][i,j],
                       p_lo=p_ci[i,j,0], p_hi=p_ci[i,j,1],
                       rel_se=result['se'][i,j], ess=result['ess'][i,j], max_share=result['share'][i,j],
                       log_time_end=result['y_end'], late_relative_bound=result['remainder'][i,j],
                       late_bound_boot_hi=result['tail_boot'][i,j],
                       abs_spectral_mass_over_plateau=result['absolute_weight'][i,j],
                       log_step_shift=result['grid_shift'][i,j], max_grid_crossings=max(result['repeats'][i,j]),
                       worst_crossing_availability=min(result['stable'][i,j]), precision=bool(result['usable'][i,j]),
                       profile_relative_width=spread[i,j] if j >= 2 else None,
                       profile_relative_width_lo=spread_ci[i,j,0] if j >= 2 else None,
                       profile_relative_width_hi=spread_ci[i,j,1] if j >= 2 else None,
                       paired_side=cross_side if paired else None,
                       size_delta=shifts[i,j] if paired else None,
                       size_lo=shift_p_ci[i,j,0] if paired else None,
                       size_hi=shift_p_ci[i,j,1] if paired else None,
                       size_agreement=bool(equiv[i,j]) if paired else False)
            for k, f in enumerate(['10','25','50','75','90']):
                row['logT_'+f] = y[i,j,k]
                row['logT_'+f+'_lo'] = time_ci[i,j,k,0]
                row['logT_'+f+'_hi'] = time_ci[i,j,k,1]
                row['size_logT_'+f] = time_shifts[i,j,k] if paired else None
                row['size_logT_'+f+'_lo'] = shift_y_ci[i,j,k,0] if paired else None
                row['size_logT_'+f+'_hi'] = shift_y_ci[i,j,k,1] if paired else None
            table.append(row)


def write_csv(path, rows):
    if rows:
        with path.open('w') as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)


def validate(label, primary, alternative, method):
    rows = []
    for obs, title in enumerate(['Q', 'P']):
        n = min(primary['y'].shape[1], alternative['y'].shape[1])
        y = primary['y'][obs,:n]
        a_y = alternative['y'][obs,:n]
        p = primary['plateau'][obs,:n]
        a_p = alternative['plateau'][obs,:n]
        b_p = primary['b_plateau'][:,obs,:n]
        a_b_p = alternative['b_plateau'][:,obs,:n]
        b_y = primary['b_y'][:,obs,:n]
        a_b_y = alternative['b_y'][:,obs,:n]
        p_diff = quantiles((b_p - b_p.mean(axis=0)) - (a_b_p - a_b_p.mean(axis=0)) + p - a_p)
        y_diff = quantiles((b_y - np.nanmean(b_y,axis=0)) - (a_b_y - np.nanmean(a_b_y,axis=0)) + y - a_y)
        for d in range(len(p)):
            row = dict(status='SAMPLED', sigma=CELLS[label][0], obs=title, d=d+1, comparison=method,
                       plateau=p[d], other_plateau=a_p[d], primary_ess=primary['ess'][obs,d],
                       other_ess=alternative['ess'][obs,d], primary_precision=bool(primary['usable'][obs,d]),
                       other_precision=bool(alternative['usable'][obs,d]),
                       diff_p=p[d]-a_p[d], dp_lo=p_diff[d,0], dp_hi=p_diff[d,1])
            for k,f in enumerate(['10','25','50','75','90']):
                row['diff_logT_'+f] = y[d,k]-a_y[d,k]
                row['diff_logT_'+f+'_lo'] = y_diff[d,k,0]
                row['diff_logT_'+f+'_hi'] = y_diff[d,k,1]
            rows.append(row)
    return rows


def figures(results):
    fig, axes = plt.subplots(len(results), 3, figsize=(12, 2.55*len(results)), squeeze=False)
    colors = plt.colormaps['viridis'](np.linspace(.12,.85,5))
    for row, (label, res) in enumerate(results.items()):
        d = np.arange(1, res['plateau'].shape[1]+1)
        a, b, c = axes[row]
        for k,f in enumerate(FRACTIONS):
            b.plot(d, res['y'][0,:,k], '.-', color=colors[k], label=f'{f:g}')
            interval = quantiles(res['b_y'][:,0,:,k])
            b.fill_between(d, interval[:,0], interval[:,1], color=colors[k], alpha=.12)
        for j, name in enumerate(['Half-plane', 'Square']):
            interval = quantiles(res['b_plateau'][:,j])
            a.semilogy(d, res['plateau'][j], '.-', label=name)
            a.fill_between(d, interval[:,0], interval[:,1], alpha=.15)
        bridge_grid = np.linspace(.4, 2.4, 220)
        z = bridge_grid * BRIDGE[2] * np.sqrt(3) / 2
        terms = np.arange(-30, 31)[:, None] ** 2 * z ** 2
        c.plot(bridge_grid, ((1 - 4*terms) * np.exp(-2*terms)).sum(axis=0),
               color='#16181d', lw=1.6, label='Bridge')
        distances = np.unique(np.linspace(3, len(d)-1, 4).astype(int))
        for color, j in zip(colors, distances):
            normalized_clock = res['grid'] / res['y'][0,j,2]
            mask = (normalized_clock >= .35) & (normalized_clock <= 2.5) & (res['grid'] <= res['y_end'])
            c.plot(normalized_clock[mask], res['curves'][0,j,mask], color=color,
                   ls='-' if res['usable'][0,j] else ':', label=f'$d={j+1}$')
            c.plot(res['y'][0,j] / res['y'][0,j,2], FRACTIONS, '.', color=color, ms=3)
        c.set_xlim(.4, 2.4)
        c.set_ylim(-.02, 1.09)
        c.legend(fontsize=8, loc='lower right', frameon=False, ncol=2)
        a.set_ylabel(f"$\\sigma/J={CELLS[label][0]:g}$")
        for ax in (a,b,c):
            ax.grid(alpha=.22)
    for ax, title in zip(axes[0], ['Escape plateau', 'Half-plane crossing log time', 'Median-normalized profile']):
        ax.set_title(title)
    axes[0,0].legend(fontsize=8, frameon=False)
    axes[0,1].legend(fontsize=8, frameon=False, ncol=3, loc='upper left')
    axes[-1,0].set_xlabel('$d$')
    axes[-1,1].set_xlabel('$d$')
    axes[-1,2].set_xlabel('$\\log(JT)/\\log(JT_{.5})$')
    fig.suptitle('SAMPLED Gaussian escape on open square patches', y=.999, fontsize=14)
    fig.tight_layout()
    fig.savefig(FIG/'profiles.png', dpi=165)
    plt.close(fig)



def control_figures(rows, validation):
    groups = sorted(set(r['sigma'] for r in rows))
    fig, axes = plt.subplots(len(groups), 2, figsize=(9, 2.4*len(groups)), squeeze=False)
    for i, sigma in enumerate(groups):
        panel = [r for r in rows if r['sigma'] == sigma and r['obs'] == 'Q' and r['paired_side']]
        if panel:
            pairs = [('size_delta', 'size_lo', 'size_hi', .1),
                     ('size_logT_50', 'size_logT_50_lo', 'size_logT_50_hi', .35)]
            for ax, (mean, low, high, tolerance) in zip(axes[i], pairs):
                d = np.array([r['d'] for r in panel])
                center = np.array([r[mean] for r in panel])
                lower = np.array([r[low] for r in panel])
                upper = np.array([r[high] for r in panel])
                ax.axhspan(-tolerance, tolerance, color='#99bfc6', alpha=.3)
                ax.axhline(0, color='#333333', lw=.8)
                ax.vlines(d, lower, upper, color='#39536f', lw=1.2)
                ax.plot(d, center, '.', color='#21354c')
                ax.grid(alpha=.2)
                ax.set_xlim(.5, max(d)+.5)
            axes[i,0].set_ylabel(f"$\\sigma/J={sigma:g}$\nsides {panel[0]['side']}, {panel[0]['paired_side']}")
    axes[0,0].set_title('Paired relative plateau change')
    axes[0,1].set_title('Paired median log-time change')
    for ax in axes[-1]:
        ax.set_xlabel('$d$')
    fig.suptitle('SAMPLED half-plane volume comparison', y=.999, fontsize=14)
    fig.tight_layout()
    fig.savefig(FIG/'volume.png', dpi=165)
    plt.close(fig)

    strong = sorted(set(r['sigma'] for r in validation))
    if not strong:
        return
    fig, axes = plt.subplots(len(strong), 2, figsize=(9, 3.2*len(strong)), squeeze=False)
    for i, sigma in enumerate(strong):
        primary = [r for r in rows if r['sigma'] == sigma and r['obs'] == 'Q']
        other = [r for r in validation if r['sigma'] == sigma and r['obs'] == 'Q']
        for ax, measure in zip(axes[i], ('plateau', 'ess')):
            ax.semilogy([r['d'] for r in primary], [r[measure] for r in primary], 'o-',
                        label='Path and endpoint')
            for mode in ('plain','endpoint'):
                sample = [r for r in other if r['comparison'] == mode]
                key = 'other_plateau' if measure == 'plateau' else 'other_ess'
                ax.semilogy([r['d'] for r in sample], [r[key] for r in sample], 'o--',
                            label={'plain': 'Ordinary Gaussian', 'endpoint': 'Endpoint only'}[mode])
            ax.grid(alpha=.2)
        axes[i,0].set_ylabel(f"$\\sigma/J={sigma:g}$")
    axes[0,0].legend(frameon=False, fontsize=9)
    axes[0,0].set_title('Half-plane plateau')
    axes[0,1].set_title('Effective contribution count')
    for ax in axes[-1]:
        ax.set_xlabel('$d$')
    fig.suptitle('SAMPLED validation across independent proposals', y=.999, fontsize=14)
    fig.tight_layout()
    fig.savefig(FIG/'sampling.png', dpi=165)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draws', type=int, default=1600)
    parser.add_argument('--labels', nargs='+', choices=list(CELLS), default=list(CELLS))
    args = parser.parse_args()
    rng = np.random.default_rng(413650)
    table, validation, results, summary = [], [], {}, {}
    for label in args.labels:
        main_method = 'plain' if CELLS[label][0] < 12 else 'tilt'
        data = ensemble(label, main_method, False, args.draws, rng)
        if not data:
            continue
        print(label, data['counts'], flush=True)
        region = summarize(data)
        results[label] = region
        paired = ensemble(label, main_method, True, args.draws, rng)
        size_controls = paired_summary(paired,0,1) if paired else None
        register_rows(label, region, size_controls, table)
        for other in ['plain', 'endpoint'] if main_method == 'tilt' else []:
            alt = ensemble(label, other, False, args.draws, rng)
            if alt:
                validation.extend(validate(label, region, summarize(alt), other))
        summary[label] = dict(counts=data['counts'], paired_counts=paired['counts'] if paired else None,
                              min_gap=region['min_gap'], max_grid_shift=float(np.nanmax(region['grid_shift'])),
                              max_residual=region['residual'],
                              Q=fit_cell(region,0,label,size_controls[-1][0] if paired else None),
                              P=fit_cell(region,1,label,size_controls[-1][1] if paired else None))
        np.savez(RAW/f'{label}_analysis.npz', **region, log_time=LOG_TIME[data['use']], fractions=FRACTIONS)
    write_csv(ROOT/'distances.csv', table)
    write_csv(ROOT/'validation.csv', validation)
    (ROOT/'fits.json').write_text(json.dumps(summary, indent=2, allow_nan=False) + '\n')
    if results:
        figures(results)
        control_figures(table, validation)


if __name__ == '__main__':
    main()
