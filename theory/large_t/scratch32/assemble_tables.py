"""Insert verified profile tables and calibrated-model discussion into the report."""
from pathlib import Path
import math
from analyze import read

here=Path(__file__).resolve().parent
result=here.parent/'REPORT32.md'
head, tail=result.read_text().split('[NUMERICAL_RESULTS]')
raw=(here/'tables.txt').read_text()
counts=[]
for h in ('benchmark','strong'):
    for mesh in ('coarse','fine'):
        counts.append(len(read(here/(h+'-'+mesh+'.txt'))[1]))
assert counts==[18]*4, counts

outputs={}
for key in ('benchmark','strong'):
    block=raw.split('\n'+key+':',1)[1]
    if key=='benchmark':
        block=block.split('\nstrong:',1)[0]
    rows=[line for line in block.splitlines() if line.startswith('|')]
    assert len(rows)==22, (key,len(rows))
    outputs[key]='\n'.join(rows[:17])+'\n\n'+'\n'.join(rows[17:])

constant=(here/'constant-summary.md').read_text()
numerics=r"""
### Fractions and plateau estimates

The high-order column uses eight energy panels. The signed energy difference is the eight-panel fraction minus the four-panel fraction on each spatial grid. The fine-minus-coarse column compares the eight-panel fractions. The plateau table uses the same conventions and divides the mesh-root-corrected fine value by the coefficient estimate. The two raw entries use the continuum root to expose the size of the bulk mesh bias. The shift model is (11) calibrated below.

#### Benchmark \(h=1000/2309\)

[BENCHMARK_TABLE]

#### Strong disorder \(h=1/16\)

[STRONG_TABLE]

The full calculation reaches \(d=1000\) on both grids and at both disorders. An all-width calculation at \(10^4\) was beyond the practical cost of this grid propagation. For example, the strong-disorder plateau at \(d=1000\) already has log mass about \(-1242\), below the magnitude range of ordinary unscaled binary64.

![Abel fraction error versus inverse square root of distance](scratch32/profile-errors.png)

The plotted points are fine-grid errors at \(\xi=.8\), the median, and \(1.6\). Bars have length equal to the absolute coarse–fine difference in either direction. The lines show (11), and the dotted line is an absolute error of .05. All plotted values and the error comparisons are deterministic floating point without certificate.

### Fitted correction and the .05 criterion

For a fraction \(A_d(\xi)\) within \((0,1)\), set \(b_{d,\xi}=s_h\sqrt d\,[F^{-1}(A_d(\xi))-\xi]\). I took the unweighted mean of the three central inverse shifts at \(d=1000\), using \(\xi=.8\), the median, and \(1.6\). The individual values are \((3.518,3.403,3.293)\) and \((7.061,7.038,7.025)\) at the benchmark and strong disorder. Thus the mean shifts are \(3.404\) and \(7.041\) in \(\log(JT)\), or \(2.601\) and \(2.085\) after division by \(s_h\). In (11) they correspond to effective changes in interval length \(\delta_h\) of about \(1.36\) and \(3.17\). The model column applies these means at all distances. The central fractions at \(d=1000\) differ from it by at most .00193 and .00012, respectively. As an independent shape comparison at that distance, the ratios \(F^{-1}(A_d(\xi))/\xi\) vary over the central three ordinates from about 1.05 to 1.11 at the benchmark and 1.04 to 1.08 at strong disorder. A single finite-distance change in the variance scale gives a less accurate shape there.

The mean benchmark shifts at \(d=48,192,1000\) are \(2.189,2.929,3.404\). At strong disorder they are [STRONG_SHIFTS]. The drift with distance is relevant to extrapolation. For a constant positive \(b_h\), the model distance for \(A_d(\xi)-F(\xi)\le .05\) is the square of \(b_h/\{s_h[F^{-1}(F(\xi)+.05)-\xi]\}\). The largest-distance fits give about **776** and **5,654** sites at the two benchmark ordinates and **498** and **3,633** sites at strong disorder. If I extrapolate the mean shift linearly in \(d^{-1/2}\) from the last two distances first, these estimates become **954** and **6,952**, and **521** and **3,802**. This spreads the predictions across two plausible empirical choices. At \(\xi=.8\), the evaluated distances bracket the .05 criterion for both disorders between 192 and 1000. At the median the criterion is still unmet at 1000.

The small-range values were evaluated using the positive transformed series for \(F\) from REPORT27 §6 step ⟨1⟩5. In particular at \(\xi=.4\), \(F\approx1.558\times10^{-11}\), and at \(d=1000\) the fine fractions are \(1.94\times10^{-7}\) and \(3.35\times10^{-8}\). The small absolute deviation at this ordinate coexists with a large relative deviation, and the coarse-to-fine relative change is appreciable there.

The raw numerical inputs are in [benchmark-coarse.txt](scratch32/benchmark-coarse.txt), [benchmark-fine.txt](scratch32/benchmark-fine.txt), [strong-coarse.txt](scratch32/strong-coarse.txt), [strong-fine.txt](scratch32/strong-fine.txt) and [tables.txt](scratch32/tables.txt).
"""
numerics=numerics.replace('[BENCHMARK_TABLE]',outputs['benchmark']).replace('[STRONG_TABLE]',outputs['strong'])
line=raw.rsplit('mean central b by distance = ',1)[1].split(';',1)[0]
import ast
strong=ast.literal_eval(line)
assert len(strong)==3, strong
numerics=numerics.replace('[STRONG_SHIFTS]',r'\(' + ','.join(f'{strong[d]:.3f}' for d in (48,192,1000))+r'\)')

result.write_text(head+numerics.strip()+'\n\n'+constant.strip()+tail)
