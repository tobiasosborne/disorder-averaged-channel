"""Open angular MPS, moving its angular seam by adjacent swaps."""
from radial import *
import radial
profiles['F']=[(2,5),(5,4),(9,3),(17,2)]
def tt_split(a,phys,chi):
    ret=[]
    for d in phys[:-1]:
        a=a.reshape(a.shape[0]*d,-1)
        if min(a.shape)>2*chi+8:
            if a.shape[0]<=a.shape[1]:
                h=a@a.T; l=len(h)
                ev,u=la.eigh(h,subset_by_index=[l-chi,l-1],check_finite=False)
                u=u[:,::-1];a=u.T@a
            else:
                h=a.T@a;l=len(h)
                ev,v=la.eigh(h,subset_by_index=[l-chi,l-1],check_finite=False)
                q,r=la.qr(a@v[:,::-1],mode='economic',check_finite=False)
                u=q;a=r@v[:,::-1].T
        else:
            u,s,v=la.svd(a,full_matrices=False,check_finite=False)
            m=min(chi,max(1,int(sum(s>1.e-13*s[0]))))
            u=u[:,:m];a=s[:m,None]*v[:m]
        ret.append(u.reshape(-1,d,u.shape[1]))
    ret.append(a.reshape(a.shape[0],phys[-1],-1))
    return ret
def rightcanonical(r):
    for k in range(len(r)-1,0,-1):
        a=r[k]; q,h=la.qr(a.reshape(a.shape[0],-1).T,mode='economic',check_finite=False)
        r[k]=q.T.reshape(-1,*a.shape[1:]);r[k-1]=r[k-1]@h.T
def shell(net,det,chi):
    p=(0,0);b=net.dl(p,det)
    tags=[(p,nbr(p,j)) for j in range(4)]
    ring=tt_split(b[None,...,None],b.shape,chi)
    ranks=[max(a.shape[2] for a in ring)]
    last=max(map(dist,net.sites))
    for r in range(1,last+1):
        while tags[0][1]==tags[-1][1] and any(k[1]!=tags[0][1] for k in tags):
            rightcanonical(ring)
            for k in range(len(ring)-1):
                a,bb=ring[k:k+2];t=np.tensordot(a,bb,axes=(-1,0)).transpose(0,2,1,3)
                ring[k:k+2]=tt_split(t,t.shape[1:3],chi)
            tags=tags[1:]+tags[:1]
        rightcanonical(ring)
        link=np.ones((1,1));new=[];nt=[]
        end=0;c=chi if r<7 else min(chi,8)
        while end<len(tags):
            start=end;p=tags[end][1]
            while end<len(tags) and tags[end][1]==p:end+=1
            incoming=[dirs.index((u[0]-p[0],u[1]-p[1])) for u,v in tags[start:end]]
            out=[j for j in range(4) if nbr(p,j) in net.a and dist(nbr(p,j))>r]
            out.sort(key=lambda j:((angle((2*p[0]+dirs[j][0],2*p[1]+dirs[j][1]))-angle(p)+math.pi)%(2*math.pi))-math.pi)
            miss=[j for j in range(4) if j not in incoming+out]
            b=net.dl(p,det).transpose(incoming+out+miss)
            dims=list(b.shape[len(incoming):len(incoming)+len(out)])
            b=b.reshape(np.prod(b.shape[:len(incoming)]),-1)
            t=link
            for a in ring[start:end]:t=np.tensordot(t,a,axes=(-1,0))
            l,rr=t.shape[0],t.shape[-1]
            t=(t.reshape(l,-1,rr).transpose(0,2,1)@b).transpose(0,2,1)
            if out:
                parts=tt_split(t,dims,c)
                a=parts[-1]; h,s,v=la.svd(a.reshape(-1,a.shape[-1]),full_matrices=False,check_finite=False)
                m=min(c,max(1,int(sum(s>1.e-13*s[0]))))
                parts[-1]=h[:,:m].reshape(*a.shape[:2],m)
                link=s[:m,None]*v[:m]
                new+=parts;nt.extend((p,nbr(p,j)) for j in out)
            else:link=t[:,0,:]
        if not new:return link.item(),ranks
        new[-1]=new[-1]@link;ring=new;tags=nt
        ranks.append(max(a.shape[2] for a in ring))
    raise RuntimeError
if __name__=='__main__':
    run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),
        list(map(int,sys.argv[5:])),contract=shell,prefix='stable')
