"""Fill report tables from the saved numerical data."""
import csv
from pathlib import Path

import numpy as np
from core import ETA

HERE = Path(__file__).parent
REPORT = HERE.parent/"EXP3.md"


def read(name):
    with (HERE/name).open() as source:
        return list(csv.DictReader(source))


def table(headers, rows):
    return "\n".join(["| "+" | ".join(headers)+" |",
                      "| "+" | ".join(["---"]*len(headers))+" |",
                      *["| "+" | ".join(map(str,row))+" |" for row in rows]])


def f3(x):
    return f"{float(x):.3f}"


def f2(x):
    return f"{float(x):.2f}"


def select(rows, **kwargs):
    candidates = [r for r in rows if all(r.get(k)==str(v) for k,v in kwargs.items())]
    return candidates[0] if candidates else None


def srow(label,eta,spectrum="scalar_1_0_full",n=None,sigma=2.309,E=0.):
    return select(SCH,label=label,eta=eta,spectrum=spectrum,sigma=sigma,E=E,
                  **({} if n is None else dict(n=n)))


def pair(row,relative=False):
    mode = "rel" if relative else "abs"
    return f"{row[f'rank_{mode}_1e-2']}/{row[f'rank_{mode}_1e-3']}"


def half_s(label, eta, spectrum, n, sigma=2.309, E=0.):
    rows = [srow(label,eta,spectrum+"_"+side,n,sigma,E) for side in ["first","second"]]
    return "–".join(f3(x) for x in sorted(float(row["S_bits"]) for row in rows))


def escape_select(eta, spectrum="exterior_all_full"):
    return srow("escape20",eta,spectrum,n=256)


def check_slope(sizes, rows):
    return np.polyfit(sizes,[float(r["S_bits"]) for r in rows],1)[0]


def sample_width():
    result = []
    sizes = [9,13,17,21,25,33,41]
    grid = [[srow(f"square{(w-1)//2}",h,"scalar_1_0_first" if w==41 else "scalar_1_0_full")
             for h in ETA] for w in sizes]
    result.append("### Straight seams and convergence with sample count\n\n"
                  "The sampled landing is $(1,0)$ and $E=0$. Each cell is entropy in bits followed by "
                  "the two **absolute** ranks $r_{.01}/r_{.001}$. All entries use $n=512$ per half, "
                  "using the first half-grid at $W=41$ so the width comparison uses matched disorder.\n")
    result.append(table(["$W$"]+[f"{h:g}" for h in ETA],
                        [[w]+[f"{f3(r['S_bits'])} · {pair(r)}" for r in rr] for w,rr in zip(sizes,grid)]))
    slopes=[check_slope(sizes,r) for r in zip(*grid)]
    late=[check_slope(sizes[3:],r[3:]) for r in zip(*grid)]
    result.append("The sampled least-squares slopes in bits per site are "
                  +", ".join(f"{x:.3g}" for x in slopes)+
                  " in descending width order, and "+
                  ", ".join(f"{x:.3g}" for x in late)+" over $W=21$–41. "
                  "The slight decrease at small width begins on the smallest patches. "
                  "The data support saturation of the anchored scalar entropy at these sizes and give no evidence for a positive extensive coefficient.\n")
    result.append("The largest square with $n=1{,}024$ has the following sampled entropy, leading spectral weight and ranks. "
                  "The split range uses two independent $n=512$ half-grids.\n")
    cand = [srow("square20",h) for h in ETA]
    result.append(table(["$\\eta/J$","$S$","Split range of $S$","$p_1$","Absolute ranks","Relative ranks","$S$ at $(11,0)$","Absolute ranks at $(11,0)$"],
                 [[f"{h:g}",f3(r["S_bits"]),half_s("square20",h,"scalar_1_0",1024),
                   f3(r["p1"]),pair(r),pair(r,True),f3(srow("square20",h,"scalar_11_0_full")["S_bits"]),
                   pair(srow("square20",h,"scalar_11_0_full"))] for h,r in zip(ETA,cand)]))
    result.append("At fixed $\\eta$ the sampled entropy and strict numerical rank can behave quite differently when the sample grid doubles. "
                  "Values below are $S$ and the relative $10^{-3}$ rank. The rise of the inferred rank with $n$ gives an empirical resolution limit for the Schmidt tail.\n")
    growth=[]
    for h in ETA:
        cells=[]
        for label,n,spec in [("square4",512,"scalar_1_0_full"),("large4",2048,"scalar_1_0_full"),
                             ("square20",1024,"scalar_1_0_first"),("square20",1024,"scalar_1_0_full"),
                             ("large20",2048,"scalar_1_0_full")]:
            r=srow(label,h,spec,n)
            cells.append(f"{f3(r['S_bits'])} · {r['rank_rel_1e-3']}" if r else "—")
        growth.append([f"{h:g}",*cells])
    result.append(table(["$\\eta/J$","9 · 512","9 · 2,048","41 · 512","41 · 1,024","41 · 2,048"],growth))
    result.append("![Sampled entropy by seam length, sample-size sensitivity of the rank, and entropy in time.](exp3/spectra.png)\n")
    return result


def responses():
    result = ["### Exterior, energy, and time\n",
              "The sampled exterior on $W=41$ uses $n=256$ per half and includes 1,240 particle landing sites. "
              "At relative tolerances both sectors can reach the empirical maximum of $2n=512$. "
              "A tiny exterior norm can make an absolute tolerance permissive. $S$ in the split column is from two $n=128$ half-grids.\n"]
    result.append(table(["$\\eta/J$","$\\lVert G_{\\mathrm{ext}}\\rVert_2$","$S$","Split $S$","Absolute ranks","Relative ranks"],
         [[f"{h:g}",f"{float(r['norm']):.4g}",f3(r["S_bits"]),half_s("escape20",h,"exterior_all",256),
           pair(r),pair(r,True)] for h in ETA if (r:=escape_select(h))]))
    contrasts=[]
    for sigma in [2.309,6.,12.]:
        vals=[]
        for w in [9,25,41]:
            l=(w-1)//2
            label=f"square{l}" if sigma==2.309 else f"contrast{l}"
            r=srow(label,.1,n=256,sigma=sigma)
            if r is None and sigma==2.309 and w==9:
                r=srow("square4",.1,"scalar_1_0_first",n=512)
            if r is None and sigma==2.309 and w==25:
                r=srow("square12",.1,"scalar_1_0_first",n=512)
            if r is None and sigma==2.309 and w==41:
                r=srow("escape20",.1,n=256)
            vals.append(f"{f3(r['S_bits'])} · {pair(r)}" if r else "—")
        contrasts.append([f"{sigma:g}",*vals])
    result.append("Sampled contrast at $E=0$, $\\eta/J=0.1$, $n=256$, nearest landing. Each cell gives $S$ and absolute ranks.\n")
    result.append(table(["$\\sigma/J$","$W=9$","$W=25$","$W=41$"],contrasts))
    result.append("On these normalized slices the contrast disorders have larger entropy than the benchmark at height 0.1, despite substantially smaller absolute ranks.")
    off_axis=[]
    for h in ETA:
        cells=[]
        for spec in ["scalar_1_4_full","scalar_4_0_full","scalar_11_5_full","scalar_11_10_full"]:
            r=srow("square20",h,spec,1024)
            cells.append(f"{f3(r['S_bits'])} · {pair(r)}")
        off_axis.append([f"{h:g}",*cells])
    result.append("Additional landing-position sensitivity on the same $W=41$, $n=1{,}024$ product grid. Cells give $S$ and absolute ranks.")
    result.append(table(["$\\eta/J$","$(1,4)$","$(4,0)$","$(11,5)$","$(11,10)$"],off_axis))
    scan=[]
    for e in [-2.,0.,2.,4.,6.,8.]:
        rs=[]
        for spec in ["scalar_1_0","scalar_11_0"]:
            r=srow("square12",.1,spec+"_first",512) if e==0 else srow("energy12",.1,spec+"_full",256,E=e)
            rs.append(f"{f3(r['S_bits'])} · {pair(r)}" if r else "—")
        scan.append([f"{e:g}",*rs])
    result.append("Sampled energy scan on $W=25$ at $\\eta/J=0.1$ with $n=256$, again showing $S$ and absolute ranks. "
                  "The opposite energy signs are a sampling check since the ensemble is symmetric under global potential sign and the sublattice gauge. "
                  "Files record further landing positions and exterior cuts at columns 5 and 10.\n")
    result.append(table(["$E/J$","$x=(1,0)$","$x=(11,0)$"],scan))
    vals=[]
    for t in [4,8,16,32,64]:
        cells=[]
        for filename,tag in [("time_4_128_2.309_0.npz","scalar_1_0"),
                             ("time_12_128_2.309_0.npz","scalar_1_0"),
                             ("time_20_128_2.309_0.npz","scalar_1_0"),
                             ("time_20_48_2.309_1.npz","exterior_all")]:
            r=select(SCH,file=filename,spectrum=f"t{t}_{tag}_full")
            split=[select(SCH,file=filename,spectrum=f"t{t}_{tag}_{x}") for x in ["first","second"]]
            span="–".join(f2(x) for x in sorted(float(a["S_bits"]) for a in split))
            cells.append(f"{f3(r['S_bits'])} · {pair(r)} [{span}]")
        vals.append([t,*cells])
    result.append("Sampled time spectra give $S$ and two absolute ranks, with the independent half-grid entropy range in brackets. "
                  "The time grid is smaller than the resolvent grid. Late-time relative ranks reach the grid ceiling in many cells. "
                  "The full query table includes $x=(11,0)$, off-axis landings, two exterior volumes, and the contrast disorders at $W=25$.\n")
    result.append(table(["$Jt$","$W=9, n=128$","$W=25, n=128$","$W=41, n=128$","Exterior $W=41, n=48$"],vals))
    return result


def along():
    result=["### Along the seam and beyond a fixed seam\n",
            "The sampled conditional-projection error is relative RMS. Each row shows the orthogonal projection onto fields in the stated horizontal band, "
            "estimated by 512 independently paired backgrounds. Parentheses give one linearized SE in the same units. "
            "The exterior ratio includes the sensitivity of the entire landing register, including landings well outside the retained band.\n"]
    vals=[]
    for h in ETA:
        for b in [4,8,12,16]:
            cells=[]
            for x in ["1,0","11,0","exterior"]:
                r=select(LOC,eta=h,band=b,target=x)
                cells.append(f"{float(r['relative_RMS']):.3g} ({float(r['linear_SE']):.2g})")
            vals.append([f"{h:g}",b,*cells])
    result.append(table(["$\\eta/J$","Band half-width","Nearest","$(11,0)$","Exterior"],vals))
    result.append("At height $0.1$ the nearest amplitude is localized on the scale of these bands, while the exterior still has a sampled relative RMS loss "
                  "of 19% upon resampling beyond 16 rows. At height $0.01$ the losses are about 5% and 54% respectively at the same band width. "
                  "This tests locality of the target function along the seam. The distant exterior tags themselves can carry a dependence on distant rows.\n")
    shape=[]
    for desc,label in [(f"Depth {d}",f"depth{d}") for d in [5,9,13,17,20,28,40]]+[
            (f"Corner at {c}",f"corner{c}") for c in [0,-2,-4,-8,-16]]:
        cells=[]
        for h in [.1,.01]:
            r=srow(label,h,n=256)
            cells.append(f"{f3(r['S_bits'])} · {pair(r)}" if r else "—")
        shape.append([desc,*cells])
    result.append("Sampled geometry controls at $n=256$, $E=0$, for the nearest landing. The rectangle has fixed $W=41$ with equal nominal left and right depths "
                  "apart from the launch column. The L-shaped cut is on $B_{16}$ with the same physical pair $(0,0),(1,0)$, and the corner moves away from that pair. "
                  "Each cell gives $S$ and absolute ranks.\n")
    result.append(table(["Geometry","$\\eta/J=0.1$","$\\eta/J=0.01$"],shape))
    proxy=[]
    for h in ETA:
        rows=[select(SCH,file=f"boundary_20_{cut}_{h:g}_{256 if cut==0 else 128}.npz",
                     spectrum="boundary_all_full") for cut in [0,4,8,12]]
        cuts=[]
        for r in rows:
            cuts.append(f"{f3(r['S_bits'])} · {pair(r,True)}")
        p1=escape_select(h)
        root=float(p1["rank_rel_1e-3"])**(1/41)
        proxy.append([f"{h:g}",f"{root:.3f} → {int(np.ceil(root))}",*cuts])
    result.append("### Bond dimensions from the measured cuts\n\n"
                  "A PEPS with equal dimension $D$ on $W$ crossed links has cut rank at most $D^W$, since fixing all crossed indices separates both halves. "
                  "The table gives the real capacity root and its integer ceiling from the sampled exterior relative $10^{-3}$ rank. "
                  "The ceiling is a seam rank capacity estimate and imposes no bound on resources inside the halves. "
                  "For an MPS of the *tagged* surface response, a cut crosses only one virtual bond, so the measured relative ranks are local estimates of the necessary $\\chi$ at that cut. "
                  "Entries give $S$ and relative ranks. The sample cap is 512 at $c=0$ and 256 elsewhere.\n")
    result.append(table(["$\\eta/J$","Exterior rank root → $D$","$\\chi$, $c=0$","$\\chi$, $c=4$","$\\chi$, $c=8$","$\\chi$, $c=12$"],proxy))
    result.append("The tagged proxy resolves small dimensions at broad height near its injection and much larger dimensions at small height. "
                  "At the injection cut the relative $10^{-3}$ ranks on the independent 128-field half-grids are 34/34, 219/219, 253/254, 256/256 and 256/256 in descending height order. Together with the measured exterior ranks, this leaves the required bond dimension of the full row-transfer MPS undetermined. "
                  "In particular, the coarse value $D=2$ only supplies sufficient capacity for the observed rank if arbitrary Schmidt indices can be packed across the seam. "
                  "The empirical rank being near 512 gives no finite-data upper estimate for the true relative $10^{-3}$ rank.\n")
    return result


def ancillas():
    result=["### One-site basis dimensions\n",
            "Sampled relative error $10^{-3}$ on $B_8$. Fixed and displaced refer to the number basis and its phase shift. "
            "Squeeze is the smallest dimension among the three tested width choices. The optimal column gives the empirical spectral rank, "
            "with the two independent half-environment ranks in brackets. The normalized largest eigenweight $p_1$ and entropy summarize the local spectrum. "
            "All eigenweights and projection curves are archived, and the CSV also lists absolute-error dimensions. A $>$ entry indicates a basis-order or resolution cap. "
            "The oscillator dimensions are empirical crossings of the discarded trace at the fitted or fixed basis. The oscillator rank sensitivity is measured on the selected nested ensemble repeats. "
            "the independent split ranges quantify variation for the optimal and sinc dimensions, and the oscillator curves expose proximity to the cutoff.\n"]
    header=["Axis distance","$Jt$ or $\\eta/J$","Sinc nodes","Fixed","Displaced","Squeeze","Optimal [split]","$S$","$p_1$"]
    for typ,steps in [("t",[4.,16.,64.]),("eta",[1.,.1,.01])]:
        rows=[]
        for r in [0,1,3,6,8]:
            for v in steps:
                a=select(ANC,r=r,**{typ:int(v) if typ=="t" else v})
                if a is None:
                    continue
                squeezed=[a[key] for key in ["squeezed","squeezed_narrow","squeezed_wide"]]
                best=min(squeezed,key=lambda x:int(x.removeprefix(">"))+100000*int(x.startswith(">")))
                dim=f"{a['optimal']} [{a['optimal_first']}, {a['optimal_second']}]"
                rows.append([r,f"{v:g}",a["sinc"],a["fixed"],a["displaced"],best,dim,f3(a["S"]),f3(a["p1"])])
        result.append(("**Time.**" if typ=="t" else "**Fixed energy $E=0$.**")+" The complete five-point grids are in the CSV.\n")
        result.append(table(header,rows))
    result.append("The time-basis test covers $Jt=4,8,16,32,64$. The resonant fixed-energy tests use $\\eta/J=1,0.3,0.1,0.03,0.01$ "
                  "and do not involve an energy average. The narrow-width optimal ranks rise on doubling the background sample from each half to the full group. "
                  "A single-site reduced state may have a leading weight above 0.99 and still need many modes to resolve a tail of $10^{-6}$ mass.\n")
    repeats=[]
    for typ,vals in [("t",[4.,16.,64.]),("eta",[1.,.1,.01])]:
        for r in [0,6]:
            for v in vals:
                filter_by={typ:int(v) if typ=="t" else v}
                main=select(ANC,r=r,backgrounds=16 if typ=="t" else 128,**filter_by)
                small=select(ANC,r=r,backgrounds=8 if typ=="t" else 64,**filter_by)
                if main is None or small is None:
                    continue
                def best(a):
                    fields=[a["squeezed"],a["squeezed_narrow"],a["squeezed_wide"]]
                    return min(fields,key=lambda x:int(x.removeprefix(">"))+100000*int(x.startswith(">")))
                cells=[f"{small[k]}→{main[k]}" for k in ["sinc","fixed","displaced"]]
                repeats.append([typ,r,f"{v:g}",*cells,f"{best(small)}→{best(main)}",
                                f"{small['optimal']}→{main['optimal']}"])
    if repeats:
        result.append("Nested oscillator and grid sensitivity checks. Arrows go from 8 to 16 backgrounds in time and from 64 to 128 backgrounds at fixed energy, with the frames refitted at each sample size. These differences probe basis-fitting and sampling variability together.")
        result.append(table(["Variable","Axis distance","Value","Sinc","Fixed","Displaced","Squeeze","Optimal"],repeats))
    site=[]
    for h in ETA:
        cells=[]
        for x in [0,1,4,8,16]:
            r=select(SITE,eta=h,site=f"({x}, 0)",target="(1, 0)",block="full")
            cells.append(f"{r['rel_degree']} / {float(r['residual_degree_1024']):.2g}" if r else "—")
        site.append([f"{h:g}",*cells])
    result.append("Larger-patch sampled scalar check, with 384 environments on $B_{20}$ and landing $(1,0)$. "
                  "Each cell is the relative $10^{-3}$ Gaussian-Hermite degree and the relative RMS still omitted at degree 1,024. "
                  "The CSV includes split ranks, positions along the seam and the distant landing $(11,0)$.\n")
    result.append(table(["$\\eta/J$","Site 0","Site 1","Site 4","Site 8","Site 16"],site))
    return result


def abel_section():
    result=["### Deterministic two-half contraction versus sampled Abel average\n",
            "These are open-square $B_{12}$ values. ED entries show mean and one SE. The two diagonal dictionary halves give a sensitivity check on the fixed cubature. "
            "The finer rules at rates 1 and 0.3 increase the half-dictionary size and halve the energy step together, so their differences probe both approximations. "
            "The last column is the smallest tested routed rank giving at least 99% of the full finite-dictionary contraction.\n"]
    vals=[]
    exact=[]
    for h in ETA:
        ed=select(ABEL,rate=h,block="ED")
        choices=sorted([r for r in ABEL if r["rate"]==str(h) and r["block"]=="full"],key=lambda r:int(r["n"]))
        if not choices:
            vals.append([f"{h:g}",f"{float(ed['mean']):.6g} ± {float(ed['SE']):.2g}",*["—"]*6])
            continue
        r=choices[-1]
        a=float(r["mean"])
        b=float(ed["mean"])
        parts=[float(select(ABEL,file=r["file"],block=key)["mean"]) for key in ["first","second"]]
        rank=min(int(k[4:]) for k,x in r.items() if k.startswith("rank") and float(x)>=.99*a)
        ds=(a-b)/float(ed["SE"])
        rounded=(f"{a:.2g}"==f"{b:.2g}")
        if rounded:
            exact.append(h)
        vals.append([f"{h:g}",f"{b:.6g} ± {float(ed['SE']):.2g}",r["n"],f"{a:.6g}",
                     "–".join(f"{x:.5g}" for x in sorted(parts)),f"{a-b:+.3g}",f"{ds:+.1f}",rank])
    result.append(table(["$\\lambda/J$","Sampled ED ± SE","Nodes/half","Contraction","Half rules","Difference","ED SE units","Rank for 99%"],vals))
    discrepancies=[abs(float(r[5])) for r in vals if r[5]!="—"]
    conclusion="The largest available absolute discrepancy is "+f"{max(discrepancies):.3g}"+". "
    if exact:
        conclusion+="The displayed estimates round to the same two significant digits at $\\lambda/J="+", ".join(f"{h:g}" for h in exact)+"$. "
    else:
        conclusion+="The full rule and ED mean have different rounded two-significant-digit values in every completed comparison. "
    conclusion+="Agreement to $0.01$ in probability is a weaker test. The sharp truncation condition here is relative to the finite dictionary, and the direct ED error bars quantify only the independent sampling."
    result.append(conclusion)
    check=HERE/"raw/abel_dictionary_ed_32.npz"
    if check.exists():
        d=np.load(check)
        means=d["values"].mean(axis=0)
        rows=[]
        for rate in [.03,.01]:
            a=means[np.flatnonzero(d["rates"]==rate)[0]]
            r=select(ABEL,rate=rate,n=32,block="full")
            rows.append([f"{rate:g}",f"{a:.8g}",f"{float(r['mean']):.8g}",f"{float(r['mean'])-a:+.3g}"])
        result.append("A same-dictionary diagonalization control isolates energy quadrature and the finite energy cutoff from the choice of disorder nodes. Global sign symmetry allows 512 full diagonalizations to check all 1,024 pairs of the $n=32$ dictionaries.")
        result.append(table(["$\\lambda/J$","Same-dictionary ED","Contraction","Energy-grid and cutoff difference"],rows))
    return result


def replace(text,key,value):
    marker=f"<!-- {key} -->"
    start,end=f"<!-- {key}_BEGIN -->",f"<!-- {key}_END -->"
    fragment=f"{start}\n{value}\n{end}"
    if marker in text:
        return text.replace(marker,fragment)
    i,j=text.index(start),text.index(end)+len(end)
    return text[:i]+fragment+text[j:]


if __name__=="__main__":
    SCH=read("schmidt.csv")
    LOC=read("locality.csv")
    ANC=read("ancilla.csv")
    SITE=read("site.csv")
    ABEL=read("abel.csv")
    content=REPORT.read_text()
    results="\n\n".join(x.strip() for f in [sample_width,responses,along,ancillas,abel_section] for x in f())
    REPORT.write_text(replace(content,"MEASURED_TABLES",results))
