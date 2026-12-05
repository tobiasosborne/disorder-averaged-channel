from pathlib import Path
import csv,collections
import numpy as np
from statistics import mean,stdev
from math import sqrt
def read(name):return list(csv.DictReader(Path(name).open()))
for tag in ['1','03','01','003']:
    raw=read('rate'+tag+'.csv'); groups=collections.defaultdict(list)
    for r in raw:groups[r['seed']].append(r)
    cols=[]
    hist=collections.Counter()
    for seed,rows in groups.items():
        r=rows[-1]
        l=float(r['low']);h=float(r['high'])
        if h-l>.001:continue
        hist[int(r['L'])]+=1
        cols.append([float(r['open']),l,h,h-l,sum(float(x['seconds']) for x in rows)])
    if not cols:continue
    print(tag,hist,'open/lo/hi/width/time',np.mean(cols,axis=0),'maxwidth',max(x[3] for x in cols))
    def other(n):
        p=Path(n+tag+'.csv')
        return read(p) if p.exists() else []
    rr=other('rounded')
    if len(rr)>1:
        rr=np.array([[float(r[x]) for x in ('sample','extra_seconds','final_L')] for r in rr])
        print('rounded N,mean,se,cost,R',len(rr),rr[:,0].mean(),rr[:,0].std(ddof=1)/sqrt(len(rr)),rr[:,1:].mean(axis=0))
    ff=other('fixed')
    if ff: print('fixed secs',mean(float(r['seconds']) for r in ff))
    for L in [12,14,18,34]:
        paired=[[float(r['open']),float(rows[-1]['open'])] for rows in groups.values() for r in rows if int(r['L'])==L]
        if paired and len(paired)==len(cols):
            print('D',L,'mean open and difference vs last open',np.mean(paired,axis=0)[0],np.mean(np.diff(paired,axis=1)))
rows=read('tilt.csv');rep=collections.defaultdict(list)
for r in rows:rep[r['seed']].append(r)
arr=np.array([[[float(r[k]) for k in ('prior_w','prior_abel','tilt_w','tilt_abel')] for r in val] for val in rep.values()])
def summary(data):
    w,f,wt,ft=np.moveaxis(data,-1,0)
    c=.1
    Z=np.mean(w/(c+w))/np.mean(1/(c+wt))
    return np.array([f.mean(),Z,np.mean(ft/wt)*Z,w.mean()])
ests=summary(arr);jk=np.array([summary(np.delete(arr,k,0)) for k in range(len(arr))])
print('tilt: plain Abel/Z/tilted Abel/plain Z',ests,'cluster jackknife se',np.std(jk,axis=0)*np.sqrt(len(arr)-1))
if Path('matrix.csv').exists():
    groups=collections.defaultdict(list)
    for r in read('matrix.csv'):
        if float(r['diameter'])<=.001:groups[r['rate']].append(r['L'])
    print('full matrix stopping',dict(groups))
for tag,rate in [('1','1'),('03','.3'),('01','.1'),('003','.03')]:
    large={}
    for row in read('rate'+tag+'.csv'):large[row['seed']]=row
    small=read('patch11-'+rate+'.csv')
    lows=[];highs=[]; vals=[]; times=[]
    for row in small:
        r=large[row['seed']]
        vals.append(float(row['open']))
        lows.append(float(r['low'])-float(row['high']))
        highs.append(float(r['high'])-float(row['low']))
        times.append(float(row['seconds']))
    print('B11',rate,'mean open/paired lo/upper/num strictly low/seconds',np.mean(vals),np.mean(lows),np.mean(highs),sum(v>0 for v in lows),np.mean(times))
