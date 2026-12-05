from common import *
import angular,stable,radial
from radial import profiles,dist,nbr,edge
def direct(net,R):
    args=[];keys={k:i for i,k in enumerate(net.lam)}
    for p in net.sites:
        ax=[];sel=[]
        for j in range(4):
            q=nbr(p,j)
            if q in net.a:ax.append(keys[edge(p,q)]);sel.append(slice(None))
            else:sel.append(0)
        args.extend([net.dl(p,R)[tuple(sel)],ax])
    return np.einsum(*args,[],optimize='greedy')
profiles['test']=[(2,2)]
net=radial.Net('test',3,.25)
for i in range(4):net.step(i%2)
# For an exact angular check remove radial chi taper in stable: r<7 already has no taper.
for R in [-1,0,1]:
    a=direct(net,R);b=stable.shell(net,R,128)[0]
    print('loop',R,a,b,abs(a-b));assert abs(a-b)<2e-10
profiles['star']=[(1,16)]
net=radial.Net('star',3,.125)
for i in range(4):net.step(i%2)
w,v=special.roots_hermitenorm(3);v/=v.sum()
ref=0
for js in itertools.product(range(3),repeat=len(net.sites)):
    psi=np.array([complex(p==(0,0)) for p in net.sites])
    phase=np.exp(-1j*2.309*net.dt*w[list(js)]/2)
    for i in range(4):
        psi*=phase
        for seq in net.colors[::(-1 if i%2 else 1)]:
            for p,k,q in seq:
                ix=[net.sites.index(p),net.sites.index(q)]
                psi[ix]=np.cos(net.dt)*psi[ix]+1j*np.sin(net.dt)*psi[ix[::-1]]
        psi*=phase
    ref+=np.prod(v[list(js)])*sum(abs(psi[k])**2 for k,p in enumerate(net.sites) if p!=(0,0))
norm=direct(net,-1)*np.exp(2*net.logscale)
val=direct(net,0)/direct(net,-1)
print('unitary untruncated star',norm,val,ref);assert abs(val-ref)<2e-9 and abs(norm-1)<2e-9
from envtree import probes,initial
# Direct density to the exterior versus marked spectral expression.
V=2.309*np.random.default_rng(49700).normal(size=(16,16));b=.1;ids=np.array([249])
e,t=spectrum(V);m=int(np.ceil(64/b));E=-16+(ids[0]+.5)*32/m
H=patch.hopping(16,16).astype(complex);H.flat[::257]=V.ravel()-E-1j*b
o=8*17;g=la.solve(H,np.eye(256)[:,o]);outside=np.max(abs(np.indices((16,16))-8),axis=0).ravel()>1
v1=32/np.pi*b*np.sum(abs(g[outside])**2);v2=obs(V,b,ids)
print('pilot density',v1,v2);assert abs(v1-v2)<1e-11
