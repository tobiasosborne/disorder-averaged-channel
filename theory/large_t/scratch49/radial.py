"""One tensor per site. Bond axes E,N,W,S then field and particle."""
from common import *
import json,math
from collections import defaultdict
dirs=[(1,0),(0,1),(-1,0),(0,-1)]
profiles={'A':[(3,2)],'B':[(3,3),(7,2)],'C':[(3,4),(7,3),(13,2)],'D':[(2,6),(5,4),(9,3),(17,2)],'E':[(2,8),(5,6),(9,4),(17,2)]}
def dist(p):return abs(p[0])+abs(p[1])
def nbr(p,i):return tuple(p[k]+dirs[i][k] for k in (0,1))
def angle(p):return math.atan2(p[1],p[0])%(2*math.pi)
def edge(p,q):return tuple(sorted((p,q)))
def cap(r,prof):return next((d for end,d in profiles[prof] if r<end),1)
def scaled(a,v,i):
    sh=[1]*a.ndim;sh[i]=len(v)
    return a*v.reshape(sh)
class Net:
    def __init__(self,prof,levels,dt):
        self.prof=prof; self.dt=dt
        R=profiles[prof][-1][0]
        self.sites=[(x,y) for x in range(-12,13) for y in range(-12,13) if abs(x)+abs(y)<=R]
        self.a={};self.lam={};self.colors=[[] for _ in range(4)]
        self.gates={}
        for parity in (0,1):
            g=np.eye(4);g[1,1]=g[2,2]=np.cos(dt)
            g[2,1]=(-1 if parity==0 else 1)*np.sin(dt)
            g[1,2]=-g[2,1];self.gates[parity]=g.reshape(2,2,2,2)
        q=np.diag(np.sqrt(np.arange(1,levels)),1);e,u=la.eigh(q+q.T)
        phase=1j**np.arange(levels)
        self.ons=((u*np.exp(-1j*2.309*dt*e/2))@u.T*phase[None,:]/phase[:,None]).real
        for p in self.sites:
            a=np.zeros((1,1,1,1,levels,2),float)
            a[0,0,0,0,0,int(p==(0,0))]=1
            self.a[p]=a
        for p in self.sites:
            for i in (0,1):
                q=nbr(p,i)
                if q in self.a:
                    self.colors[2*i+p[i]%2].append((p,i,q))
                    self.lam[edge(p,q)]=np.ones(1)
        self.logscale=0.
    def factor(self,p,i):
        a=self.a[p]
        others=[j for j in range(4) if j!=i]
        dims=[a.shape[j] for j in others]+[a.shape[4]]
        for j in others:
            key=edge(p,nbr(p,j))
            if key in self.lam:a=scaled(a,self.lam[key],j)
        order=others+[4,5,i]
        a=a.transpose(order).reshape(np.prod(dims),2*a.shape[i])
        Q,R=la.qr(a,mode='economic',check_finite=False)
        return Q,R.reshape(len(R),2,-1),dims,order
    def restore(self,p,i,Q,B,dims,order):
        a=(Q@B.reshape(len(B),-1)).reshape(*dims,2,-1).transpose(np.argsort(order))
        for j in range(4):
            k=edge(p,nbr(p,j))
            if j!=i and k in self.lam:a=scaled(a,1/self.lam[k],j)
        self.a[p]=a
    def hop(self,p,i,q):
        k=edge(p,q);j=i+2
        Q,A,ds,order=self.factor(p,i)
        Z,B,es,ord2=self.factor(q,j)
        v=np.einsum('apk,bqk,xy pq->axby',A*self.lam[k],B,self.gates[dist(p)%2],optimize=True)
        U,s,V=la.svd(v.reshape(2*len(A),2*len(B)),full_matrices=False,check_finite=False)
        d=min(cap(min(dist(p),dist(q)),self.prof),int(np.sum(s>1e-10*s[0])))
        self.logscale+=np.log(s[0]);self.lam[k]=s[:d]/s[0]
        self.restore(p,i,Q,U[:,:d].reshape(len(A),2,d),ds,order)
        self.restore(q,j,Z,V[:d].T.reshape(len(B),2,d),es,ord2)
    def step(self,rev):
        for p,a in self.a.items():a[...,1]=a[...,1]@self.ons.T
        for bonds in self.colors[::(-1 if rev else 1)]:
            for p,i,q in bonds:self.hop(p,i,q)
        for p,a in self.a.items():a[...,1]=a[...,1]@self.ons.T
    def dl(self,p,det):
        a=self.a[p]
        for j in range(4):
            q=nbr(p,j)
            if q in self.a and dist(q)>dist(p):a=scaled(a,self.lam[edge(p,q)],j)
        if det>=0 and max(map(abs,p))<=det:a=a[...,:1]
        shape=a.shape[:4]
        x=a.reshape(np.prod(shape),-1)
        b=(x.conj()@x.T).reshape(*shape,*shape).transpose(0,4,1,5,2,6,3,7).reshape(tuple(d*d for d in shape))
        return b
def tt_split(a,phys,chi):
    ret=[]
    for d in phys[:-1]:
        a=a.reshape(a.shape[0]*d,-1)
        if min(a.shape)>max(32,2*chi+8):
            # Deterministic seeded subspace iteration for the leading left space.
            rng=np.random.default_rng(49501)
            omega=rng.standard_normal((a.shape[1],chi+8))
            q,_=la.qr(a@omega,mode='economic',check_finite=False)
            q,_=la.qr(a@(a.T@q),mode='economic',check_finite=False)
            h,s,v=la.svd(q.T@a,full_matrices=False,check_finite=False)
            u=q@h
        else:u,s,v=la.svd(a,full_matrices=False,check_finite=False)
        n=min(chi,max(1,int(sum(s>1e-13*s[0]))))
        ret.append(u[:,:n].reshape(-1,d,n))
        a=s[:n,None]*v[:n]
    ret.append(a.reshape(a.shape[0],phys[-1],-1))
    return ret
def shell(net,det,chi):
    p=(0,0); b=net.dl(p,det)
    tags=[(p,nbr(p,j)) for j in range(4)]
    ring=tt_split(b[None,...,None],b.shape,chi)
    ranks=[max(a.shape[2] for a in ring)]
    last=max(map(dist,net.sites))
    for r in range(1,last+1):
        for p in sorted((p for p in net.sites if dist(p)==r),key=angle):
            # Select the cyclic run ending at this vertex.
            match=[v==p for u,v in tags]
            k=next((k for k in range(len(tags)) if match[k] and not match[k-1]),0)
            ring=ring[k:]+ring[:k];tags=tags[k:]+tags[:k]
            n=sum(match); assert all(v==p for u,v in tags[:n])
            incoming=[dirs.index((u[0]-p[0],u[1]-p[1])) for u,v in tags[:n]]
            outgoing=[j for j in range(4) if nbr(p,j) in net.a and dist(nbr(p,j))>r]
            # Counterclockwise order of outgoing bond midpoints about radial direction.
            outgoing.sort(key=lambda j:((angle((2*p[0]+dirs[j][0],2*p[1]+dirs[j][1]))-angle(p)+math.pi)%(2*math.pi))-math.pi)
            missing=[j for j in range(4) if j not in incoming+outgoing]
            b=net.dl(p,det).transpose(incoming+outgoing+missing)
            di=[b.shape[i] for i in range(n)];do=list(b.shape[n:n+len(outgoing)])
            b=b.reshape(np.prod(di),-1)
            t=ring[0]
            for a in ring[1:n]:t=np.tensordot(t,a,axes=([-1],[0]))
            l,rr=t.shape[0],t.shape[-1]
            t=(t.reshape(l,-1,rr).transpose(0,2,1)@b).transpose(0,2,1)
            if outgoing:
                ring=tt_split(t,do,min(chi,cap(r,net.prof)**2))+ring[n:]
                tags=[(p,nbr(p,j)) for j in outgoing]+tags[n:]
            else:
                tags=tags[n:];ring=ring[n:]
                t=t[:,0,:]
                if not ring:
                    assert not tags
                    return np.trace(t),ranks
                ring[0]=np.tensordot(t,ring[0],axes=(1,0))
        # Bring every surviving angular link to the shell cap, including old links.
        c=min(chi,cap(r,net.prof)**2)
        for k in range(len(ring)):
            j=(k+1)%len(ring);a=ring[k];b=ring[j]
            if a.shape[-1]<=c:continue
            u,ra=la.qr(a.reshape(-1,a.shape[-1]),mode='economic',check_finite=False)
            v,rb=la.qr(b.reshape(b.shape[0],-1).T,mode='economic',check_finite=False)
            h,s,g=la.svd(ra@rb.T,full_matrices=False,check_finite=False)
            m=min(c,len(s));s=np.sqrt(s[:m])
            ring[k]=((u@h[:,:m])*s).reshape(*a.shape[:2],m)
            ring[j]=(s[:,None]*(g[:m]@v.T)).reshape(m,*b.shape[1:])
        ranks.append(max(a.shape[2] for a in ring))
    raise RuntimeError
def run(prof,levels,dt,end,chis,contract=shell,prefix="real"):
    net=Net(prof,levels,dt)
    prep=0.;key=f'{prof}_{levels}_{dt}'
    fn=D/f'{prefix}_{key}.jsonl'
    with fn.open('w') as f:
        for i in range(round(end/dt)):
            start=time.process_time();net.step(i%2);prep+=time.process_time()-start
            t=(i+1)*dt
            if abs(t-round(t))>1.e-7:continue
            for chi in chis:
                start=time.process_time()
                z,c0=contract(net,-1,chi)
                v,c1=contract(net,1,chi)
                if profiles[prof][-1][0]>10:w,c10=contract(net,10,chi)
                else:w,c10=0*z,c0
                actual=[max((len(vv) for (a,b),vv in net.lam.items() if min(dist(a),dist(b))==r),default=1) for r in range(profiles[prof][-1][0])]
                item=dict(t=t,cap=chi,D=actual,chi=c0,chi1=c1,chi10=c10,P1=float((v/z).real),P10=float((w/z).real),norm=float(z.real*np.exp(2*net.logscale)),imag=float(max(abs(x.imag) for x in [v/z,w/z])),prep=prep,read=time.process_time()-start,params=sum(a.size for a in net.a.values()))
                f.write(json.dumps(item)+'\n');f.flush()
                print(prof,t,chi,item['P1'],item['P10'],item['norm'],flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),list(map(int,sys.argv[5:])))
