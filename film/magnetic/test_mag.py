# Checks of sim_mag.py (tiny patch: a check of code, not evidence): norm, continuity equation, cyclotron drift direction.
import numpy as np, sim_mag as S
P = dict(R=20, alpha=1/16, sigma=0.7, force=0.03, launch='lll', x0=-6, y0=0, kick=0.0, filter=100, keep=False, seed0=1)
P['times'] = [0.0, 20.0, 20.002, 20.004, 40.0]; P['psi0'] = S.launch_state(P)
rho, jx, jy, _, _, _ = S.one((P, 5))
print('norm drift', abs(rho.sum(axis=(1, 2)) - 1).max())
# continuity: d rho/dt = inflow - outflow, tested by central differences at frame k
k = 2; dt = 0.002
div = np.zeros_like(rho[k]); div[1:, :] += jx[k]; div[:-1, :] -= jx[k]; div[:, 1:] += jy[k]; div[:, :-1] -= jy[k]
drdt = (rho[k + 1] - rho[k - 1]) / (2 * dt)
print('continuity residual (rel)', np.abs(drdt - div).max() / np.abs(drdt).max())
x = np.arange(41) - 20
P2 = dict(P); P2['sigma'] = 0.0
rho0, _, _, _, _, _ = S.one((P2, 5))
cx = (rho0 * x[:, None]).sum(axis=(1, 2)); cy = (rho0 * x[None, :]).sum(axis=(1, 2))
print('clean drift: x', cx[0], '->', cx[-1], ' y', cy[0], '->', cy[-1], ' expected |v| = F/phi =', 0.03 / (2 * np.pi / 16), 'x 40 =', 40 * 0.03 / (2 * np.pi / 16))
H0e = None
