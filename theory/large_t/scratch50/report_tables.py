"""Generate the tables and numerical paragraphs in REPORT50 from the CSV inputs."""
import csv
from math import exp, log, sqrt, sinh
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parent/'REPORT50.md'
TIMES = (1, 2, 4, 4.7, 6, 8, 16, 32, 64)
FRAMES = ('raw','centered','squeezed_raw','squeezed')

def load(filename):
    with (HERE/filename).open() as f:
        return list(csv.DictReader(f))

def select(rows, **kwargs):
    matched = [r for r in rows if all((r[k] == v if isinstance(v,str) else float(r[k]) == v)
                                      for k,v in kwargs.items())]
    if len(matched) != 1:
        raise ValueError((kwargs,len(matched)))
    return matched[0]

def tab(header, matrix):
    return '\n'.join('| '+' | '.join(str(x) for x in line)+' |'
                     for line in (header,['---']*len(header),*matrix))

def estimate(r, k, error, decimals=3):
    return f"{float(r[k]):.{decimals}f} ± {float(r[error]):.{decimals}f}"

def ranks(r):
    return '/'.join(r[k] for k in ('r90','r99','r999'))

def pct(value):
    return f'{100*float(value):.1f}%'

def stat(r,key):
    return float(r[key])

def summary_lines(main):
    t = select(main,time=4.7,frame='squeezed')
    r = select(main,time=4.7,frame='raw')
    lines = f"At \\(Jt=4.7\\), the 2,000-field \\(25\\times25\\) calculation needs {ranks(r).replace('/',' / ')} raw modes and {ranks(t).replace('/',' / ')} centered and optimally squeezed modes for 90%, 99% and 99.9% of the respective traces. Late-time fine ranks are volume sensitive."
    return lines

def spectra_table(main):
    rows = []
    for t in TIMES:
        values = [select(main,time=t,frame=frame) for frame in FRAMES]
        rows.append([f'{t:g}',*[estimate(r,'trace','trace_se')+' · '+ranks(r) for r in values]])
    return ('Each entry gives **trace ± one standard error · ranks at 90% / 99% / 99.9%**.\n\n'+
            tab(['\\(Jt\\)','Raw','Centered','Squeezed, no centering','Centered and squeezed'],rows))

def volume(main, bigger, paired, edge):
    aa, bb = log(12), log(6)
    la, lb = (2*sqrt(2)*exp(-12*a)*(exp(2*sinh(a)*t)-1)/(2*sinh(a))
              for t,a in ((1,aa),(2,bb)))
    report = [f"The deterministic normalized derivative-array error from §3.6 at radius 12 is below "
              f"\\(4.4\\times10^{{-9}}\\) at \\(Jt=1\\) and \\(2.7\\times10^{{-5}}\\) at \\(Jt=2\\) "
              f"(choose \\(a=\\log12,\\log6\\) respectively). The same estimate is too coarse for most later times."]
    assert la < 4.4e-9 and lb < 2.7e-5
    lines = []
    for t in (4,4.7,6,8,16,32,64):
        row = select(paired,time=t, stat='trace')
        end = select(edge,time=t,statistic='edge_wave_probability')
        r = select(main,time=t,frame='squeezed')
        u = select(bigger,time=t,frame='squeezed')
        lines.append([f'{t:g}',pct(end['mean']),
                      f"{100*stat(row,'difference')/stat(row,'side25'):+.6f}% ± "
                      f"{100*stat(row,'se')/stat(row,'side25'):.6f}%",
                      ranks(r),ranks(u)])
    report += ["The paired change below is for the raw trace on the same 200 fields and is divided by their "
               "25-square mean. The last two columns use all available fields at the given volume, so "
               "their difference includes a sampling difference. The boundary column concerns the "
               "outermost shell on the 25-square, from its 2,000 endpoint waves.",
               tab(['\\(Jt\\)','Endpoint probability on boundary','Raw trace change, 33 vs 25',
                    'Squeezed ranks, 25-square','Squeezed ranks, 33-square'],lines)]
    r25 = select(main,time=64,frame='squeezed')
    r33 = select(bigger,time=64,frame='squeezed')
    diff = select(paired,time=8,stat='trace')
    late = load('late_volume.csv')
    late_trace = select(late,small=33,large=41,statistic='normalized_raw_trace')
    late_edge = select(late,small=33,large=41,statistic='boundary_wave_probability')
    report += [
        f"At \\(Jt=8\\) the relative shift in raw trace is "
        f"{100*stat(diff,'difference')/stat(diff,'side25'):+.3f}% in the paired comparison. "
        "These checks test the dominant spectrum and trace through the benchmark window. They do not "
        "establish convergence of tiny eigenvalues or of counts for an absolute tail of \\(10^{-6}\\).",
        f"At \\(Jt=64\\), reaching 99.9% after squeezing requires {r25['r999']} of the 625 coordinates on "
        f"the 25-square and {r33['r999']} of the 1,089 coordinates on the 33-square. In the 40-field "
        f"third-volume check at the same time, changing from the 33-square to the 41-square shifts the "
        f"normalized raw trace by {estimate(late_trace,'difference','se',6)}, and the 41-square boundary "
        f"wave probability is still {pct(late_edge['large_mean'])}. The main patch is inadequate for a "
        "plane estimate of the late tail. The nine 2,000-field rows are finite-patch results. A "
        "volume-stable 2,000-field estimate of the high-time tail remains open. The larger-square "
        "comparison tests the broad spectrum and shows where the requested lattice adequacy fails. "
        "The standard errors describe Monte Carlo variation at fixed patch size. Volume effects "
        "are measured by the paired comparisons. [Third-volume data](scratch50/late_volume.csv)"
    ]
    return '\n\n'.join(report)

def shape_text(hier, shape, main):
    table = []
    for t in (4.7,8,64):
        raw = select(hier,time=t,frame='raw',basis='shell',requested_rank=16)
        cent = select(hier,time=t,frame='centered',basis='shell',requested_rank=16)
        haar = select(hier,time=t,frame='centered',basis='haar',requested_rank=13)
        angular = select(hier,time=t,frame='centered',basis='angular',requested_rank=13)
        fine = select(hier,time=t,frame='centered',basis='haar',requested_rank=64)
        angular_fine = select(hier,time=t,frame='centered',basis='angular',requested_rank=64)
        table.append([t,pct(raw['fraction']),pct(cent['fraction']),pct(haar['fraction']),
                      pct(angular['fraction']),pct(haar['optimal_fraction']),
                      pct(fine['fraction']),pct(angular_fine['fraction']),pct(fine['optimal_fraction'])])
    lines = [tab(['\\(Jt\\)','Raw shells (13)','Centered shells (13)','Centered Haar (13)',
                  'Centered harmonics (13)','Centered optimum (13)','Centered Haar (64)',
                  'Centered harmonics (64)','Centered optimum (64)'],table)]
    t = 4.7
    peak = select(shape,time=t,frame='centered',rank=1)
    next_mode = select(shape,time=t,frame='centered',rank=2)
    raw = select(main,time=t,frame='raw')
    sq = select(main,time=t,frame='squeezed')
    sq8 = select(main,time=8,frame='squeezed')
    lines.append(f"The first centered mode at \\(Jt=4.7\\) has {pct(peak['launch_weight'])} of its squared "
                 f"coefficient at the launch, {pct(peak['shell_overlap'])} in the shell span, and "
                 f"RMS radius {float(peak['rms_radius']):.2f} sites. The next mode has "
                 f"{pct(next_mode['shell_overlap'])} in the shell span. Figure maps show signed angular "
                 f"structure and a near-launch component. At \\(Jt=4.7\\), the raw spectral maximum "
                 f"carries {float(raw['largest'])/float(raw['trace']):.1%} of trace. The optimized maximum "
                 f"carries {float(sq['largest'])/float(sq['trace']):.1%} there and "
                 f"{float(sq8['largest'])/float(sq8['trace']):.1%} at \\(Jt=8\\). Squeezing lowers total "
                 "occupation and increases the fractionally defined mode counts at these times because "
                 "\\(g\\) compresses large eigenvalues disproportionately. The spectrum has leading "
                 "peaks and a broad populated tail. There is no small group carrying the required "
                 "absolute accuracy under the moment rule.")
    return '\n\n'.join(lines)

def count_table(counts, weighted):
    rows = []
    for t in (4.7,6,8):
        for eps in (1e-4,1e-6):
            sq = select(counts,time=t,eps=eps,frame='squeezed')
            raw = select(weighted,time=t,eps=eps,frame='raw')
            model = select(weighted,time=t,eps=eps,frame='squeezed')
            rows.append([t,f'{eps:.0e}',sq['active_modes'], f"{float(sq['log10_markov']):.1f}",
                         f"{float(raw['log10_count']):.1f}",f"{float(model['log10_count']):.1f}"])
    return ('Counts are shown as \\(\\log_{10}\\) of the number of field keys. The raw and squeezed '
            'geometric columns are the anisotropic model counts.\n\n'+
            tab(['\\(Jt\\)','Squared weight','Squeezed moment-rule modes','Squeezed moment count',
                 'Raw geometric count','Squeezed geometric count'],rows)+
            '\n\n[Moment and rectangle estimates](scratch50/counts.csv) and '
            '[anisotropic model estimates](scratch50/weighted_counts.csv).')

def main():
    main_ = load('summary.csv')
    check = load('check_summary.csv')
    paired = load('paired.csv')
    edge = load('edge.csv')
    hier = load('hierarchy.csv')
    shape = load('shapes.csv')
    counts = load('counts.csv')
    weighted = load('weighted_counts.csv')
    replacements = {
        'BENCHMARK SUMMARY': summary_lines(main_),
        'RESIDUAL SUMMARY': 'At matched active size on the open \\(3\\times3\\) test, the uncentered collective rotation changes the integrated exterior RMS charge by at most 6% and gives about nine times as many exterior matrix entries.',
        'COUNT AND VERDICT SUMMARY': 'The moment-based counts and the independent geometric model give no basis-size case for a collective-only extension. The certified width-0.01 horizon remains \\(Jt=4.700\\).',
        'SPECTRUM TABLE': spectra_table(main_),
        'VOLUME DISCUSSION': volume(main_,check,paired,edge),
        'HIERARCHY DISCUSSION': shape_text(hier,shape,main_),
        'COUNT TABLE': count_table(counts,weighted),
        'HIERARCHY VERDICT': 'Fixed shell means capture the near-launch singlet and miss prominent angular modes. The tested coarse-to-fine Haar ordering misses much of the near-launch occupation. The shell harmonics ordered from the launch capture nearly the optimal trace at matched ranks 13 and 64 at \\(Jt=4.7\\), evidence for a useful fixed spatial ordering. The absolute occupation left outside either prefix is still much greater than the target tolerances.',
        'VERDICT': 'No collective Gaussian basis tested here extends the certified width-0.01 curve beyond \\(Jt=4.700\\). At \\(4.7\\)–\\(8\\) a few leading directions coexist with a broad occupation spectrum, squeezing reduces occupation yet leaves many occupied directions, and the complete-exterior test gives no substantial propagation improvement. As subjective planning estimates, I assign about a 15% chance of reaching \\(4.75\\) with a well-chosen block rotation and up to \\(5\\times10^7\\) active-plus-exterior reflection keys in an otherwise comparable certificate. I assign below 5% to reaching \\(6\\) at \\(10^8\\) keys even with a revised continuation, and below 1% at \\(8\\) at that size. These sizes are test budgets and the odds are judgments, not extrapolated size requirements. The data give no reliable size prediction for a successful six or eight.'
    }
    source = REPORT.read_text()
    for key,value in replacements.items():
        marker = '['+key+']'
        if source.count(marker) != 1:
            raise ValueError(marker)
        source = source.replace(marker,value)
    REPORT.write_text(source)

if __name__ == '__main__':
    main()
