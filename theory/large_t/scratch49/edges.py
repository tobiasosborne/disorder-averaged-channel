"""Cache diamond geometry. Measure the virtual edges and angular links of complete and clipped shells."""
from common import *
import angular,stable,radial,json,math,statistics
from functools import lru_cache
from radial import dirs,dist,angle,nbr,edge,cap,Net
@lru_cache(maxsize=4)
def plan(sites):
    sites=set(sites);o=(0,0)
    tags=[(o,nbr(o,j)) for j in range(4)]
    result=[]
    for r in range(1,max(map(dist,sites))+1):
        turn=0
        while tags[0][1]==tags[-1][1] and any(k[1]!=tags[0][1] for k in tags):
            tags=tags[1:]+tags[:1];turn+=1
        groups=[];new=[];end=0
        while end<len(tags):
            start=end;p=tags[end][1]
            while end<len(tags) and tags[end][1]==p:end+=1
            incoming=[dirs.index((u[0]-p[0],u[1]-p[1])) for u,v in tags[start:end]]
            out=[j for j in range(4) if nbr(p,j) in sites and dist(nbr(p,j))>r]
            out.sort(key=lambda j:((angle((2*p[0]+dirs[j][0],2*p[1]+dirs[j][1]))-angle(p)+math.pi)%(2*math.pi))-math.pi)
            miss=[j for j in range(4) if j not in incoming+out]
            groups.append((p,start,end,tuple(incoming+out+miss),len(out)))
            new.extend((p,nbr(p,j)) for j in out)
        result.append((r,turn,groups,new));tags=new
    return result
def category(p):
    if max(map(abs,p))>=12:return 'wall'
    return 'corner' if 0 in p else 'edge'
def summary(values):
    return {'max':max(values),'median':float(np.median(values)),'count':len(values)} if values else None
def profile(tags,ring,net):
    d={k:[] for k in ('corner','edge','wall')};links={k:[] for k in d}
    for (p,q),a in zip(tags,ring):d[category(p)].append(len(net.lam[edge(p,q)]))
    # The open seam joins the last to the first via a link of dimension one. Exclude it.
    for i in range(len(ring)-1):
        types=[category(tags[j][0]) for j in (i,i+1)]
        k='wall' if 'wall' in types else 'corner' if 'corner' in types else 'edge'
        links[k].append(ring[i].shape[-1])
    return {'D':{k:summary(v) for k,v in d.items()},'chi':{k:summary(v) for k,v in links.items()}}
def shell(net,det,chi,stable_split):
    split=stable.tt_split if stable_split else radial.tt_split
    b=net.dl((0,0),det);ring=split(b[None,...,None],b.shape,chi)
    stats=[]
    for r,turn,groups,nt in plan(tuple(net.sites)):
        for _ in range(turn):
            angular.rightcanonical(ring)
            for k in range(len(ring)-1):
                a,bb=ring[k:k+2];t=np.tensordot(a,bb,axes=(-1,0)).transpose(0,2,1,3)
                ring[k:k+2]=split(t,t.shape[1:3],chi)
        angular.rightcanonical(ring);link=np.ones((1,1));new=[]
        c=(chi if r<7 else min(chi,8)) if stable_split else min(chi,cap(r,net.prof)**2)
        for p,start,end,axes,nout in groups:
            n=end-start;b=net.dl(p,det).transpose(axes)
            dims=list(b.shape[n:n+nout]);b=b.reshape(np.prod(b.shape[:n]),-1)
            t=link
            for a in ring[start:end]:t=np.tensordot(t,a,axes=(-1,0))
            l,rr=t.shape[0],t.shape[-1]
            t=(t.reshape(l,-1,rr).transpose(0,2,1)@b).transpose(0,2,1)
            if nout:
                parts=split(t,dims,c);a=parts[-1]
                h,s,v=la.svd(a.reshape(-1,a.shape[-1]),full_matrices=False,check_finite=False)
                m=min(c,max(1,int(sum(s>1.e-13*s[0]))))
                parts[-1]=h[:,:m].reshape(*a.shape[:2],m);link=s[:m,None]*v[:m]
                new+=parts
            else:link=t[:,0,:]
        if not new:return link.item(),stats
        new[-1]=new[-1]@link;ring=new;stats.append(profile(nt,ring,net))
    raise RuntimeError
def occ(net,p):
    a=net.a[p]
    for j in range(4):
        q=nbr(p,j)
        if q in net.a and dist(q)>dist(p):a=radial.scaled(a,net.lam[edge(p,q)],j)
    return float((a[...,1]**2).sum()/(a*a).sum())
def run(prof):
    net=Net(prof,16 if prof=='C' else 20,.25);c=16
    with (D/f'edges_{prof}.jsonl').open('w') as f:
        for i in range(64):
            net.step(i%2);t=(i+1)/4
            if t not in [1,4,8,16]:continue
            u,stats=shell(net,10,c,prof=='F');v,normal=shell(net,-1,c,prof=='F')
            tests={str(r):[occ(net,(k,r-k)) for k in range(1,r)] for r in (4,6,8,10)}
            data=dict(t=t,prof=prof,chi=c,det=stats,normal=normal,ratio=u/v,edge_fraction=tests)
            f.write(json.dumps(data)+'\n');f.flush()
            print(prof,t,u/v,stats[5],tests['6'],flush=True)
if __name__=='__main__':run(sys.argv[1])
