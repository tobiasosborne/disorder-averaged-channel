"""Centered, uncentered and optimally squeezed spectra and fixed-basis diagnostics."""
import csv
from itertools import product
from math import comb, log10
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh, eigh
from sample import HERE, SIGMA, TIMES

LEVELS = np.array([.9, .99, .999])
FAMILIES = ('raw', 'centered', 'squeezed', 'squeezed_raw')
SCALES = (1, 4, 8, 13, 16, 32, 64, 128)

def permutations(side):
    grid = np.arange(side**2).reshape(side,side)
    for turns, flip in product(range(4), range(2)):
        rotated = np.rot90(grid, turns)
        yield (rotated[:, ::-1] if flip else rotated).ravel()

def read(side, index, batches, prefix=None):
    n = side**2
    perms = list(permutations(side))
    lower = np.tril_indices(n)
    matrices, means, obs = [], [], []
    for batch in batches:
        dirname = prefix or f'raw{side}'
        with np.load(HERE/dirname/f'{batch:02d}-t{index}.npz') as raw:
            gram = np.zeros((n,n))
            gram[lower] = raw['gram']
            gram += np.tril(gram,-1).T
            matrices.append(np.mean([gram[np.ix_(p,p)] for p in perms],axis=0))
            means.append(np.mean(raw['mean'][perms],axis=0))
            obs.append(raw['obs'])
    return np.array(matrices), np.array(means), np.array(obs)

def hierarchy(side):
    y, x = np.indices((side,side))
    rho = np.maximum(abs(x-side//2), abs(y-side//2)).ravel()
    shells = np.vstack([rho == i for i in range(side//2+1)]).astype(float)
    shells /= np.linalg.norm(shells,axis=1)[:,None]

    angular = [shells[0]]
    for r in range(1,side//2+1):
        on_shell = np.flatnonzero(rho==r)
        perimeter = np.arctan2(y.ravel()[on_shell]-side//2,x.ravel()[on_shell]-side//2)
        sites = on_shell[np.argsort(perimeter)]
        phase = 2*np.pi*np.arange(len(sites))/len(sites)
        angular.append(shells[r])
        for harmonic in range(1,len(sites)//2+1):
            wave = np.zeros(side**2)
            wave[sites] = np.cos(harmonic*phase)
            angular.append(wave/np.linalg.norm(wave))
            if harmonic < len(sites)//2:
                wave = np.zeros(side**2)
                wave[sites] = np.sin(harmonic*phase)
                angular.append(wave/np.linalg.norm(wave))

    grid = np.arange(side**2).reshape(side,side)
    haar = [np.ones(side**2)/side]
    blocks = [grid]
    while blocks:
        new = []
        for box in blocks:
            split = [np.array_split(np.arange(length), min(length,2)) for length in box.shape]
            child = [box[np.ix_(rows,cols)] for rows,cols in product(*split)]
            if len(child) == 1:
                continue
            new.extend(child)
            child_const = np.zeros((len(child), side**2))
            weights = []
            for j, sub in enumerate(child):
                child_const[j,sub.ravel()] = 1/np.sqrt(sub.size)
                weights.append(np.sqrt(sub.size/box.size))
            q, _ = np.linalg.qr(np.column_stack([weights, np.eye(len(child))[:,:-1]]))
            haar.extend(q[:,1:].T @ child_const)
        blocks = new
    return shells, np.array(haar), np.array(angular)

def centered(gram, mean):
    return gram - np.outer(mean,mean)

def squeezed(values):
    return 2*values/(np.sqrt(1+4*values)+1)

def spectrum(gram, mean, scale):
    n = np.maximum(0,eigvalsh(gram, check_finite=False)[::-1])*scale
    c = np.maximum(0,eigvalsh(centered(gram,mean), check_finite=False)[::-1])*scale
    return np.array((n,c,squeezed(c),squeezed(n)))

def fraction(values):
    sums = np.cumsum(values, axis=-1)
    return sums/sums[..., -1, None]

def ranks(frac):
    return np.array([[np.searchsorted(row, level)+1 for level in LEVELS] for row in frac])

def stderr(reps):
    reps = np.asarray(reps)
    return reps.std(axis=0,ddof=0)*np.sqrt(len(reps)-1)

def estimates(values, eps):
    tails = np.r_[np.cumsum(values[::-1])[::-1], 0.]
    m = int(np.flatnonzero(tails <= eps/2)[0])
    degree = max(0, int(np.ceil(2*values[:m].sum()/eps))-1)
    log_markov = log10(comb(m+degree,m))
    live = values[:m]
    tail_targets = eps/(2*max(1,m))
    cutoff = np.maximum(1, np.ceil(-np.log(tail_targets) / np.log1p(1/live)))
    log_rectangle = np.log10(cutoff).sum()
    return m, degree, log_markov, log_rectangle

def captures(gram, mean, hier):
    out = []
    for matrix in (gram, centered(gram,mean)):
        row = []
        for basis in hier:
            prefix = basis[:max(SCALES)]
            contrib = np.sum((prefix @ matrix) * prefix,axis=1)
            cumulative = np.cumsum(contrib)/np.trace(matrix)
            row.extend([*cumulative[np.minimum(SCALES,len(basis))-1],
                        cumulative[-1] if len(basis) <= len(prefix) else 1.])
        out.append(row)
    return np.array(out)

def write(name, header, rows):
    with (HERE/name).open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)

def best_shapes(side, index, gram, mean, hierarchy_, cache):
    grid = np.indices((side,side)).reshape(2,-1) - side//2
    shells = hierarchy_[0]
    perms = list(permutations(side))
    for label, matrix in zip(FAMILIES, (gram, centered(gram,mean))):
        values, columns = eigh(matrix, subset_by_index=[side**2-8,side**2-1], check_finite=False)
        for k, (val, col) in enumerate(zip(values[::-1],columns.T[::-1])):
            if col[np.argmax(abs(col))] < 0:
                col = -col
            shells_sq = np.linalg.norm(shells@col)**2
            dihedral_sq = np.linalg.norm(np.mean([col[p] for p in perms],axis=0))**2
            radius_rms = np.sqrt(np.dot(col**2,np.sum(grid**2,axis=0)))
            cache['shapes'].append([TIMES[index],label,k+1,val*(SIGMA*TIMES[index])**2,
                                    shells_sq,dihedral_sq,radius_rms,col[side**2//2]**2])
            if index in (3,5,8) and k < 4:
                cache['mode_fields'].extend(zip([TIMES[index]]*len(col),[label]*len(col),
                                               [k+1]*len(col), grid[1], grid[0], col))

def analyze(side, batches, tag, batchprefix=None):
    hier = hierarchy(side)
    results = {key: [] for key in ('summary','spectrum','hierarchy','edge','shapes','mode_fields','counts')}
    for index, jtime in enumerate(TIMES):
        grams, means, obs = read(side,index,batches,batchprefix)
        n = len(batches)
        gram, mean = grams.mean(axis=0),means.mean(axis=0)
        scale = (SIGMA*jtime)**2
        spec = spectrum(gram,mean,scale)
        fr = fraction(spec)
        rk = ranks(fr)
        loo_gram = (n*gram-grams)/(n-1)
        loo_mean = (n*mean-means)/(n-1)
        loo = np.array([spectrum(g,u,scale) for g,u in zip(loo_gram,loo_mean)])
        fr_loo = fraction(loo)
        se_ranks = stderr([ranks(f) for f in fr_loo])
        se_trace = stderr(loo.sum(axis=2))
        se_spec = stderr(loo)
        se_fr = stderr(fr_loo)
        for k, label in enumerate(FAMILIES):
            fr_se_at_ranks = se_fr[k,rk[k]-1]
            results['summary'].append([side,len(obs.reshape(-1,6)),jtime,label,
                 spec[k].sum(),se_trace[k],*rk[k],*se_ranks[k],*fr_se_at_ranks,spec[k,0]])
            results['spectrum'].extend(zip([jtime]*len(spec[k]),[label]*len(spec[k]),
                  range(1,len(spec[k])+1),spec[k],se_spec[k],fr[k],se_fr[k]))
            for eps in (1e-4,1e-6):
                if index in (3,4,5):
                    est = estimates(spec[k],eps)
                    est_loo = np.asarray([estimates(a[k],eps) for a in loo])
                    results['counts'].append([jtime,label,eps,*est,*stderr(est_loo)])
        covg = captures(gram,mean,hier)
        se_covg = stderr([captures(g,u,hier) for g,u in zip(loo_gram,loo_mean)])
        for k, label in enumerate(FAMILIES[:2]):
            for h, basis in enumerate(('shell','haar','angular')):
                entries = [*SCALES,len(hier[h])]
                values = covg[k,h*len(entries):(h+1)*len(entries)]
                errors = se_covg[k,h*len(entries):(h+1)*len(entries)]
                for rank, val, se in list(zip(entries,values,errors))[:len(set(entries))]:
                    results['hierarchy'].append([jtime,label,basis,rank,min(rank,len(hier[h])),val,se,
                                               fr[k,min(rank,len(hier[h]))-1]])
        flat = obs.reshape(-1,6)
        for stat,label in enumerate(('trace','dwell_norm2','edge_mean_dwell','edge_gram_trace',
                                     'edge_wave_probability','identity_error')):
            row = flat[:,stat]
            results['edge'].append([jtime,label,row.mean(),row.std(ddof=1)/np.sqrt(len(row)),row.max()])
        best_shapes(side,index,gram,mean,hier,results)
        print(tag,jtime,[(q[4], q[6:9]) for q in results['summary'][-len(FAMILIES):]],flush=True)
    titles = {
        'summary': ('side','fields','time','frame','trace','trace_se','r90','r99','r999',
                    'r90_se','r99_se','r999_se','f_r90_se','f_r99_se','f_r999_se','largest'),
        'spectrum': ('time','frame','rank','eigenvalue','eigenvalue_se','captured','captured_se'),
        'hierarchy': ('time','frame','basis','requested_rank','rank','fraction','se','optimal_fraction'),
        'edge': ('time','statistic','mean','se','maximum'),
        'shapes': ('time','frame','rank','eigenvalue','shell_overlap','dihedral_overlap','rms_radius','launch_weight'),
        'mode_fields': ('time','frame','rank','x','y','coefficient'),
        'counts': ('time','frame','eps','active_modes','degree','log10_markov','log10_thermal_box',
                   'active_modes_se','degree_se','log10_markov_se','log10_thermal_box_se'),
    }
    for key, rows in results.items():
        write(f'{tag}{key}.csv',titles[key],rows)

def paired():
    output = []
    for i, t in enumerate(TIMES):
        _, _, a = read(25,i,range(4))
        _, _, b = read(33,i,range(4))
        c = b.shape[1]
        a = a[:,:c,:].reshape(-1,6)
        b = b.reshape(-1,6)
        adjusted_a = np.column_stack((a[:,0],a[:,1],a[:,2],a[:,3],a[:,4]))
        adjusted_b = np.column_stack((b[:,0],b[:,1],b[:,2],b[:,3],b[:,4]))
        for j, name in enumerate(('trace','dwell_norm2','edge_mean_dwell','edge_gram_trace','edge_wave_probability')):
            small,big = adjusted_a[:,j],adjusted_b[:,j]
            delta = big-small
            output.append([t,name,len(delta),small.mean(),big.mean(),delta.mean(),delta.std(ddof=1)/np.sqrt(len(delta))])
    write('paired.csv',('time','stat','n','side25','side33','difference','se'),output)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--main', action='store_true')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--preview', action='store_true')
    args = parser.parse_args()
    if args.preview:
        analyze(25,range(4),'pilot_')
    if args.main:
        analyze(25,range(20),'')
    if args.check:
        analyze(33,range(4),'check_')
        paired()
