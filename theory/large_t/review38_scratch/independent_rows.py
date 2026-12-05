"""Recompute REPORT38 table rows, with REPORT30's independent Bernstein checker."""
from fractions import Fraction as Q
import json
from math import ceil, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'scratch30'
AUTHOR = HERE.parent / 'scratch38'
S = 2**48
P = 10**13
J = range(12)
defs = HERE.parent / 'review30_scratch/independent_row.py'
scope = {'__file__': str(defs)}
exec(compile(defs.read_text().split('\nn, steps, step, amplitudes')[0], str(defs), 'exec'), scope)
Barrier = scope['CertificateWeight']


def ru(x):
    return Q(ceil(P*x), P)


def su(x):
    assert x >= 0
    return Q(isqrt(ceil(P*P*x))+1, P)


def load(path):
    header, *rows = path.read_text().splitlines()
    label, n, total, mx, a, b, d, k, N = header.split()
    n,total,mx,a,b,d,k,N = map(int,(n,total,mx,a,b,d,k,N))
    assert label == 'GRAPH' and a == S and b == 2**30 and len(rows) == 6*N+1
    assert (n,total,mx,d,k,N) in ((2115612,8341067,30,16,10,30),
                                (3515612,13681815,31,8,12,16),
                                (8341067,26373694,31,8,12,17),
                                (13681815,43216443,32,8,12,17))
    A, B, D = [], [], []
    for i, row in enumerate(rows):
        label, index, *values = row.split()
        assert int(index) == (i//3 if i < 6*N else N)
        vals = [Q(int(x),S) for x in values]
        assert min(vals) >= 0
        if label == 'D':
            assert i % 3 == 2 and len(vals) == 2 and vals[0] <= 4
            D.append(Q(isqrt(8*n)+1,S)*d*k*(k+1)/2+2*vals[0]/b
                     +(4+5*(isqrt(mx)+1))*vals[1])
        else:
            assert len(vals) == 12 and ['U','B'][i%3] == label
            (A if label == 'U' else B).append(vals)
    return n,N,Q(1,d),A,B,D


def dot_norm(weight, shell):
    return su(sum(w*b*b for w,b in zip(weight,shell)))


def errors(h, W, B, D, covers, choices=None):
    n = len(covers)
    E = [Q(0)]*len(W)
    C = Q(0)
    for i,(pair,cover) in enumerate(covers):
        assert len(cover) == len(W)
        j = 2*n-1-i
        top = [w[i] for w in W]
        bot = [w[i+1] for w in W]
        R = [ru(dot_norm(w,B[i])+su(max(w))*D[i]) for w in top]
        raw = [ru(e+h*r) for e,r in zip(E,R)]
        if choices is None:
            average = [e+Q(177,250)*h*r for e,r in zip(E,R)]
            k,l,f = pair
            backward = [(k,Q(f,8)),(l,1-Q(f,8))]
        else:
            average = [ru(su(e*e+Q(4,3)*e*h*r+(h*r)**2/2)) for e,r in zip(E,R)]
            backward = [(k,Q(f,10**7)) for k,f in choices[i][-1]]

        def inverse(row):
            assert all(0<=idx<len(W) and x>=0 for idx,x in row) and sum(x for _,x in row) == 1
            return [1/sum(x*bot[idx][s]/average[idx]**2 for idx,x in row) for s in J]

        C += ru(h*(4*D[i]+dot_norm(inverse(backward),B[j])+average[0]*D[j]))
        if choices is not None:
            for k, entries in enumerate(choices[i][:-1]):
                ratio = [b*w*w for b,w in zip(inverse([(idx,Q(x,10**7)) for idx,x in entries]),top[k])]
                cost = dot_norm(ratio,B[i])+su(max(ratio))*D[i]
                raw[k] = min(raw[k], ru(su(E[k]**2+2*h*cost)))

        E = raw.copy()
        for k, row in enumerate(cover):
            if row:
                y = [(l,Q(a,10**8)*raw[k]**2/raw[l]**2) for l,a in row]
                assert all(x>=0 for _,x in y)
                deficit = max(0,*(b-sum(x*bot[l][s] for l,x in y) for s,b in enumerate(bot[k])))
                cost = sum(x*raw[l]**2 for l,x in y)+deficit*raw[0]**2
                E[k] = min(raw[k],ru(su(cost)))
    return E,C


def load_budget():
    lines = [tuple(map(Q,r.split())) for r in (OLD/'currentpoly.out').read_text().splitlines()]
    lines += [(Q(int(a),10**12),Q(int(b),10**12))
              for _,_,a,b in (r.split() for r in (AUTHOR/'current.out').read_text().splitlines())]
    sinc = [(Q(1),Q(12))]+[tuple(map(Q,r.split())) for r in (AUTHOR/'sinc.out').read_text().splitlines()]
    assert len(lines) == 24 and len(sinc) == 9
    assert all(a >= 0 and b >= 0 for a,b in lines)
    assert all(A > 0 and B > 0 for A,B in sinc)
    return [(u*a,v*b/12) for u,v in sinc for a,b in lines]


LINES = load_budget()


def charge(g,T):
    def F(m):
        return min(a*m+b for a,b in LINES)
    total = g.beta*F(T*T)
    for i,r in enumerate(g.rates):
        b = T-i*g.delta
        a = b-g.delta
        total += Q(r,10**11)*g.delta*F((a*a+a*b+b*b)/3)
    return total


def prefix(tag, path):
    n,N,h,U,B,D = load(path)
    stop = N*h
    pure = [Barrier(p) for p in sorted((OLD/'witness').glob('*.json'))]
    W = [[[Q(1)]*12]*(N+1)]
    for g in pure:
        assert g.beta == 0 and not any(g.rates)
        for shift in (0,Q(1,2),1):
            H = g.duration-shift
            if H > stop:
                wg = [g.value(H-i*h) for i in range(N+1)]
                assert all(0 < y <= x for before, after in zip(wg,wg[1:]) for x,y in zip(before,after))
                W.append(wg)
    wfile = AUTHOR/'wide.weights' if tag == 'wide' else OLD/'refined.weights'
    qr = [Q(int(s),S) for s in wfile.read_text().split()]
    q = (next(g for g in pure if g.name == 'barrier_93_20_64_4.json').value(Q('4.65')-stop)
         if tag == 'base' else qr)
    assert len(qr)==12 and all(0<x<64 for x in qr) and [Q(ceil(a*S),S) for a in q]==qr
    delta = Q(isqrt(8*n)+4,S)
    lo = [max(0,(a-Q(1,S)-delta)/w) for a,w in zip(U[N],qr)]
    hi = [(a+delta)/w for a,w in zip(U[N],qr)]
    witness_file = OLD/'refined.out.mix.json' if tag == 'base' else AUTHOR/f'{tag}.out.mix.json'
    witnesses = json.loads(witness_file.read_text())
    E,C = errors(h,W,B,D,witnesses)
    C += delta*E[0]
    if tag == 'wide':
        choices = json.loads((AUTHOR/'wide.out.polar.json').read_text())
        EE,CC = errors(h,W,B,D,witnesses,choices)
        C = min(C,CC+delta*EE[0])
        E = list(map(min,zip(E,EE)))
    archived = AUTHOR/('prefix.json' if tag == 'base' else f'prefix_{tag}.json')
    p = json.loads(archived.read_text())
    assert C==Q(p['cross']) and all(a==list(map(Q,p[k])) for a,k in
                                    ((lo,'lower'),(hi,'upper'),(q,'q'),(E,'errors')))
    return stop,lo,hi,q,E,C,[w[-1] for w in W]


def bounds(tag, path, horizons):
    stop,lo,hi,q,E,C,W = prefix(tag,path)
    key = {'base':'row','large':'big','closure':'closed','wide':'wide'}[tag]
    for T in horizons:
        stem = str(T).replace('/','_')
        p = AUTHOR/f'{key}_{stem}.json'
        if not p.exists():
            continue
        name,c,chi,data = json.loads(p.read_text())
        c,chi = Q(c),Q(chi)
        x = list(map(Q,data))
        assert len(x)==len(E) and min(x)>=0 and chi>=0
        g = Barrier(AUTHOR/name)
        assert T-stop==g.duration
        G = [a-c for a in g.value(T-stop)]
        denominators = [sum(a*w[j]/e**2 for a,w,e in zip(x,W,E) if a)-G[j] for j in J]
        deficit = max(0,Q(1,10**11)-min(denominators))
        dual = sum((G[j]-chi*q[j])**2*hi[j]**2/(denominators[j]+deficit) for j in J)
        payoff = sum(G[j]*(hi[j] if G[j]>=0 else lo[j])**2 for j in J)
        cost = charge(g,T)
        ans = 2*(cost+c+payoff+dual+sum(x)+deficit*E[0]**2+2*chi*C)
        ans = ceil(max(Q('0.00002956604256144'),ans)*10**9)
        yield T,ans,ceil(2*cost*10**9)


if __name__ == '__main__':
    all_expected = {Q(T):(int(a),tag) for T,a,tag in
                    (line.split() for line in (AUTHOR/'table.out').read_text().splitlines())}
    if len(sys.argv)>1 and sys.argv[1] != '--replayed':
        tag = sys.argv[1]
        trajectory = Path(sys.argv[2])
        for T,a,cost in bounds(tag,trajectory,all_expected):
            if all_expected[T][1] == tag:
                assert a==all_expected[T][0]
            print(T,a,tag,cost)
    else:
        results = {t:(ceil(2*min(a*t*t+b for a,b in LINES)*10**9/121),'moment') for t in all_expected}
        rebuilt = len(sys.argv) > 1 and sys.argv[1] == '--replayed'
        for tag in ('base','large','closure','wide'):
            trajectory = OLD/'refined.out' if tag=='base' else (HERE if rebuilt else AUTHOR)/f'{tag}.out'
            for T,a,_ in bounds(tag,trajectory,all_expected):
                results[T] = min(results[T],(a,tag))
        assert results == all_expected
        for t,(a,tag) in results.items():
            print(t,a,tag)
