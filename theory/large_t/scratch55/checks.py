"""Exact rational constants and explicitly floating-point consistency checks."""
from fractions import Fraction as Q
import math
import os
from pathlib import Path
import sys

import numpy as np

from benchmark import SEED, run_field

def exact_checks():
    s = Q(2309,1000)
    q = Q(49,50)
    assert (4/q**2)**4 < (16-4*s)**3
    assert sum(Q(15,2)**n/math.factorial(n) for n in range(15)) > 1300
    exponent = 72/s**2
    assert 2/sum(exponent**n/math.factorial(n) for n in range(41)) < Q(274,10**8)
    assert Q(274,10**8) < (Q(166,10**5)-Q(274,10**8))**2
    print('Exact rational checks: q(16J)<49/50, weighted bad fraction <1/50, spectral mass <2.74e-6, error <0.00166.')

def plane_constants():
    print('Floating-point display of exact plane formulas: w, mean rest/J, Var_clean rest/J², Var_clean centre/J², I4, SD(mean)/J, pooled SD rest/J, pooled SD centre/J, UV bound at Gamma=2.')
    for w in (1,2,3,4,8):
        x=np.arange(-128,129)
        def z(width, shift):
            return np.exp(-(x-shift)**2/(2*width**2)).sum()
        c1=np.exp(-1/(8*w*w))*z(w,.5)/z(w,0)
        c2=np.exp(-1/(2*w*w))
        ipr=(z(w/np.sqrt(2),0)/z(w,0)**2)**2
        vr=4*(1+c2-2*c1*c1)
        vc=4*(1-c2)
        sw=2.309
        print(*(f'{v:.9g}' for v in (w,-4*c1,vr,vc,ipr,sw*np.sqrt(ipr),
                                    np.sqrt(sw*sw+vr),np.sqrt(sw*sw+vc),
                                    (4-4*c1)**2+vr+(2/w)**2)))

def archive():
    for side in (41,55,69):
        folder=Path(f'benchmark{side}')
        files=sorted(folder.glob('[0-9][0-9][0-9].npz'))
        band=sorted(Path(f'bands{side}').glob('[0-9][0-9][0-9].npz'))
        max_norm=0.
        fast=[]
        band_error=np.zeros(4)
        for file in files:
            with np.load(file) as data:
                max_norm=max(max_norm, data['norm_error'].item())
                if 'fast' in data and data['fast']:
                    fast.append(file.name)
        for file,bfile in zip(files,band):
            assert file.name == bfile.name
            with np.load(file) as data, np.load(bfile) as other:
                row=other['marks'].sum(axis=0)[1:]
                band_error=np.maximum(band_error,np.max(abs(row-data['plateau']),axis=1))
        print('benchmark',side,len(files),'norm',max_norm,'first-fast',fast[:1],
              'maximum band recombination difference per detector',band_error)
    for folder,key in (('continuum','norm_error'),('resolvent','residual')):
        vals=[np.load(f)[key].item() for f in Path(folder).glob('[0-9][0-9][0-9].npz')]
        print(folder,'largest logged error diagnostic',max(vals))
    print('continuum zero-degree-padding repeat difference',
          np.load('continuum/000.npz')['repeat'].item())
    print('sweep maximum linear residual over all inspected radii',
          max(np.nanmax(np.load(f)['rows'][...,4]) for f in Path('sweep').glob('[0-9][0-9][0-9].npz')))
    for path in sorted(Path('bands_precision_check').glob('[0-9][0-9][0-9].npz')):
        approximate=np.load(path)['marks'].sum(axis=0)[1:]
        expected=np.load(Path('benchmark69') / path.name)['plateau']
        print('Rejected float32 eigensolve',path.name,
              'max errors by detector', np.max(abs(approximate-expected),axis=1))

def precision_case():
    rng=np.random.default_rng(np.random.SeedSequence([SEED,0]))
    potential=rng.standard_normal((69,69))[14:-14,14:-14]
    os.environ['PACKET55_FAST']='0'
    first=run_field(potential,41)
    os.environ['PACKET55_FAST']='1'
    second=run_field(potential,41)
    print('Side 41, field 0, maximum absolute difference with float32 propagation vs double, by detector:',
          np.max(abs(first['curve']-second['curve']),axis=(0,2)))

if __name__ == '__main__':
    exact_checks()
    plane_constants()
    archive()
    if '--precision' in sys.argv:
        precision_case()
