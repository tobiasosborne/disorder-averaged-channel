# Owner model's quick probe (SAMPLED, floating point; not a result of the record).
# Smeared launch states and smooth detectors for the 2D Gaussian Anderson model on an open square patch.
# usage: probe.py L nfields seed
import sys, numpy as np, json, time
L=int(sys.argv[1]); nf=int(sys.argv[2]); seed=int(sys.argv[3])
J=1.0; sigma=2.309; R=10; h=L//2
N=L*L
xs,ys=np.meshgrid(np.arange(L)-h,np.arange(L)-h,indexing='ij'); X=xs.ravel(); Y=ys.ravel()
idx=np.arange(N).reshape(L,L)
A=np.zeros((N,N))
A[idx[:-1,:].ravel(),idx[1:,:].ravel()]=1; A[idx[1:,:].ravel(),idx[:-1,:].ravel()]=1
A[idx[:,:-1].ravel(),idx[:,1:].ravel()]=1; A[idx[:,1:].ravel(),idx[:,:-1].ravel()]=1
r2=X**2+Y**2
def packet(w,k0):
    if w==0: p=np.zeros(N,complex); p[idx[h,h]]=1; return p
    p=np.exp(-r2/(4*w*w))*np.exp(1j*(k0[0]*X+k0[1]*Y)); return p/np.linalg.norm(p)
states={}
for w in (0,1,2,3):
    for name,k0 in (('k0',(0,0)),('kc',(np.pi/2,np.pi/2))):
        if w==0 and name=='kc': continue
        states[f'w{w}_{name}']=packet(w,k0)
det={'sharp10':(np.maximum(abs(X),abs(Y))>10).astype(float),
     'sharp15':(np.maximum(abs(X),abs(Y))>15).astype(float),
     'smooth10':1-np.exp(-r2/100.0),
     'r2':r2.astype(float)}
times=[1,2,4,8,16,32,64,128,256,1024,4096]
P0=np.array([states[s] for s in states]).T  # N x S
out={s:{d:{'inf':[], **{str(t):[] for t in times}} for d in det} for s in states}
en={s:{'m1':[], 'm2':[], 'centre':[]} for s in states}
rng=np.random.default_rng(seed); t0=time.time()
for f in range(nf):
    v=rng.standard_normal(N)
    E,V=np.linalg.eigh(-J*A+np.diag(sigma*v))
    C=V.T@P0                      # N x S complex
    W=abs(C)**2
    V2=V*V
    pinf=V2@W                     # N x S
    for j,s in enumerate(states):
        en[s]['m1'].append(float(W[:,j]@E)); en[s]['m2'].append(float(W[:,j]@E**2)); en[s]['centre'].append(float(W[abs(E)<2*J,j].sum()))
        for d in det: out[s][d]['inf'].append(float(det[d]@pinf[:,j]))
    for t in times:
        pt=abs(V@(np.exp(-1j*E*t)[:,None]*C))**2
        for j,s in enumerate(states):
            for d in det: out[s][d][str(t)].append(float(det[d]@pt[:,j]))
    print(f, round(time.time()-t0,1), flush=True)
res={'L':L,'nf':nf,'seed':seed,'sigma':sigma,'out':out,'en':en}
json.dump(res,open(f'probe_L{L}_s{seed}.json','w'))
