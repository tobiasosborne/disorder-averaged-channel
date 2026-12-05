"""Tabulate raw floating-point results, and draw the finite-sample comparisons."""
import csv
import json
from pathlib import Path

import numpy as np
from core import ETA, RAW, SIGMA, statistics

ROOT = Path(__file__).parent
STAT = ["norm","rank_abs_1e-2","rank_abs_1e-3","rank_rel_1e-2","rank_rel_1e-3","S_bits","p1"]


def write_csv(name, rows):
    if not rows:
        return
    columns = list(dict.fromkeys(k for row in rows for k in row))
    with (ROOT/name).open("w") as out:
        writer = csv.DictWriter(out,columns)
        writer.writeheader()
        writer.writerows(rows)


def batch_spectra():
    for path in sorted(RAW.glob("*.npz")):
        with np.load(path) as data:
            if "meta" not in data:
                continue
            meta = json.loads(str(data["meta"]))
            for key in data.files:
                if key=="meta" or key.startswith("norm_se"):
                    continue
                row = meta | dict(file=path.name,spectrum=key)
                row |= dict(zip(STAT,statistics(data[key])))
                if key.startswith("scalar_"):
                    b = key.removesuffix("_full").replace("scalar_","norm_se_")
                    if b in data:
                        row["norm2_linear_SE"] = float(data[b])
                yield row


def rank_from_tail(tail,target,grid=None):
    idx = np.flatnonzero(tail <= target)
    if len(idx):
        return int(idx[0]+1 if grid is None else grid[idx[0]])
    return ">" + str(len(tail) if grid is None else grid[-1])


def ancilla_rows():
    for path in sorted(RAW.glob("ancilla*.npz")):
        d = np.load(path)
        keys = [f"t{t:g}_" for t in d["times"]] if "times" in d else [""]
        for k in keys:
            def data(name):
                return d[k+name]
            mass = data("mass")
            total = mass.sum()
            target = 1e-6 * total
            p = data("eigen")
            stats = statistics(p)
            tails = np.maximum(0,total-np.cumsum(p))
            grid_tail = data("grid_error")
            row = dict(file=path.name,r=int(d["point"][0]), t=k[1:-1] if k else "",
                       eta="" if k else float(d["eta"]),backgrounds=len(mass),
                       ref_grid=len(data("v")),optimal=rank_from_tail(tails,target),
                       sinc=rank_from_tail(grid_tail.sum(axis=1),target,data("ngrid")),
                       optimal_abs=rank_from_tail(tails,1e-6),
                       sinc_abs=rank_from_tail(grid_tail.sum(axis=1),1e-6,data("ngrid")),
                       trace=total,relative_trace_gap=(total-p.sum())/total,S=stats[5],
                       p1=stats[6],p2=p[1]/p.sum(),p3=p[2]/p.sum(),
                       p10=p[9]/p.sum(),mean_momentum=float(data("mu")))
            for i,side in enumerate(["first","second"]):
                half = len(mass)//2
                ix = slice(i*half,(i+1)*half)
                partial = mass[ix].sum()
                row[f"optimal_{side}"] = rank_from_tail(partial-np.cumsum(data(f"eigen_{side}"))/2,
                                                        1e-6*partial)
                row[f"sinc_{side}"] = rank_from_tail(grid_tail[:,ix].sum(axis=1),1e-6*partial,data("ngrid"))
            for name in ("fixed","displaced","squeezed","squeezed_narrow","squeezed_wide"):
                tail=total-np.cumsum(data("number_"+name))
                row[name] = rank_from_tail(tail,target)
                row[name+"_abs"] = rank_from_tail(tail,1e-6)
                row[name+"_width"] = float(data("width_"+name))
            yield row


def local_rows():
    path = RAW/"locality.npz"
    if path.exists():
        d = np.load(path)
        a,b = d["residual"],d["power"]
        for ei,eta in enumerate(d["eta"]):
            for bi,band in enumerate(d["bands"]):
                for xi,x in enumerate(["1,0","11,0","exterior"]):
                    u = a[:,ei,bi,xi]
                    v = b[:,ei,xi]
                    q = u.mean()/v.mean()
                    qse = (u-q*v).std(ddof=1)/(np.sqrt(len(u))*v.mean())
                    yield dict(eta=eta,band=int(band),target=x,relative_RMS=np.sqrt(q),
                               linear_SE=qse/(2*np.sqrt(q)) if q else 0.,n=len(u))


def site_rows():
    path = RAW/"site.npz"
    if path.exists():
        d=np.load(path)
        all_totals,all_tails = d["totals"],d["tails"]
        for i,eta in enumerate(d["eta"]):
            for j,site in enumerate(d["points"]):
                for k,landing in enumerate(d["targets"]):
                    totals = all_totals[i,j,:,k]
                    tails = all_tails[i,j,:,k]
                    half=len(totals)//2
                    for block,ix in [("full",slice(None)),("first",slice(half)),("second",slice(half,None))]:
                        tail=tails[ix].mean(0)
                        norm2=np.mean(totals[ix])
                        yield dict(eta=eta,site=tuple(map(int,site)),target=tuple(map(int,landing)),block=block,
                                   abs_degree=rank_from_tail(tail,1e-6,np.arange(len(tail))),
                                   rel_degree=rank_from_tail(tail,1e-6*norm2,np.arange(len(tail))),
                                   residual_degree_1024=np.sqrt(tail[-1]/norm2),
                                   omitted_degree_0=np.sqrt(tail[0]/norm2),norm=np.sqrt(norm2))


def abel_rows():
    path = RAW/"abel_ed.npz"
    if path.exists():
        d=np.load(path)
        for ix, rate in enumerate(d["rates"]):
            a=d["values"][:,ix]
            yield dict(file=path.name,rate=rate,n=len(a),block="ED",mean=a.mean(),
                       SE=a.std(ddof=1)/np.sqrt(len(a)))
    for path in sorted(RAW.glob("abel_contract_*.npz")):
        d=np.load(path)
        fac=float(d["rate"])/np.pi
        for key in ["full","first","second"]:
            means=fac*np.trapezoid(d[key],d["energies"],axis=0)
            row=dict(file=path.name,rate=float(d["rate"]),block=key,n=len(d["left"])//(1 if key=="full" else 2),
                     mean=means[0])
            row |= {f"rank{k}":mean for k,mean in zip(d["ranks"],means[1:])}
            yield row


def plot(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig,ax=plt.subplots(1,3,figsize=(11.6,3.8),layout="constrained")
    colors=plt.cm.viridis(np.linspace(.1,.87,len(ETA)))
    for eta,color in zip(ETA,colors):
        a=sorted((r for r in rows if r.get("eta")==eta and r.get("label","").startswith("square")
                  and r["spectrum"]==("scalar_1_0_first" if r["W"]==41 else "scalar_1_0_full")),
                 key=lambda r:r["W"])
        if a:
            ax[0].plot([r["W"] for r in a],[r["S_bits"] for r in a],"o-",ms=3,color=color,label=f"{eta:g}")
        a=[r for r in rows if r.get("eta")==eta and r.get("label") in ["square4","large4"]
           and r["spectrum"] in ["scalar_1_0_full","scalar_1_0_first","scalar_1_0_second"]]
        a=sorted(a,key=lambda r:r["n"]//(1 if r["spectrum"].endswith("full") else 2))
        if a:
            n=[r["n"]//(1 if r["spectrum"].endswith("full") else 2) for r in a]
            ax[1].plot(n,[r["rank_rel_1e-3"] for r in a],"o-",ms=3,color=color)
    for l,color in zip([4,12,20],plt.cm.plasma([.2,.5,.75])):
        a=sorted((r for r in rows if r.get("height")==l and str(r["file"]).startswith("time_")
                  and r["n"]==128 and not r["exterior"] and r["spectrum"].endswith("_scalar_1_0_full")),
                 key=lambda r:float(r["spectrum"].split("_")[0][1:]))
        if a:
            ax[2].plot([float(r["spectrum"].split("_")[0][1:]) for r in a],
                       [r["S_bits"] for r in a],"o-",ms=3,color=color,label=f"{2*l+1}")
    ax[0].set(xlabel="Seam length W",ylabel="Entropy (bits)",title="Nearest landing, E = 0, n = 512")
    ax[0].legend(title="η/J",frameon=False)
    ax[1].set(xscale="log",yscale="log",xlabel="Fields per half n",ylabel="Relative 10⁻³ rank",
              title="Sample-size check, W = 9")
    ax[2].set(xscale="log",xlabel="Jt",ylabel="Entropy (bits)",title="Nearest landing in time")
    ax[2].legend(title="W",frameon=False)
    fig.savefig(ROOT/"spectra.png",dpi=180)


if __name__ == "__main__":
    spectra=list(batch_spectra())
    write_csv("schmidt.csv",spectra)
    write_csv("ancilla.csv",list(ancilla_rows()))
    write_csv("locality.csv",list(local_rows()))
    write_csv("site.csv",list(site_rows()))
    write_csv("abel.csv",list(abel_rows()))
    plot(spectra)
