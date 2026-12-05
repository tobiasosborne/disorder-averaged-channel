"""Summarize preserved sample outputs without new random draws."""
from collections import defaultdict
import csv
from decimal import Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name, pipe=False):
    with (HERE/(name+".csv")).open() as f:
        if pipe:
            it=csv.reader(f)
            next(it)
            return list(it)
        return list(csv.DictReader(f))


def sweeps():
    def grouped(fn):
        cases=defaultdict(list)
        for r in read(fn):
            cases[r["seed"]].append(r)
        return cases
    for fn in ("rate01","rate003","rate001","rerun_dense01","rerun_dense003"):
        cases=grouped(fn)
        elapsed=[]
        lo,hi=[],[]
        for seed,rows in cases.items():
            r=rows[-1]
            seconds=sum(float(r.get("elapsed_seconds",r.get("seconds"))) for r in rows)
            a,b=Decimal(r["low"]),Decimal(r["high"])
            elapsed.append(seconds)
            lo.append(a)
            hi.append(b)
            print(fn,seed,'radius',r["L"],'time',round(seconds,3),"bounds",a,b,"width",b-a)
        if elapsed:
            print(fn,'mean',round(np.mean(elapsed),3),"mean endpoints",sum(lo)/len(lo),sum(hi)/len(hi),
                  "maxwidth",max(b-a for a,b in zip(lo,hi)))


def diagnostics():
    rows=read("cylinder",True)
    c=defaultdict(list)
    for _,_,length,_,b,stat,*vals in rows:
        c[(int(length),float(b),stat)].append(list(map(float,vals)))
    for b in (.5,.15,.05,.015):
        for length in (64,128):
            s=lambda stat: np.array(c[(length,b,stat)])
            tags="one_cut","two_seams"
            d=np.array([4,8,12,16,24,32])
            y=[np.mean(s(f'log_abs_d{k}')[:,0]) for k in d]
            length_fit=-1/np.polyfit(d,y,1)[0]
            print("cyl",b,length,"diag_qmedian",np.median(s("diag_quantiles"),axis=0),
                  "per-tol maxima",[s(tag).max(axis=0).astype(int).tolist() for tag in tags],
                  'geom_lengths',round(length_fit,3),'logs d=4,32', np.round([y[0],y[-1]],3),
                  'max depth differences',np.max(s("depth_diff"),axis=0))
    rows=read("diamond",True)
    d=defaultdict(list)
    for _,_,r,depth,b,stat,*vals in rows:
        r,depth,b=int(r),int(depth),float(b)
        if stat=="depth_diff":
            print("dia depth difference",r,depth,b,vals)
        elif depth==48 and stat not in ("seconds",):
            if "_j" in stat:
                j=int(stat.split("_j")[1])
                stat=f"j{j}" if j<17 else "mid_window"
            elif "_full" in stat:
                stat="full_edge"
            d[(r,b,stat)].append(list(map(float,vals)))
    for b in (.5,.15,.05,.015):
        for r in (65,97,129):
            tags="j8","j16","mid_window","full_edge","two_seams"
            print("dia",b,r,'per-tol maxima',
                  [np.max(d[r,b,t],axis=0).astype(int).tolist() for t in tags],
                  'medians at 1e-3',[np.median(d[r,b,t],axis=0)[1] for t in tags])

    for _,_,r,depth,b,stat,*vals in read("deep",True):
        if stat!="seconds":
            print("deep diamond",r,depth,b,stat,vals)


if __name__=="__main__":
    sweeps()
    diagnostics()
