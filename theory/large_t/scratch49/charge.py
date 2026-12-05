"""Audit occupation conservation in the stored site bases; no modification of a gate."""
from radial import *
import stable
def spectrum_q(net,p,i,weighted):
    a=net.a[p]
    others=[j for j in range(4) if j!=i]
    shape=[a.shape[j] for j in others]+[2]
    infer=np.full(shape,int(p==(0,0)),int)-np.arange(2)
    for k,j in enumerate(others):
        key=edge(p,nbr(p,j));q=net.charge.get(key,np.zeros(1,int))
        sh=[1]*4;sh[k]=len(q)
        infer=infer-(1 if j<2 else -1)*q.reshape(sh)
    if i>=2:infer=-infer
    if weighted:
        for j in range(4):
            key=edge(p,nbr(p,j))
            if key in net.lam:a=scaled(a,net.lam[key],j)
    mass=np.sum(np.square(a.transpose(others+[5,i,4])),axis=-1).reshape(-1,a.shape[i])
    return {int(q):mass[infer.ravel()==q].sum(0) for q in np.unique(infer)}
class Audit(Net):
    def __init__(self,*args):
        super().__init__(*args);self.charge={k:np.zeros(1,int) for k in self.lam}
    def hop(self,p,i,q):
        super().hop(p,i,q)
        L=spectrum_q(self,p,i,True);R=spectrum_q(self,q,i+2,True)
        a=sum(L.values());b=sum(R.values())
        vals=sorted(set(L)|set(R))
        probs=np.array([L.get(k,0)/a+R.get(k,0)/b for k in vals])
        self.charge[edge(p,q)]=np.take(vals,np.argmax(probs,axis=0))
def defects(n,w):
    out=[]
    for p in n.sites:
        i=next(i for i in range(4) if nbr(p,i) in n.a)
        z=spectrum_q(n,p,i,w);q=n.charge[edge(p,nbr(p,i))]
        bad=sum(v[q!=k].sum() for k,v in z.items());tot=sum(v.sum() for v in z.values())
        out.append(bad/tot)
    return max(out)
if __name__=='__main__':
    prof=sys.argv[1];net=Audit(prof,16 if prof=='C' else 20,.25)
    for i in range(32):net.step(i%2)
    fn=__import__('angular').shell if prof=='C' else stable.shell
    z=fn(net,-1,16)[0]
    print(prof,'weighted local forbidden squared fraction',defects(net,True),
          'unweighted',defects(net,False),'all-empty readout',fn(net,30,16)[0]/z)
