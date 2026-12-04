"""Vectorized real/imaginary arithmetic for the quadratic history sum."""
from __future__ import annotations

import numpy as np
from numba import njit


@njit(fastmath=True, cache=True)
def advance(phase, fields, rhs, previous, h):
    pr, pi = phase
    for m in range(3):
        for k in range(pr.size):
            rr, ri = previous[m, 0, k], previous[m, 1, k]
            rotated_r = pr[k]*rr - pi[k]*ri
            rotated_i = pi[k]*rr + pr[k]*ri
            x = fields[m, 0, k] + h*(1.5*rhs[m, 0, k] - 0.5*rotated_r)
            y = fields[m, 1, k] + h*(1.5*rhs[m, 1, k] - 0.5*rotated_i)
            fields[m, 0, k] = pr[k]*x - pi[k]*y
            fields[m, 1, k] = pi[k]*x + pr[k]*y


@njit(fastmath=True, cache=True)
def accumulate(u, v, kernel_loss, tcl, past, ref, out, weight):
    ur, ui = u
    vr, vi = v
    tr, ti = tcl
    nr, ni = past
    fr, fi = ref
    lr, li = kernel_loss
    tur = tui = tvr = tvi = 0.
    nur = nui = nvr = nvi = 0.
    pur = pui = pvr = pvi = 0.
    for k in range(ur.size):
        tur += ur[k]*tr[k] + ui[k]*ti[k]
        tui += ur[k]*ti[k] - ui[k]*tr[k]
        tvr += vr[k]*tr[k] + vi[k]*ti[k]
        tvi += vr[k]*ti[k] - vi[k]*tr[k]
        nur += vr[k]*nr[k] - vi[k]*ni[k]
        nui += vr[k]*ni[k] + vi[k]*nr[k]
        nvr += ur[k]*nr[k] - ui[k]*ni[k]
        nvi += ur[k]*ni[k] + ui[k]*nr[k]
        pur += vr[k]*fr[k] - vi[k]*fi[k]
        pui += vr[k]*fi[k] + vi[k]*fr[k]
        pvr += ur[k]*fr[k] - ui[k]*fi[k]
        pvi += ur[k]*fi[k] + ui[k]*fr[k]
    scale = weight / ur.size
    tur *= scale
    tui *= scale
    tvr *= scale
    tvi *= scale
    nur *= scale
    nui *= scale
    nvr *= scale
    nvi *= scale
    pur *= scale
    pui *= scale
    pvr *= scale
    pvi *= scale
    for k in range(ur.size):
        out[0, 0, k] += ur[k]*tur - ui[k]*tui + vr[k]*tvr - vi[k]*tvi
        out[0, 1, k] += ur[k]*tui + ui[k]*tur + vr[k]*tvi + vi[k]*tvr
        out[1, 0, k] += ur[k]*nur - ui[k]*nui + vr[k]*nvr - vi[k]*nvi - weight*(lr[k]*nr[k] - li[k]*ni[k])
        out[1, 1, k] += ur[k]*nui + ui[k]*nur + vr[k]*nvi + vi[k]*nvr - weight*(lr[k]*ni[k] + li[k]*nr[k])
        out[2, 0, k] += ur[k]*pur - ui[k]*pui + vr[k]*pvr - vi[k]*pvi - weight*(lr[k]*fr[k] - li[k]*fi[k])
        out[2, 1, k] += ur[k]*pui + ui[k]*pur + vr[k]*pvi + vi[k]*pvr - weight*(lr[k]*fi[k] + li[k]*fr[k])


@njit(fastmath=True, cache=True)
def evolve(u, v, free, kernel_loss, local_loss, h, variance, outputs):
    steps, _, nk = u.shape
    history = np.empty_like(u)
    fields = np.zeros((3, 2, nk))
    fields[:, 0] = 1.
    history[0] = fields[1]
    measured = np.empty((3, len(outputs)), np.complex128)
    rhs = np.zeros_like(fields)
    previous = np.zeros_like(fields)
    new = np.zeros_like(fields)
    output_index = 0
    for n in range(1, steps):
        advance(free[1], fields, rhs, previous, h)
        if n == outputs[output_index]:
            for m in range(3):
                measured[m, output_index] = fields[m, 0].mean() + 1j*fields[m, 1].mean()
            output_index += 1
            if output_index == len(outputs):
                break

        history[n] = fields[1]
        new[:] = 0
        for k in range(nk):
            lr, li = local_loss[n, 0, k], local_loss[n, 1, k]
            xr, xi = fields[0, 0, k], fields[0, 1, k]
            new[0, 0, k] = -(lr*xr-li*xi)
            new[0, 1, k] = -(lr*xi+li*xr)
        for lag in range(n+1):
            weight = 0.5 if lag == 0 or lag == n else 1.0
            accumulate(u[lag], v[lag], kernel_loss[lag], fields[0], history[n-lag], free[n-lag],
                       new, weight)
        new *= variance*h
        previous, rhs, new = rhs, new, previous
    return measured


def components(z):
    return np.stack((z.real, z.imag), axis=1)


def block(phase, shifted_phase, g, h, variance, outputs, u=None):
    """Trapezoidal lag quadrature and integrating-factor Adams–Bashforth 2."""
    if u is None:
        u = components(phase)
    g = g[:, None]
    loss = g.conjugate()*phase + g*shifted_phase
    local = g.conjugate()*shifted_phase.conjugate() + g*phase.conjugate()
    local[1:] = np.cumsum((local[:-1] + local[1:]) / 2, axis=0)
    local[0] = 0
    return evolve(u, components(shifted_phase), components(phase*shifted_phase),
                  components(loss), components(local), h, variance, outputs)
