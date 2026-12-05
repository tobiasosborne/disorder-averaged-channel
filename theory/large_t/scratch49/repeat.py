import safeguard as sg
import envtree as et
from common import *
import json
def run(n,rep):
    N=16;b=.03;m=int(np.ceil(64/b))
    design,_,_=plain(N,b,32*m,49800+rep)
    sg.probes=lambda *args:et.probes(*args,rep=rep)
    best=None;sweeps=[]
    for row in sg.series(N,n,b,'response'):
        sweeps.append(row['est']);val=row['est']
        if best is not None and abs(val-design)>=abs(best-design)-.001:break
        best=val
    charge=row['charge']+32*m
    iid,raw,last=plain(N,b,charge,49900+rep+n*100)
    result=dict(n=n,rep=rep,design=design,best=best,sweeps=sweeps,charge=charge,plain=iid,tail=last)
    np.save(D/f'repeatplain_{n}_{rep}.npy',raw)
    return result
if __name__=='__main__':
    n=int(sys.argv[1])
    with (D/f'repeat_{n}.jsonl').open('w') as f:
        for i in range(1,9):
            r=run(n,i);f.write(json.dumps(r)+'\n');f.flush();print(n,i,r['best'],r['plain'],flush=True)
