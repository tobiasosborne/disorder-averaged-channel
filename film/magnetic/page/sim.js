// The lattice simulator of the page: one particle, square lattice, magnetic flux, one potential.
// H = -A_phi + sigma v - F y on an open Lx x Ly patch (J = 1), Landau gauge: hop x -> x+e1 has amplitude 1,
// hop y -> y+e2 has amplitude exp(i phi x). Chebyshev propagation, as in sim_mag.py.
'use strict';

function mulberry32(a) {
  return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}

// Bessel functions J_0..J_K at z, by downward recurrence, normalised with J_0 + 2 sum_{k even} J_k = 1.
function besselJ(K, z) {
  const out = new Float64Array(K + 1);
  if (z < 1e-12) { out[0] = 1; return out; }
  let M = Math.max(K, Math.ceil(z)) + 24 + Math.ceil(Math.sqrt(40 * Math.max(K, z))); if (M % 2) M++;
  const tmp = new Float64Array(M + 2); let jp = 0, j = 1e-30; tmp[M] = j;
  for (let k = M; k >= 1; k--) {
    const jm = (2 * k / z) * j - jp; jp = j; j = jm; tmp[k - 1] = j;
    if (Math.abs(j) > 1e200) { for (let q = k - 1; q <= M; q++) tmp[q] *= 1e-200; j *= 1e-200; jp *= 1e-200; }
  }
  let sum = tmp[0]; for (let k = 2; k <= M; k += 2) sum += 2 * tmp[k];
  for (let k = 0; k <= K; k++) out[k] = tmp[k] / sum;
  return out;
}

class Sim {
  constructor(Lx, Ly) {
    this.Lx = Lx; this.Ly = Ly; this.N = Lx * Ly; this.Rx = (Lx - 1) / 2; this.Ry = (Ly - 1) / 2;
    const N = this.N, f = () => new Float64Array(N);
    this.re = f(); this.im = f(); this.v = f(); this.pot = f(); this.d = f();
    this.w = [f(), f(), f(), f(), f(), f(), f(), f()];
    this.cph = new Float64Array(Lx); this.sph = new Float64Array(Lx);
    this.rho = f(); this.sx = f(); this.sy = f(); this.t = 0;
  }
  // i = iy * Lx + ix; site (x, y) = (ix - Rx, iy - Ry)
  setup(p) {
    this.alpha = p.alpha; this.phi = 2 * Math.PI * p.alpha; this.sigma = p.sigma; this.force = p.force; this.seed = p.seed;
    const { Lx, Ly, N } = this, rnd = mulberry32(p.seed);
    for (let i = 0; i < N; i++) {                       // standard Gaussians, Box-Muller
      const u = Math.max(rnd(), 1e-300), w = rnd(); this.v[i] = Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * w);
    }
    let lo = Infinity, hi = -Infinity;
    for (let iy = 0; iy < Ly; iy++) for (let ix = 0; ix < Lx; ix++) {
      const i = iy * Lx + ix, e = p.sigma * this.v[i] - p.force * (iy - this.Ry); this.pot[i] = e; if (e < lo) lo = e; if (e > hi) hi = e;
    }
    this.a = 0.5 * (hi + lo); this.b = 0.5 * (hi - lo + 8) * 1.001;
    for (let i = 0; i < N; i++) this.d[i] = (this.pot[i] - this.a) / this.b;
    for (let ix = 0; ix < Lx; ix++) { this.cph[ix] = Math.cos(this.phi * (ix - this.Rx)); this.sph[ix] = Math.sin(this.phi * (ix - this.Rx)); }
    this.lB = this.phi ? 1 / Math.sqrt(Math.abs(this.phi)) : 3;
  }
  // (o) = d (x) - ib * A_phi (x); d may be null (no diagonal)
  apply(xr, xi, or, oi, d, ib) {
    const Lx = this.Lx, Ly = this.Ly, c = this.cph, s = this.sph;
    for (let iy = 0; iy < Ly; iy++) {
      const row = iy * Lx, up = iy < Ly - 1, dn = iy > 0;
      for (let ix = 0; ix < Lx; ix++) {
        const i = row + ix; let r = 0, m = 0;
        if (ix > 0) { r += xr[i - 1]; m += xi[i - 1]; }
        if (ix < Lx - 1) { r += xr[i + 1]; m += xi[i + 1]; }
        const cc = c[ix], ss = s[ix];
        if (dn) { const j = i - Lx; r += cc * xr[j] - ss * xi[j]; m += cc * xi[j] + ss * xr[j]; }
        if (up) { const j = i + Lx; r += cc * xr[j] + ss * xi[j]; m += cc * xi[j] - ss * xr[j]; }
        if (d) { or[i] = d[i] * xr[i] - ib * r; oi[i] = d[i] * xi[i] - ib * m; } else { or[i] = -ib * r; oi[i] = -ib * m; }
      }
    }
  }
  normalise() {
    let n = 0; const { re, im, N } = this; for (let i = 0; i < N; i++) n += re[i] * re[i] + im[i] * im[i];
    n = 1 / Math.sqrt(n); for (let i = 0; i < N; i++) { re[i] *= n; im[i] *= n; }
  }
  // Launches. kind 'lll': Gaussian of width l_B at (x0, y0), with the Landau-gauge momentum of a state centred
  // at x0 plus a kick, filtered n times with (4.2 - H0). kind 'gap': the same Gaussian put through an energy
  // window (c - (H0 - e0)^2)^m around e0 between the two lowest Landau levels.
  launch(p) {
    const { Lx, Ly, N, re, im } = this, lB = this.lB, [tr, ti, ur, ui] = this.w;
    const ky = this.phi * p.x0 + (p.kick || 0);
    for (let iy = 0; iy < Ly; iy++) for (let ix = 0; ix < Lx; ix++) {
      const x = ix - this.Rx, y = iy - this.Ry, g = Math.exp(-((x - p.x0) ** 2 + (y - p.y0) ** 2) / (4 * lB * lB)), th = ky * (y - p.y0);
      re[iy * Lx + ix] = g * Math.cos(th); im[iy * Lx + ix] = g * Math.sin(th);
    }
    this.normalise();
    if (p.kind === 'gap') {
      const e0 = p.e0, c = (4 + Math.abs(e0)) ** 2 * 1.02, m = Math.round(c / (2 * p.ewidth * p.ewidth));
      for (let q = 0; q < m; q++) {
        this.apply(re, im, tr, ti, null, 1); for (let i = 0; i < N; i++) { tr[i] -= e0 * re[i]; ti[i] -= e0 * im[i]; }
        this.apply(tr, ti, ur, ui, null, 1);
        for (let i = 0; i < N; i++) { re[i] = c * re[i] - (ur[i] - e0 * tr[i]); im[i] = c * im[i] - (ui[i] - e0 * ti[i]); }
        if (q % 8 === 7 || q === m - 1) this.normalise();
      }
    } else {
      for (let q = 0; q < (p.filter || 0); q++) {
        this.apply(re, im, tr, ti, null, 1); for (let i = 0; i < N; i++) { re[i] = 4.2 * re[i] - tr[i]; im[i] = 4.2 * im[i] - ti[i]; }
        this.normalise();
      }
    }
    this.t = 0; this.measure();
  }
  // psi <- exp(-i H dt) psi
  step(dt) {
    const { N, re, im, d } = this, z = this.b * Math.abs(dt), ib = 1 / this.b, sg = dt < 0 ? -1 : 1;
    const K = Math.ceil(z + 7 * Math.cbrt(z) + 8), J = besselJ(K, z);
    let [p0r, p0i, p1r, p1i, p2r, p2i, ar, ai] = this.w;
    p0r.set(re); p0i.set(im); this.apply(p0r, p0i, p1r, p1i, d, ib);
    // coefficients c_k = 2 (-i sg)^k J_k(z), c_0 = J_0
    for (let i = 0; i < N; i++) { ar[i] = J[0] * p0r[i] + sg * 2 * J[1] * p1i[i]; ai[i] = J[0] * p0i[i] - sg * 2 * J[1] * p1r[i]; }
    for (let k = 2; k <= K; k++) {
      this.apply(p1r, p1i, p2r, p2i, d, ib);
      const q = k & 3, c = 2 * J[k] * ((q & 1) ? sg : 1);
      for (let i = 0; i < N; i++) {
        const xr = 2 * p2r[i] - p0r[i], xi = 2 * p2i[i] - p0i[i]; p2r[i] = xr; p2i[i] = xi;
        if (q === 0) { ar[i] += c * xr; ai[i] += c * xi; } else if (q === 1) { ar[i] += c * xi; ai[i] -= c * xr; }
        else if (q === 2) { ar[i] -= c * xr; ai[i] -= c * xi; } else { ar[i] -= c * xi; ai[i] += c * xr; }
      }
      let t = p0r; p0r = p1r; p1r = p2r; p2r = t; t = p0i; p0i = p1i; p1i = p2i; p2i = t;
    }
    const cs = Math.cos(this.a * dt), sn = -Math.sin(this.a * dt);
    for (let i = 0; i < N; i++) { re[i] = ar[i] * cs - ai[i] * sn; im[i] = ar[i] * sn + ai[i] * cs; }
    this.t += dt; this.measure();
  }
  // probability, site currents (mean of the two adjacent bond currents along each axis), centre
  measure() {
    const { Lx, Ly, N, re, im, rho, sx, sy, cph, sph } = this; let cx = 0, cy = 0, n = 0;
    sx.fill(0); sy.fill(0);
    for (let iy = 0; iy < Ly; iy++) for (let ix = 0; ix < Lx; ix++) {
      const i = iy * Lx + ix, p = re[i] * re[i] + im[i] * im[i]; rho[i] = p; n += p; cx += p * (ix - this.Rx); cy += p * (iy - this.Ry);
      if (ix < Lx - 1) { const j = i + 1, b = -2 * (re[j] * im[i] - im[j] * re[i]); sx[i] += 0.5 * b; sx[j] += 0.5 * b; }
      if (iy < Ly - 1) {
        const j = i + Lx, pr = cph[ix] * re[i] - sph[ix] * im[i], pi = cph[ix] * im[i] + sph[ix] * re[i], b = -2 * (re[j] * pi - im[j] * pr);
        sy[i] += 0.5 * b; sy[j] += 0.5 * b;
      }
    }
    this.norm = n; this.cx = cx / n; this.cy = cy / n;
  }
  // energy of a lowest-Landau-level packet centred at (x, y) (site units, may be fractional), in J:
  // sigma * (v smoothed with a Gaussian of standard deviation l_B) - F y, on a grid f times finer than the lattice
  landscape(f) {
    const { Lx, Ly } = this, s = this.lB, nx = (Lx - 1) * f + 1, ny = (Ly - 1) * f + 1, R = Math.ceil(4 * s);
    const tmp = new Float64Array(nx * Ly), out = new Float64Array(nx * ny);
    for (let a = 0; a < nx; a++) {
      const x = a / f, i0 = Math.round(x); let wsum = 0; const ws = [], is = [];
      for (let k = i0 - R; k <= i0 + R; k++) { const w = Math.exp(-((k - x) ** 2) / (2 * s * s)); ws.push(w); is.push(Math.min(Lx - 1, Math.max(0, k))); wsum += w; }
      for (let iy = 0; iy < Ly; iy++) { let acc = 0; for (let q = 0; q < ws.length; q++) acc += ws[q] * this.v[iy * Lx + is[q]]; tmp[iy * nx + a] = acc / wsum; }
    }
    for (let b = 0; b < ny; b++) {
      const y = b / f, i0 = Math.round(y); let wsum = 0; const ws = [], is = [];
      for (let k = i0 - R; k <= i0 + R; k++) { const w = Math.exp(-((k - y) ** 2) / (2 * s * s)); ws.push(w); is.push(Math.min(Ly - 1, Math.max(0, k))); wsum += w; }
      for (let a = 0; a < nx; a++) { let acc = 0; for (let q = 0; q < ws.length; q++) acc += ws[q] * tmp[is[q] * nx + a]; out[b * nx + a] = this.sigma * acc / wsum - this.force * (y - this.Ry); }
    }
    return { nx, ny, f, data: out };
  }
}

if (typeof module !== 'undefined') module.exports = { Sim, besselJ, mulberry32 };
