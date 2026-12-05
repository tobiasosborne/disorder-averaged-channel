"""Verify all billings, accepted sweep indices, output and plain partial-field values."""
from common import *
import json
stats=[]
for N in (16,32):
    worst=0.;peak=0.;count=0
    for f in sorted(D.glob(f'safe_{N}_*.json')):
        obj=json.loads(f.read_text());n=obj['n'];b=obj['b'];mode=obj['mode']
        m=int(np.ceil(64/b));raw=obj['data'];target=obj['target'];ests=[a['est'] for a in raw]
        assert all(abs(v-target)<abs(u-target)-.001 for u,v in zip(ests[:-2],ests[1:-1]))
        assert abs(ests[-1]-target)>=abs(ests[-2]-target)-.001 and obj['est']==ests[-2]
        assert obj['q']==raw[-1]['charge']+32*m
        for a in raw:
            assert a['pilots']==n*sum(item[0] for item in a['local'])
        for a,c in zip(raw,raw[1:]):assert c['charge']-a['charge']==c['pilots']+m*c['root']
        full,rem=divmod(obj['q'],m);ar=np.load(D/f'safeplain_{N}_{n}_{b}_{mode}.npy')
        assert len(ar)==full
        if rem:
            rng=np.random.default_rng(47909+n+round(100*b))
            for _ in range(full):rng.normal(size=(N,N))
            ix=(np.floor(np.arange(rem)*m/rem).astype(int)+rng.integers(m))%m
            val=obs(2.309*rng.normal(size=(N,N)),b,ix);worst=max(worst,abs(val-obj['tail']))
        else:val=0.
        assert abs((ar.sum()+rem/m*val)/(full+rem/m)-obj['plain'])<5e-12
        peak=max(peak,max(z[2] for a in raw for z in a['local']));count+=1
    print(N,count,worst,peak,flush=True)
    assert count==27 and worst<2e-10
