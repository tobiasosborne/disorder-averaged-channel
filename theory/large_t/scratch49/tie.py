"""Literal reuse on outer straight edges in the stored gauge, with the same ket substitution for both readouts."""
from edges import *
from collections import defaultdict
def mapping(net,start):
    groups=defaultdict(list);rep={p:p for p in net.sites}
    for p,a in net.a.items():
        r=dist(p)
        if r<start or category(p)!='edge' or 0 in p:continue
        if not all(nbr(p,j) in net.a for j in range(4)):continue
        key=(r,p[0]>0,p[1]>0,a.shape[:4])
        groups[key].append(p)
    for ps in groups.values():
        pivot=min(ps,key=lambda p:(abs(abs(p[0])-abs(p[1])),p))
        for p in ps:rep[p]=pivot
    return rep
def run(prof):
    net=Net(prof,16 if prof=='C' else 20,.25)
    with (D/f'tie_{prof}.jsonl').open('w') as f:
        for i in range(64):
            net.step(i%2);t=(i+1)/4
            if t not in (8,16):continue
            base=net.dl
            for start in [6,9]:
                rep=mapping(net,start);cache={}
                def tied(p,det):
                    k=(rep[p],det>=0 and max(map(abs,p))<=det)
                    if k not in cache:cache[k]=base(k[0],100 if k[1] else -1)
                    return cache[k]
                net.dl=tied
                u,_=shell(net,10,16,prof=='F');v,_=shell(net,-1,16,prof=='F')
                data=dict(prof=prof,t=t,start=start,sites=len(rep),distinct=len(set(rep.values())),
                          tensors=len(cache),P10=u/v,norm=v*np.exp(2*net.logscale))
                f.write(json.dumps(data)+'\n');f.flush();print(data,flush=True)
                net.dl=base
if __name__=='__main__':run(sys.argv[1])
