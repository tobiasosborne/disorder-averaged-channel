// Code checks of the page's simulator (not evidence about the lattice): Bessel values, norm, clean Hall drift,
// and agreement of one propagation step with a dense reference on a small patch.
const { Sim, besselJ } = require('./sim.js');
const J = besselJ(12, 6.0);
console.log('J_0(6) =', J[0].toFixed(12), '(0.150645257251)', ' J_5(6) =', J[5].toFixed(12), '(0.362087074887)');
// clean Hall drift: flux 1/16, force 0.03 along +y, packet at (-6, 0); expect drift F/phi t in +x
let s = new Sim(41, 41); s.setup({ alpha: 1 / 16, sigma: 0, force: 0.03, seed: 5 });
s.launch({ kind: 'lll', x0: -6, y0: 0, kick: 0, filter: 100 });
const x0 = s.cx; let t0 = Date.now(); for (let k = 0; k < 20; k++) s.step(2.0);
console.log('clean drift: x', x0.toFixed(4), '->', s.cx.toFixed(4), ' y ->', s.cy.toFixed(4), ' expected shift', (0.03 / s.phi * 40).toFixed(4), ' norm', s.norm.toFixed(12), ' ms/step', ((Date.now() - t0) / 20).toFixed(1));
// disorder: norm and time reversal (forward 30, back 30)
s = new Sim(97, 57); s.setup({ alpha: 1 / 16, sigma: 0.8, force: 0.05, seed: 11 }); s.launch({ kind: 'lll', x0: -30, y0: 0, kick: 0, filter: 100 });
const r0 = Float64Array.from(s.re), i0 = Float64Array.from(s.im); t0 = Date.now();
for (let k = 0; k < 15; k++) s.step(2.0); const ms = (Date.now() - t0) / 15; const n1 = s.norm;
for (let k = 0; k < 15; k++) s.step(-2.0);
let err = 0; for (let i = 0; i < s.N; i++) err = Math.max(err, Math.abs(s.re[i] - r0[i]), Math.abs(s.im[i] - i0[i]));
console.log('97x57, disorder 0.8: norm after t=30:', n1.toFixed(12), ' forward-back error', err.toExponential(2), ' ms per step of 2:', ms.toFixed(1));
// continuity: d rho/dt = net inflow of bond currents (finite difference with a small step)
s.setup({ alpha: 1 / 16, sigma: 0.8, force: 0.05, seed: 11 }); s.launch({ kind: 'lll', x0: -30, y0: 0, kick: 0.4, filter: 0 }); s.step(5);
const rA = Float64Array.from(s.rho); const { Lx, Ly } = s; const div = new Float64Array(s.N);
for (let iy = 0; iy < Ly; iy++) for (let ix = 0; ix < Lx; ix++) { const i = iy * Lx + ix;
  if (ix < Lx - 1) { const j = i + 1, b = -2 * (s.re[j] * s.im[i] - s.im[j] * s.re[i]); div[i] -= b; div[j] += b; }
  if (iy < Ly - 1) { const j = i + Lx, pr = s.cph[ix] * s.re[i] - s.sph[ix] * s.im[i], pi = s.cph[ix] * s.im[i] + s.sph[ix] * s.re[i], b = -2 * (s.re[j] * pi - s.im[j] * pr); div[i] -= b; div[j] += b; } }
s.step(0.001); const rB = Float64Array.from(s.rho); s.step(-0.002); let num = 0, den = 0;
for (let i = 0; i < s.N; i++) { const d = (rB[i] - s.rho[i]) / 0.002; num = Math.max(num, Math.abs(d - div[i])); den = Math.max(den, Math.abs(div[i])); }
console.log('continuity residual (relative):', (num / den).toExponential(2));
// gap launch on a clean patch: stays at the wall and runs one way
s = new Sim(65, 65); s.setup({ alpha: 1 / 16, sigma: 0, force: 0, seed: 1 }); t0 = Date.now(); s.launch({ kind: 'gap', x0: -31, y0: 0, e0: -3.25, ewidth: 0.2 });
const tl = Date.now() - t0; let out = []; for (let k = 0; k < 3; k++) { for (let q = 0; q < 30; q++) s.step(2); let w = 0, best = 0, bi = 0;
  for (let iy = 0; iy < 65; iy++) for (let ix = 0; ix < 65; ix++) { const p = s.rho[iy * 65 + ix]; if (ix < 5 || ix > 59 || iy < 5 || iy > 59) w += p; if (p > best) { best = p; bi = iy * 65 + ix; } }
  out.push('t=' + s.t + ' peak (' + (bi % 65 - 32) + ',' + (Math.floor(bi / 65) - 32) + ') at wall ' + w.toFixed(3)); }
console.log('gap launch (' + tl + ' ms):', out.join(' | '));
