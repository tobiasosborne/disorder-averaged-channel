"""Combine results, cross-check baselines, and generate the benchmark report."""
from fractions import Fraction
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from pathlib import Path
import math
import re

from shared import BENCH, COLUMNS, W_GRID, index, read, save
from dressed import BORN_MOMENT_ORDER, ETA


def f(x, digits=4):
    return '—' if x is None else f'{float(x):.{digits}g}'


def number(row, field='P_esc'):
    return float(row[field])


def note(row, key):
    value = re.search(rf'(?:^|, ){key}=([^,]+)', row['notes'])
    return float(value.group(1))


def with_variant(rows, variant):
    return index(r for r in rows if r['variant'] == variant)


def interval(row):
    precision = Decimal('0.00000001')
    lo = Decimal(row['lo']).quantize(precision, rounding=ROUND_FLOOR)
    hi = Decimal(row['hi']).quantize(precision, rounding=ROUND_CEILING)
    return f'[{lo}, {hi}]'


def table(headers, rows):
    return '\n'.join('|' + '|'.join(str(cell) for cell in row) + '|'
                     for row in (headers, ('---',)*len(headers), *rows))


def frontier(data, ref, w, radii, criterion, tolerance):
    passed = []
    times = sorted({t for ww, r, t in data if ww == w and r in radii})
    for t in times:
        if criterion == 'reference':
            if not all((w, r, t) in ref for r in radii):
                continue
            errors = [abs(number(data[w,r,t])-number(ref[w,r,t])) for r in radii]
        else:
            errors = [note(data[w,r,t], criterion) for r in radii]
        if max(errors) > tolerance:
            break
        passed.append(t)
    return max(passed) if passed else None


def error_through(data, ref, w, t, radii):
    return max(abs(number(row)-number(ref[ww,r,tt]))
               for (ww,r,tt),row in data.items()
               if ww==w and r in radii and tt<=t and (ww,r,tt) in ref)


def group_rows(letter, file):
    combined = []
    for w in W_GRID:
        combined.extend(read(f'{letter}{w}_{file}.csv'))
    return combined


def volterra_factor(w, t):
    z = w*w*t*t/12
    term = total = 1.
    for n in range(1, max(120, int(4*math.sqrt(z)))+1):
        term *= z/(n*n)
        total += term
    return total


def a_report(text, variants, ref):
    ah, ac = [variants[v] for v in ('A_exact_low_hops','A_clean_control')]
    aw = (1, 4, 16)
    af = {w: frontier(ah, ref, w, (0,), 'indicator99', .01) for w in aw}
    acf = {w: frontier(ac, ref, w, (0,), 'indicator99', .01) for w in aw}
    ideal = {w: frontier(ah, ref, w, (0,), 'ideal_hw99', .01) for w in aw}
    path_dir = BENCH/'methods/M15_path_mc'
    previous = {}
    for w in aw:
        rows = read(path_dir/f'frontier_{w}_0.csv')
        fitted = path_dir/f'fitted_{w}_0.csv'
        if fitted.exists():
            rows.extend(read(fitted))
        previous[w] = max(number(r,'t') for r in rows if number(r,'eb') <= .01)
    m15_ref = index(read(path_dir/'reference_check.csv'))
    diag = read('A_orders.csv')
    orders = {(int(r['W']), float(r['t']), int(r['hops'])): r for r in diag}
    m04_windows = read(BENCH/'methods/M04_time_series/windows.csv')
    m04_hop = {r['variant']: number(r, 't_star_lower') for r in m04_windows
               if r['R'] == '0' and r['W'] == '1'
               and Fraction(r['width_target']) == Fraction('0.001')}
    text['A_FRONTIER'] = table(
        ('W', 'Hybrid P_esc at t=1', 'M01 at t=1', 'Hybrid indicator at t=1',
         'Clean / hybrid last t within .01', 'Hybrid ideal Hoeffding last t within .01',
         'M15 last t at .01', 'Hybrid indicator at t=2'),
        [(w, f(number(ah[w,0,1])), f(number(ref[w,0,1])),
          f(note(ah[w,0,1], 'indicator99')), f'{f(acf[w])} / {f(af[w])}',
          f(ideal[w]), f(previous[w]), f(note(ah[w,0,2], 'indicator99'))) for w in aw])
    text['A_SIGN'] = (
        'Within an order the sign is the signed phase mean divided by its estimated absolute mean. '
        'The all-order sign uses the independent M01 return probability as its numerator '
        'because the sampled sum can be noise-dominated. Its denominator is the sampled '
        'absolute hopping mass including the order-zero term.\n\n' +
        table(('W', 't', 'h=12 sign', 'h=22 sign', 'h=48 sign', 'Absolute mass',
               'All-order sign using M01'),
              [(w,t,*(f(number(orders[w,t,h], 'coefficient_sign')) for h in (12,22,48)),
                f(note(ah[w,0,t], 'abs_mass')),
                f((1-number(ref[w,0,t]))/note(ah[w,0,t], 'abs_mass')))
               for w in aw for t in (1,2,4,8)]) +
        f"\n\nThe two-hop phase mean agrees with independent simplex integration to "
        f"{f(note(ah[1,0,1], 'h2_max_error'))} at worst "
        f"({f(note(ah[1,0,1], 'h2_max_zscore'))} estimated standard errors). "
        "The independently summed clean orders agree with the Bessel return within the "
        "asserted tolerance on the short-time check.")
    max_h = max(int(r['hops']) for r in diag)
    a_m04 = (
        f" M04's deterministic width-0.001 results at W=1 reach t="
        f"{f(m04_hop['hopping_H16'])} for its hopping expansion and "
        f"{f(m04_hop['moment_chebyshev_N22'])} for its moment re-expansion.")
    text['A_VERDICT'] = (
        f"**Verdict.** Analytic low orders plus stochastic high orders move the empirical "
        f"window at this error target, with weak-disorder reach t={f(af[1])} "
        f"versus t={f(acf[1])} for the clean control alone.{a_m04} The error targets "
        "and the probabilistic status differ between these comparisons. The hybrid "
        "matches M15's observed time reach at weak and mid disorder. M15 reaches "
        "farther at strong disorder in its highest-throughput variant. The high-order cap "
        f"of {max_h} leaves a severe sign problem. Individual orders can retain a "
        "stable sign even where their sum is unusable, in line with M15. "
        f"The analytic hopping tail bound at t=8 is about {f(note(ah[1,0,8], 'tail'),5)}. "
        f"At W=1 and t={f(af[1])}, the hybrid gives {f(number(ah[1,0,af[1]]), 7)} "
        f"against {f(number(m15_ref[1,0,af[1]]), 7)} in M15's independent "
        "Chebyshev check.")
    wall = number(next(iter(ah.values())),'wall_s')
    project = lambda t: wall*(note(ah[1,0,t],'indicator99')/.01)**2
    cost = (
        f"A used {f(wall)} s for the shared sweep through order {max_h}. At W=1, "
        f"scaling the same allocation to a 0.01 indicator gives {f(project(2))} s at t=2 "
        f"and {f(project(4))} s at t=4. This projection keeps the measured variance per trial "
        "and excludes gains from new controls.")
    trust = (
        "The hybrid's last tested contiguous times with a 0.01 normal indicator are "
        f"{', '.join(f't={f(af[w])} at W={w}' for w in aw)}. "
        "The ideal-sampling Hoeffding windows in the table are more conservative.")
    print('A hybrid frontiers', af, flush=True)
    return cost, trust


def b_report(text, variants, ref, rows):
    bw = {(r['variant'],int(r['order']),int(r['W']),int(r['R']),float(r['target'])): r
          for r in read('B_windows.csv')}

    def window(v,n,w):
        return number(bw[v,n,w,0,.001], 'Wt')

    text['B_WINDOWS'] = (
        f'The Born regularization uses eta={ETA} and clean moments through degree '
        f'{BORN_MOMENT_ORDER}. Largest tested lower endpoints for continuous Wt at R=0 under a symmetric '
        'absolute-error budget of 0.001, before physical clipping.\n\n' +
        table(('W','Bare 2','Dispersive 2','Damped 2','Bare 4','Dispersive 4','Damped 4'),
              [(w,*(f'{window(v,n,w):.6f}' for n in (2,4)
                     for v in ('B_bare','B_dressed','B_damped')))
               for w in W_GRID]))
    b4, bb, damped = [variants[v] for v in ('B_dressed4','B_bare4','B_damped4')]
    m05 = with_variant(read(BENCH/'methods/M05_disorder_pt/results.csv'), 'dyson_W4')
    check_diffs = []
    for key in b4.keys() & m05.keys():
        baseline = m05[key]
        if baseline['lo']:
            for row in (b4[key], damped[key]):
                assert max(number(row,'lo'),number(baseline,'lo')) <= min(
                    number(row,'hi'),number(baseline,'hi'))
        if key[2] <= .5:
            check_diffs.append(abs(number(bb[key])-number(baseline)))
    text['B_POINTS'] = (
        table(('W','R','t','Dispersive quartic estimate','Dispersive enclosure','M01','Bare enclosure'),
              [(w,r,t,f(number(b4[w,r,t]),6),interval(b4[w,r,t]),
                f(number(ref[w,r,t]),6),interval(bb[w,r,t]))
               for w,r,t in ((1,0,.5),(1,0,1),(4,0,.25),(16,0,.25),(1,3,1),(1,10,2))])
        + f"\n\nThe largest matched bare-quartic discrepancy from M05 at t≤0.5 "
          f"is {f(max(check_diffs))}. Dressed and M05 deterministic intervals intersect "
          f"on every shared certified quartic cell.")
    b1, b16 = [window('B_dressed',4,w) for w in (1,16)]
    text['B_VERDICT'] = (
        f"**Verdict.** The quartic dressed Wt window drops from {f(b1)} at W=1 to "
        f"{f(b16)} at W=16, while the matched bare window is "
        f"{f(window('B_bare',4,16))} at W=16. Including Born damping lowers the W=16 "
        f"window further to {f(window('B_damped',4,16))}. This leaves the wave-one "
        "certificate frontier in place. The absolute unitary stopping bound retains "
        "counterterm words of lower physical length and grows faster even when the "
        "point agrees with the reference.")
    wall = sorted(number(row,'wall_s') for row in rows)
    cost = (f"B took a median {f(1000*wall[len(wall)//2])} ms per evaluated cell "
            "after loading the immutable M04 coefficients. The cost of the original "
            "coefficient enumeration sits upstream.")
    trust = (
        f"The dressed R=0 quadratic Wt window at absolute error 0.001 spans "
        f"{f(window('B_dressed',2,16))} to {f(window('B_dressed',2,1))} over the tested "
        f"disorder strengths. Its quartic counterpart spans {f(b16)} to {f(b1)}. "
        "The CSV gives the full intervals and box-specific tests.")
    print('B quartic Wt window', b1, b16, flush=True)
    return cost, trust


def c_report(text, variants, ref):
    c1,c4 = [variants[f'C_TCL2_m{m}'] for m in (1,4)]
    diag = group_rows('C','refinement')
    m08 = with_variant(read(BENCH/'methods/M08_tcl_master/results.csv'),'TCL2')

    def negativity(data, w):
        values = [t for (ww,r,t),row in data.items()
                  if ww == w and r == 0 and note(row,'min_site') < -1e-5]
        return f(min(values)) if values else '—'

    matched = max(abs(number(c1[k])-number(m08[k]))
                  for k in c1.keys() & m08.keys() if k[2] <= 1)
    cclean = number(diag[0],'clean_check')
    cfront = {(m,w):frontier(data,ref,w,(0,3),'reference',.01)
              for m,data in ((1,c1),(4,c4)) for w in W_GRID}
    text['C_RESULTS'] = (
        table(('W','m=1 / 4 max error t≤1','m=1 / 4 max error t≤2',
               'm=1 / 4 end at .01','m=1 / 4 first t with min site < −1e−5'),
              [(w,*(f'{f(error_through(c1,ref,w,t,(0,3)))} / {f(error_through(c4,ref,w,t,(0,3)))}'
                    for t in (1,2)),
                f'{f(cfront[1,w])} / {f(cfront[4,w])}',
                f'{negativity(c1,w)} / {negativity(c4,w)}') for w in W_GRID]) +
        f"\n\nThe open-lattice clean check has max error {f(cclean)}. "
        f"The unconditioned calculation agrees with M08 within {f(matched)} through t=1 "
        "over both radii. Compare the finite-size changes at stronger disorder and later times.\n\n" +
        table(('W','t','M01 R=0','m=1','m=2','m=4','m=8','m=4 size change'),
              [(w,t,f(number(ref[w,0,t])),
                *(f(number(variants[f'C_TCL2_m{m}'][w,0,t])) for m in (1,2,4,8)),
                f(note(c4[w,0,t],'size_change')))
               for w in (4,16) for t in (1,2,4)]))
    text['C_VERDICT'] = (
        f"**Verdict.** For W=4, the joint two-radius accuracy window ends at "
        f"t={f(cfront[1,4])} for plain TCL2 and t={f(cfront[4,4])} for four bins. "
        f"For W=16, the corresponding endpoints are {f(cfront[1,16])} and "
        f"{f(cfront[4,16])}. Keeping the origin label changes central escape "
        "while leaving the disorder at other sites unconditioned. At W=8, the four-bin "
        f"error at t=1 is {f(error_through(c4,ref,8,1,(0,3)))} across the two radii, "
        f"close to the 0.01 cutoff relative to the reference standard error "
        f"{f(number(ref[8,0,1],'stderr'))} at R=0. Positivity and size diagnostics "
        "still degrade at strong disorder.")
    walls = {int(r['side']):number(r,'wall_s') for r in diag
             if (r['W'],r['bins'],r['dt'],r['t'],r['R'])==('4','4','0.0625','4.0','0')}
    cost = (
        f"C took {', '.join(f'{f(wall)} s at L={side}' for side,wall in sorted(walls.items()))} "
        "for the four-bin W=4 run to t=4 at a common step. Doubling lattice side and "
        f"time horizon at fixed step gives an upper-cost scaling factor of order {2**7} "
        "for the dense operations.")
    trust = (
        "With four bins and the 0.01 criterion across both radii the endpoints are "
        f"{', '.join(f'{f(cfront[4,w])} at W={w}' for w in W_GRID)} "
        "on the tested grid.")
    print('C frontiers', cfront, flush=True)
    return cost,trust


def normalized_kbe(raw, refinements):
    """Enforce the continuum Ward trace before Richardson extrapolation."""
    data = {(int(r['W']),int(r['R']),float(r['t']),int(r['side']),float(r['dt'])):r
            for r in refinements if r['solver']=='kbe'}
    rows, same_torus = [], {}
    for k,row in raw.items():
        dt = 1/64 if k[2] <= 2 else 1/32

        def corrected(side, step):
            point = data[k+(side,step)]
            defect = number(point,'mass')
            return (number(point)+defect)/(1+defect)

        fine = corrected(24,dt)
        change = fine-corrected(24,2*dt)
        same_torus[k] = fine+change/3
        volume = corrected(32,1/32)-corrected(24,1/32)
        rows.append(dict(row, variant='D_SCBA_kbe_trace_normalized',
                         P_esc=same_torus[k]+volume,
                         notes=f'Ward trace normalization before extrapolation, '
                               f'normalized step change={change:.8g}, '
                               f'normalized size change={volume:.8g}'))
    return rows, same_torus


def d_report(text, variants, ref, corrected_same_torus, refine):
    dk,dg = [variants[f'D_SCBA_{solver}'] for solver in ('kbe_trace_normalized','gkba')]
    diag = group_rows('D','diagnostics')
    ka = {(int(r['W']),int(r['R']),float(r['t'])):r for r in diag if r['solver']=='kbe'}
    ga = {(int(r['W']),int(r['R']),float(r['t'])):r for r in diag if r['solver']=='gkba'}
    m06 = with_variant(read(BENCH/'methods/M06_cpa_ladder/results.csv'),'cpa_ladder')
    am = {(int(r['W']),float(r['t'])):r for r in read(
          BENCH/'methods/M06_cpa_ladder/return_amplitude.csv')}
    m06_amp = max(abs(number(row,'retarded_local')-number(am[w,t],'scba'))
                  for (w,r,t),row in ka.items() if r==0 and t <= 4)
    raw_match = max(abs(number(row,'time_domain_same_torus')-number(row,'freq_scba'))
                    for row in ka.values())
    dmatch = max(abs(corrected_same_torus[key]-number(row,'freq_scba'))
                 for key,row in ka.items())
    m06match = max(abs(number(row,'freq_cpa')-number(m06[key]))
                   for key,row in ka.items() if key in m06 and key[2]<=4)
    same_torus = {w:max(abs(corrected_same_torus[ww,r,t]-number(row,'freq_scba'))
                       for (ww,r,t),row in ka.items() if ww==w and t<=4) for w in W_GRID}
    closure = {key:abs(corrected_same_torus[key]-number(ga[key],'time_domain_same_torus'))
               for key in ga}
    gdiff = {w:max(error for (ww,_,_),error in closure.items() if ww==w) for w in W_GRID}
    fronts = {(v,w):frontier(data,ref,w,(0,3,10),'reference',.01)
              for v,data in (('kbe',dk),('gkba',dg)) for w in W_GRID}
    text['D_RESULTS'] = (
        table(('W','Max normalized time/contour SCBA diff t≤4','Max same-torus GKBA increment through t=4',
               'KBE / GKBA max M01 error t≤1','KBE / GKBA last t within .01'),
              [(w,f(same_torus[w]),f(gdiff[w]),
                f'{f(error_through(dk,ref,w,1,(0,3,10)))} / {f(error_through(dg,ref,w,1,(0,3,10)))}',
                f'{f(fronts["kbe",w])} / {f(fronts["gkba",w])}') for w in W_GRID])
        + f"\n\nThe largest same-torus SCBA two-particle difference over all tested times is "
          f"{f(raw_match)} before trace normalization and {f(dmatch)} after. "
          f"The raw time-grid local retarded amplitudes differ from M06 SCBA by at "
          f"most {f(m06_amp)} through t=4. Re-running M06's CPA with the small torus "
          f"and test contour differs from its published CPA by at most {f(m06match)} through t=4. "
          f"The Newton solver's maximum difference from a direct causal discrete recursion "
          f"is {f(number(diag[0],'discrete_check'))}. Its clean Bessel check is "
          f"{f(number(diag[0],'clean_check'))}. The maximum two-time Ward defect at "
          f"the L=24 fine step is {f(max(number(row,'two_time_ward_max') for row in ka.values()))}. "
          f"At W=1, R=10 and t=8, increasing the torus size from 24 to 32 changes the result "
          f"by {f(number(ka[1,10,8],'size_change'))} even though the same-torus contour check agrees.\n\n"
        + table(('W','R','t','Time SCBA','M06 CPA','Time GKBA','M01'),
                [(w,r,t,f(number(dk[w,r,t])),f(number(m06[w,r,t])),
                  f(number(dg[w,r,t])) if (w,r,t) in dg else '—',f(number(ref[w,r,t])))
                 for w,r,t in ((1,10,8),(4,0,2),(4,3,4),(16,0,1),(16,0,4),(16,3,8))]))
    worst_g = max(closure, key=closure.get)
    text['D_VERDICT'] = (
        f"**Verdict.** Matching SCBA across the two formulations isolates errors of the effective "
        f"model from numerical errors. The largest GKBA increment, "
        f"{f(closure[worst_g])}, occurs at "
        f"W={worst_g[0]}, R={worst_g[1]}, t={f(worst_g[2])}. Time-domain causality gives a "
        "residual-to-error argument for the same medium, while its growth factor leaves "
        "the wave-one conclusion unchanged on the tested intermediate times. At W=4, "
        f"R=3 and t=4, GKBA's discrepancy from M01 is "
        f"{f(abs(number(dg[4,3,4])-number(ref[4,3,4])))} versus "
        f"{f(abs(number(dk[4,3,4])-number(ref[4,3,4])))} for KBE. "
        "Here the closure partially compensates for SCBA's scalar-model bias.")
    times = {r['solver']:number(r,'wall_s') for r in refine
             if (r['W'],r['side'],r['dt'],r['t'],r['R'])==('4','24','0.03125','8.0' if r['solver']=='kbe' else '4.0','0')}
    ward = {v:max(abs(number(r,'mass_defect')) for r in diag if r['solver']==v)
            for v in ('kbe','gkba')}
    cost = (
        f"D took {f(times['kbe'])} s for KBE at W=4, "
        f"L=24, to t=8 with step 1/32. GKBA took {f(times['gkba'])} s to t=4. "
        f"The raw trace defects in the reporting runs were at most "
        f"{f(ward['kbe'])} and {f(ward['gkba'])}. The Volterra residual multiplier "
        f"at W=16 and t=4 is about {f(volterra_factor(16,4))} and at t=8 "
        f"about {f(volterra_factor(16,8))}.")
    end = ', '.join(f'{f(fronts["kbe",w])} at W={w}' for w in W_GRID)
    trust = (
        f"With SCBA KBE and the 0.01 criterion across all radii the endpoints are {end}. "
        "The contour agreement concerns the approximation and supplies no independent scalar "
        "Anderson error certificate.")
    print(f'D frontiers {fronts}, same-model max {dmatch:.5g}, GKBA increment {max(gdiff.values()):.5g}')
    return cost,trust


def main():
    a,b = read('A_results.csv'),read('B_results.csv')
    d = group_rows('D','results')
    refine = group_rows('D','refinement')
    normalized, corrected_same_torus = normalized_kbe(with_variant(d,'D_SCBA_kbe'),refine)
    results = a+b+group_rows('C','results')+d+normalized
    assert all(list(row) == COLUMNS for row in results)
    assert len({(row['variant'],row['W'],row['R'],row['t']) for row in results}) == len(results)
    assert all(math.isfinite(number(row)) for row in results)
    for row in results:
        if row['bound_type'] == 'rigorous':
            assert 0. <= number(row,'lo') <= number(row,'hi') <= 1.
        else:
            assert row['lo'] == row['hi'] == ''
    save('results.csv', results, COLUMNS)
    ref = index(read(BENCH/'reference/reference.csv'))
    variants = {v:with_variant(results,v) for v in {r['variant'] for r in results}}
    text = {}
    sections = (a_report(text,variants,ref), b_report(text,variants,ref,b),
                c_report(text,variants,ref), d_report(text,variants,ref,corrected_same_torus,refine))
    text['COSTS'] = '\n'.join(f'- {cost}' for cost,_ in sections)
    labels = ('A, numerical indicators','B, rigorous','C, empirical','D, empirical')
    text['TRUST'] = '\n'.join(f'- **{label}.** {trust}'
                              for label,(_,trust) in zip(labels,sections))
    regimes = [('weak',(1,2)),('mid',(4,)),('strong',(8,16))]
    time_groups = (lambda t:t<=1, lambda t:1<t<=16, lambda t:t>=32)
    main_variants = ('A_exact_low_hops','B_dressed2','B_dressed4','B_damped4','C_TCL2_m1','C_TCL2_m4',
                     'D_SCBA_kbe','D_SCBA_kbe_trace_normalized','D_SCBA_gkba')
    entries = []
    for v in main_variants:
        for disorder_name,ws in regimes:
            summary = []
            for in_group in time_groups:
                errors = [abs(number(row)-number(ref[key])) for key,row in variants[v].items()
                          if key in ref and key[0] in ws and in_group(key[2])]
                summary.append(f'{f(max(errors))} ({len(errors)})' if errors else '—')
            if any(cell!='—' for cell in summary):
                entries.append((v,disorder_name,*summary))
    text['REGIMES'] = ('Each cell gives the maximum absolute discrepancy (number of matched cells). '
                       'Unstable raw estimates are included. Absolute agreement can conceal '
                       'poor relative accuracy when escape is very small.\n\n' +
                       table(('Variant','W regime','Short','Intermediate','Long'),entries))
    template = Path('report_template.md').read_text()
    for name,value in text.items():
        template = template.replace(f'@@{name}@@',value)
    assert '@@' not in template
    Path('REPORT.md').write_text(template)
    print(f'{len(results)} benchmark rows.')


if __name__ == '__main__':
    main()
