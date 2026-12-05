"""One incoming normalized plane wave on the periodic 48 by 48 square."""
from pathlib import Path
import numpy as np
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from PIL import Image,ImageDraw
D=Path(__file__).parent
L=48; K=(9,5); times=(0.5,2.,8.); ns=160; seed=530240
rng=np.random.default_rng(seed)
line=diags([np.ones(L-1),np.ones(L-1),[1],[1]],[1,-1,L-1,1-L],shape=(L,L))
hop=-(kron(eye(L),line)+kron(line,eye(L))).tocsr()
x,y=np.indices((L,L))
inc=np.exp(2j*np.pi*(K[0]*x+K[1]*y)/L).ravel()/L
raw=np.empty((ns,3,L,L)); sums=np.zeros((3,L,L)); shots=np.zeros((ns,3,4),complex)
for i in range(ns):
    v=rng.normal(size=L*L)*2.309
    op=-1j*(hop+diags(v))
    for j,t in enumerate(times):
        state=expm_multiply(t*op,inc,traceA=-1j*t*v.sum())
        amp=np.fft.fft2(state.reshape(L,L))/L
        prob=abs(amp)**2
        assert abs(prob.sum()-1)<1e-10
        raw[i,j]=prob
        sums[j]+=prob
        shots[i,j]=[amp[K],prob[K],prob[-K[0],-K[1]],prob[6,12]]
means=sums/ns
np.savez_compressed(D/'sample.npz',mean=means,probabilities=raw,shots=shots,times=times,seed=seed,incoming=K,side=L)
def beam(a):
    return (abs(a.sum())**2-np.vdot(a,a).real)/(len(a)*(len(a)-1))
for j,t in enumerate(times):
    a=shots[:,j,0]; leave=np.array([beam(np.delete(a,i)) for i in range(ns)])
    print(t,beam(a),(leave.std()*np.sqrt(ns-1)),*means[j][[K[0],-K[0],6],[K[1],-K[1],12]]*L**2)
# Common capped density scale, remove coherent atom for the image alone.
im=Image.new('RGB',(800,322),'white'); draw=ImageDraw.Draw(im)
draw.text((10,7),'Sampled scattered momentum density   |   48 x 48 torus   |   160 fields',fill='black')
for j,t in enumerate(times):
    vals=means[j].copy(); vals[K]-=beam(shots[:,j,0])
    pix=np.clip(np.fft.fftshift(vals.T)*L**2/4,0,1)
    colors=np.array([[10,18,53],[42,78,129],[31,151,154],[200,216,110],[255,238,140]])
    u=np.minimum((pix*4).astype(int),3); f=(pix*4-u)[:,:,None]
    tile=Image.fromarray(((1-f)*colors[u]+f*colors[u+1]).astype('uint8')[::-1]).resize((240,240),Image.Resampling.NEAREST)
    off=12+260*j; im.paste(tile,(off,51));draw.text((off,30),f'Jt = {t:g}',fill='black')
    for s,col in [(1,'white'),(-1,'red')]:
        xx=off+(24+s*K[0])*5+2; yy=51+(23-s*K[1])*5+2
        draw.ellipse((xx-5,yy-5,xx+5,yy+5),outline=col,width=1)
draw.text((12,300),'k_x right, k_y up; white = incoming, red = reversed.  Density scale: dark 0, teal 2, yellow >=4.',fill='black')
im.save(D/'sample.png')
