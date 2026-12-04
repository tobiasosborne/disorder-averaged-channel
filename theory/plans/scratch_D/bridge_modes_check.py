"""Fourier (cosine) modes of the Brownian bridge in the Kurecic-Osborne representation, two-site system.
Claim tested: compensating bridge modes 1..N (real coupling) leaves a genuine channel = static disorder
+ unitary dephasing noise restricted to modes n > N (real frequency above N*pi/t).
N = 0 is the leading Lindblad term; N -> infinity is the exact static channel.
Second claim: for large N the leftover noise only reduces the hopping, J -> J exp(-b/(pi^2 N)), b = g^2 t^2."""
import numpy as np
from scipy.fft import dct, idct
from scipy.integrate import quad
rng = np.random.default_rng(3)
J, g = 1.0, 2.309

def exact(t, Jeff=1.0):
    # transfer probability, energy difference D ~ N(0, 2 g^2)
    f = lambda D: (4*Jeff**2/(4*Jeff**2+D*D))*np.sin(0.5*np.sqrt(4*Jeff**2+D*D)*t)**2*np.exp(-D*D/(4*g*g))/np.sqrt(4*np.pi*g*g)
    return quad(f, -40, 40, limit=2000, points=[0])[0]

def family(t, Ns, K=4096, S=40000):
    out = {}
    D0 = np.sqrt(2)*g*rng.standard_normal(S)                 # static part (zero mode)
    dW = rng.standard_normal((S, K))/np.sqrt(K)              # white increments in s
    c = dct(dW, type=2, norm='ortho', axis=1)
    ch, sh = np.cos(J*t/(2*K)), np.sin(J*t/(2*K))
    for N in Ns:
        if N is None: hp = np.zeros_like(dW)
        else:
            cc = c.copy(); cc[:, :N+1] = 0.0                 # drop modes 0..N
            hp = idct(cc, type=2, norm='ortho', axis=1)
        th = t*D0[:, None]/K + t*np.sqrt(2)*g*hp             # phase increments of the energy difference
        a = np.ones(S, complex); b = np.zeros(S, complex)    # amplitudes on sites 1, 2
        for k in range(K):
            a, b = ch*a + 1j*sh*b, 1j*sh*a + ch*b
            ph = np.exp(-0.5j*th[:, k]); a, b = a*ph, b*np.conj(ph)
            a, b = ch*a + 1j*sh*b, 1j*sh*a + ch*b
        p = np.abs(b)**2; out[N] = (p.mean(), p.std()/np.sqrt(S))
    return out

for t in (1.5, 3.0):
    b = g*g*t*t
    Ns = [0, 1, 2, 4, 8, 16, 32, 64, 128, None]
    res = family(t, Ns)
    print(f't = {t}, b = g^2 t^2 = {b:.1f}; exact static {exact(t):.4f}; leading Lindblad term = N=0')
    for N in Ns:
        m, se = res[N]
        pred = '' if N in (0, None) else f'   static with J*exp(-b/(pi^2 N)): {exact(t, np.exp(-b/(np.pi**2*N))):.4f}'
        print(f'   N = {str(N):>4}: {m:.4f} +- {se:.4f}{pred}')
