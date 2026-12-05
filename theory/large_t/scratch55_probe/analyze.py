# SAMPLED, floating point. Reads probe_L*.json and prints means with standard errors.
import json, glob, numpy as np, sys
def ms(a):
    a=np.array(a); return a.mean(), a.std(ddof=1)/np.sqrt(len(a))
files=sorted(glob.glob('probe_L*.json'))
R={}
for f in files:
    d=json.load(open(f)); R[d['L']]=d
Ls=sorted(R)
states=list(R[Ls[0]]['out'].keys())
print('fields:',{L:R[L]['nf'] for L in Ls})
print('\nENERGY of launch (J=1): mean, pooled std, weight in |E|<2J   [L=%d]'%Ls[-1])
d=R[Ls[-1]]
for s in states:
    m1=np.array(d['en'][s]['m1']); m2=np.array(d['en'][s]['m2']); c=np.array(d['en'][s]['centre'])
    print(f'{s:8s} mean {m1.mean():+.3f}  std {np.sqrt(m2.mean()-m1.mean()**2):.3f}  centre weight {c.mean():.3f}')
for det in ('sharp10','smooth10','sharp15','r2'):
    print(f'\nDETECTOR {det}: plateau (infinite-time average) by patch side')
    for s in states:
        row=[]
        for L in Ls:
            m,e=ms(R[L]['out'][s][det]['inf']); row.append(f'L={L}: {m:.4f}({e:.4f})')
        print(f'{s:8s} '+'   '.join(row))
L=Ls[-1] if len(sys.argv)<2 else int(sys.argv[1])
d=R[L]
times=[k for k in d['out'][states[0]]['sharp10'] if k!='inf']
for det in ('sharp10','smooth10'):
    print(f'\nDETECTOR {det}, L={L}: value(t) - plateau, mean over fields (paired), SE')
    print('state    '+' '.join(f'{t:>9s}' for t in times))
    for s in states:
        inf=np.array(d['out'][s][det]['inf']); row=[]
        for t in times:
            x=np.array(d['out'][s][det][t])-inf; row.append(f'{x.mean():+.4f}')
        se=(np.array(d['out'][s][det][times[-1]])-inf).std(ddof=1)/np.sqrt(len(inf))
        print(f'{s:8s} '+' '.join(f'{r:>9s}' for r in row)+f'   (SE~{se:.4f})')
