"""Backward rectangular ball update against one independent sparse block solve."""
import argparse
import numpy as np
from scipy import linalg, sparse
from scipy.sparse.linalg import splu
from directed import neighbors, sites_at

def coupling(left, right):
    ids = {x: j for j, x in enumerate(right)}
    out = np.zeros((len(left),len(right)))
    for i, x in enumerate(left):
        for y in neighbors(x):
            if y in ids:
                out[i, ids[y]] = 1.
    return out

def backward(values, bonds, z):
    b = z.imag
    terminal = bonds[-1].shape[1]
    eye = np.eye(terminal)
    center = 1j*eye/(2*b)
    left = right = eye/np.sqrt(2*b)
    for v, t in zip(reversed(values), reversed(bonds[1:])):
        g = linalg.inv(np.diag(v-z)-t@center@t.T)
        a = g@(t@left)
        f = (right@t.T)@g
        inner = (right@t.T)@a
        left_denom = eye-inner.conj().T@inner
        right_denom = eye-inner@inner.conj().T
        center = g + a@inner.conj().T@linalg.solve(right_denom, f, assume_a='pos')
        u = linalg.cholesky(left_denom)
        left = linalg.solve_triangular(u.T, a.T, lower=True).T
        u = linalg.cholesky(right_denom)
        right = linalg.solve_triangular(u.conj().T, f, lower=True)
    t = bonds[0]
    return t@center@t.T, 2*linalg.norm(t@left,2)*linalg.norm(right@t.T,2)

def open_formula(values, bonds, z):
    n = sum(len(v) for v in values)
    within = sparse.block_diag([sparse.diags(v-z) for v in values], format='csc')
    neighbors = sparse.bmat([[sparse.csr_matrix(bonds[i+1]) if j == i+1
                             else None for j in range(len(values))]
                             for i in range(len(values)-1)], format='csr')
    # bmat omits the completely absent leading column and last row.
    nfirst, nlast = len(values[0]), len(values[-1])
    hopping = sparse.bmat([[sparse.csr_matrix((n-nlast,nfirst)),neighbors],
                           [sparse.csr_matrix((nlast,nfirst)),sparse.csr_matrix((nlast,n-nfirst))]],format='csc')
    t0, c = bonds[0], bonds[-1]
    probe = np.pad(t0.T, ((0,n-nfirst),(0,0))).astype(complex)
    terminal = np.pad(c, ((n-nlast,0),(0,0))).astype(complex)
    resolvent = splu(within-hopping-hopping.T)
    terminal_response = resolvent.solve(terminal)
    w = probe.T @ terminal_response
    g0 = probe.T @ resolvent.solve(probe)
    b = z.imag*np.eye(c.shape[1]) + (terminal.T@terminal_response).imag
    k = linalg.solve(b,w.T,assume_a='pos')
    return g0+0.5j*w@k, linalg.norm(w@k.conj(),2)

def run(seed, rate, energy, radius):
    rng = np.random.default_rng(seed)
    shells = [sites_at(r) for r in range(radius+2)]
    known = [2.309*rng.standard_normal(len(s)) for s in shells[:radius+1]]
    bonds = [coupling(shells[r],shells[r+1]) for r in range(20,radius+1)]
    values = known[21:]
    z = complex(energy,rate/2)
    center, diameter = backward(values,bonds,z)
    reference, reference_diameter = open_formula(values,bonds,z)
    error = linalg.norm(center-reference,2)
    assert error < 1e-11 and abs(diameter-reference_diameter) < 1e-11
    print(seed, rate, energy, radius, f'{diameter:.14g}', f'{reference_diameter:.14g}', f'{error:.4g}', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('cases', nargs='+')
    for case in parser.parse_args().cases:
        seed, rate, energy, radius = case.split(':')
        run(int(seed),float(rate),float(energy),int(radius))
