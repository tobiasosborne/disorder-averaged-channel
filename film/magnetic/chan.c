/* The disorder-averaged output of the channel, estimated from many potentials, with its standard error.

   H = -A_phi + sigma v - F y on an open L x L patch (J = 1), exactly as in sim_mag.py:
   <x+e1|A|x> = 1, <x+e2|A|x> = exp(i phi x), arrays indexed [ix][iy], x = ix - R, y = iy - R.
   For each PAIR of potentials (v, -v) (antithetic: both have the Gaussian law) the launch state is
   propagated by Chebyshev expansion, and at every frame the probability at each site of a window and the
   site current (mean of the two bond currents along each axis, as mag.site_current) are measured. The unit
   of the statistics is the pair mean: sum and sum of squares over pairs are accumulated, so that the
   standard error of the mean is that of independent units.

   Build:  gcc -O3 -march=native -fopenmp -fno-math-errno -shared -fPIC chan.c -o libchan.so -lm
   The result is SAMPLED: an estimate of the average with a stated statistical error, never a certificate. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <xmmintrin.h>
#include <omp.h>

/* ---- random numbers: splitmix64 seeds xoshiro256++; Gaussians by Box-Muller */
typedef struct { uint64_t s[4]; } rng_t;
static uint64_t splitmix(uint64_t *x) { uint64_t z = (*x += 0x9e3779b97f4a7c15ULL); z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static void rng_seed(rng_t *r, uint64_t seed) { uint64_t x = seed; for (int i = 0; i < 4; i++) r->s[i] = splitmix(&x); }
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rng_next(rng_t *r) {
  uint64_t *s = r->s, res = rotl(s[0] + s[3], 23) + s[0], t = s[1] << 17;
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45); return res; }
static inline double rng_u(rng_t *r) { return ((rng_next(r) >> 11) + 0.5) * (1.0 / 9007199254740992.0); }   /* in (0, 1) */
void fill_gauss(uint64_t seed, long n, double *out) {
  rng_t r; rng_seed(&r, seed);
  for (long i = 0; i < n; i += 2) {
    double u = rng_u(&r), w = rng_u(&r), m = sqrt(-2.0 * log(u)), a = 6.283185307179586 * w;
    out[i] = m * cos(a); if (i + 1 < n) out[i + 1] = m * sin(a); }
}

/* ---- Bessel J_0..J_K (z) by downward recurrence, normalised by J_0 + 2 sum J_2k = 1 */
static void bessel(double z, int K, double *J) {
  int M = K + 30 + (int)(2.0 * sqrt(40.0 * (K + 1))); M += M & 1;
  double jp = 0.0, j = 1e-300, sum = 0.0;
  for (int k = M; k >= 1; k--) {
    double jm = 2.0 * k / z * j - jp; jp = j; j = jm;
    if (k - 1 <= K) J[k - 1] = j;
    if (((k - 1) & 1) == 0) sum += (k - 1 == 0 ? 1.0 : 2.0) * j;
    if (fabs(j) > 1e250) { j *= 1e-250; jp *= 1e-250; sum *= 1e-250; for (int q = k - 1; q <= K; q++) J[q] *= 1e-250; }
  }
  for (int k = 0; k <= K; k++) J[k] /= sum;
}

/* ---- one thread's workspace; fields are stored with a border of one zero site: index (ix+1)*W + (iy+1), W = L+2 */
typedef struct { int L, W; double *re[3], *im[3], *d, *cs, *sn; } ws_t;
static void ws_alloc(ws_t *w, int L) {
  w->L = L; w->W = L + 2; size_t n = (size_t)w->W * w->W;
  for (int q = 0; q < 3; q++) { w->re[q] = aligned_alloc(64, ((n * 8 + 63) / 64) * 64); w->im[q] = aligned_alloc(64, ((n * 8 + 63) / 64) * 64); memset(w->re[q], 0, n * 8); memset(w->im[q], 0, n * 8); }
  w->d = aligned_alloc(64, ((n * 8 + 63) / 64) * 64); memset(w->d, 0, n * 8);
  w->cs = malloc(L * 8); w->sn = malloc(L * 8);
}
static void ws_free(ws_t *w) { for (int q = 0; q < 3; q++) { free(w->re[q]); free(w->im[q]); } free(w->d); free(w->cs); free(w->sn); }

/* psi (in re[0], im[0]) <- exp(-i H dt) psi up to a global phase. H = a + b Ht, d = (pot - a)/b, ib = 1/b. */
static void cheb(ws_t *w, double dt, double b, double ib) {
  const int L = w->L, W = w->W; double z = b * dt; int K = (int)(z + 8.0 * cbrt(z) + 12.0);
  double *J = malloc((K + 1) * 8); bessel(z, K, J);
  double *p0r = w->re[0], *p0i = w->im[0], *p1r = w->re[1], *p1i = w->im[1], *ar = w->re[2], *ai = w->im[2];
  const double *d = w->d;
  /* p1 = Ht p0;  acc = J0 p0 + 2 (-i) J1 p1 */
  for (int ix = 1; ix <= L; ix++) {
    const double c = w->cs[ix - 1], s = w->sn[ix - 1]; const size_t o = (size_t)ix * W;
    for (int iy = 1; iy <= L; iy++) { const size_t i = o + iy;
      double hr = p0r[i - W] + p0r[i + W] + c * (p0r[i - 1] + p0r[i + 1]) - s * (p0i[i - 1] - p0i[i + 1]);
      double hi = p0i[i - W] + p0i[i + W] + c * (p0i[i - 1] + p0i[i + 1]) + s * (p0r[i - 1] - p0r[i + 1]);
      double nr = d[i] * p0r[i] - ib * hr, ni = d[i] * p0i[i] - ib * hi;
      p1r[i] = nr; p1i[i] = ni;
      ar[i] = J[0] * p0r[i] + 2.0 * J[1] * ni; ai[i] = J[0] * p0i[i] - 2.0 * J[1] * nr; }
  }
  for (int n = 2; n <= K; n++) {      /* p0 <- 2 Ht p1 - p0 (in place), acc += 2 (-i)^n J_n p0; then swap */
    const double cn = 2.0 * J[n]; const int m = n & 3;
    const double crr = m == 0 ? cn : m == 2 ? -cn : 0.0, cri = m == 1 ? cn : m == 3 ? -cn : 0.0;   /* (-i)^n = crr/cn - i cri/cn */
    for (int ix = 1; ix <= L; ix++) {
      const double c = w->cs[ix - 1], s = w->sn[ix - 1]; const size_t o = (size_t)ix * W;
      for (int iy = 1; iy <= L; iy++) { const size_t i = o + iy;
        double hr = p1r[i - W] + p1r[i + W] + c * (p1r[i - 1] + p1r[i + 1]) - s * (p1i[i - 1] - p1i[i + 1]);
        double hi = p1i[i - W] + p1i[i + W] + c * (p1i[i - 1] + p1i[i + 1]) + s * (p1r[i - 1] - p1r[i + 1]);
        double nr = 2.0 * (d[i] * p1r[i] - ib * hr) - p0r[i], ni = 2.0 * (d[i] * p1i[i] - ib * hi) - p0i[i];
        p0r[i] = nr; p0i[i] = ni;
        ar[i] += crr * nr + cri * ni; ai[i] += crr * ni - cri * nr; }
    }
    double *t; t = p0r; p0r = p1r; p1r = t; t = p0i; p0i = p1i; p1i = t;
  }
  /* result into slot 0, the other two slots are scratch */
  w->re[0] = ar; w->im[0] = ai; w->re[1] = p0r; w->im[1] = p0i; w->re[2] = p1r; w->im[2] = p1i;
  free(J);
}

/* measure on the window [xa, xb] x [ya, yb] (site indices ix, iy): rho, sx, sy -> out[3][nw] with weight wgt; centroid -> cen[2] */
static void measure(const ws_t *w, int xa, int xb, int ya, int yb, double wgt, double *out, double *cen) {
  const int L = w->L, W = w->W, R = (L - 1) / 2, nwy = yb - ya + 1; const size_t nw = (size_t)(xb - xa + 1) * nwy;
  const double *r = w->re[0], *m = w->im[0];
  for (int ix = xa; ix <= xb; ix++) {
    const double c = w->cs[ix], s = w->sn[ix];
    for (int iy = ya; iy <= yb; iy++) {
      const size_t i = (size_t)(ix + 1) * W + iy + 1, k = (size_t)(ix - xa) * nwy + (iy - ya);
      const double pr = r[i], pi = m[i];
      /* bond a -> b: J = -2 Im(conj(psi_b) t psi_a), t the hopping phase from a to b */
      double jxp = -2.0 * (r[i + W] * pi - m[i + W] * pr);                 /* (ix,iy) -> (ix+1,iy) */
      double jxm = -2.0 * (pr * m[i - W] - pi * r[i - W]);                 /* (ix-1,iy) -> (ix,iy) */
      double ur = c * pr - s * pi, ui = c * pi + s * pr;                   /* phase * psi(ix,iy) */
      double jyp = -2.0 * (r[i + 1] * ui - m[i + 1] * ur);                 /* (ix,iy) -> (ix,iy+1) */
      double dr = c * r[i - 1] - s * m[i - 1], di = c * m[i - 1] + s * r[i - 1];
      double jym = -2.0 * (pr * di - pi * dr);                             /* (ix,iy-1) -> (ix,iy) */
      out[k] += wgt * (pr * pr + pi * pi); out[nw + k] += wgt * 0.5 * (jxp + jxm); out[2 * nw + k] += wgt * 0.5 * (jyp + jym);
    }
  }
  double cx = 0, cy = 0;
  for (int ix = 0; ix < L; ix++) { double rs = 0, ys = 0; const size_t o = (size_t)(ix + 1) * W + 1;
    for (int iy = 0; iy < L; iy++) { double p = r[o + iy] * r[o + iy] + m[o + iy] * m[o + iy]; rs += p; ys += p * (iy - R); }
    cx += rs * (ix - R); cy += ys; }
  cen[0] += wgt * cx; cen[1] += wgt * cy;
}

/* set the potential (v scaled by sgn * sigma, minus F y) and load psi0; returns b, the half-width of the spectrum bound */
static double setup(ws_t *w, const double *v, double sgn, double sigma, double force, double phi, const double *psi0) {
  const int L = w->L, W = w->W, R = (L - 1) / 2; double lo = 1e300, hi = -1e300;
  for (int ix = 0; ix < L; ix++) for (int iy = 0; iy < L; iy++) { double p = sgn * sigma * v[(size_t)ix * L + iy] - force * (iy - R);
    w->d[(size_t)(ix + 1) * W + iy + 1] = p; if (p < lo) lo = p; if (p > hi) hi = p; }
  double a = 0.5 * (hi + lo), b = 0.5 * (hi - lo + 8.0) * 1.001;
  for (int ix = 0; ix < L; ix++) { w->cs[ix] = cos(phi * (ix - R)); w->sn[ix] = sin(phi * (ix - R));
    for (int iy = 0; iy < L; iy++) { size_t i = (size_t)(ix + 1) * W + iy + 1; w->d[i] = (w->d[i] - a) / b;
      w->re[0][i] = psi0[2 * ((size_t)ix * L + iy)]; w->im[0][i] = psi0[2 * ((size_t)ix * L + iy) + 1]; } }
  return b;
}

/* one potential given explicitly (for checking against sim_mag.py): out[nf][3][nw], cen[nf][2] */
void chan_one(int L, double phi, double sigma, double force, const double *v, const double *psi0, int nf, const double *times,
              int xa, int xb, int ya, int yb, double *out, double *cen) {
  _mm_setcsr(_mm_getcsr() | 0x8040);
  ws_t w; ws_alloc(&w, L); const size_t nw = (size_t)(xb - xa + 1) * (yb - ya + 1);
  double b = setup(&w, v, 1.0, sigma, force, phi, psi0);
  memset(out, 0, nf * 3 * nw * 8); memset(cen, 0, nf * 2 * 8);
  for (int k = 0; k < nf; k++) { if (k) cheb(&w, times[k] - times[k - 1], b, 1.0 / b); measure(&w, xa, xb, ya, yb, 1.0, out + k * 3 * nw, cen + 2 * k); }
  ws_free(&w);
}

/* npairs antithetic pairs with seeds seed0 + first, ..., in nthreads threads. Adds to S1, S2 [nf][3][nw] and C1, C2 [nf][2]. */
void chan_pairs(int L, double phi, double sigma, double force, const double *psi0, int nf, const double *times,
                int xa, int xb, int ya, int yb, uint64_t seed0, long first, long npairs, int nthreads,
                double *S1, double *S2, double *C1, double *C2) {
  const size_t nw = (size_t)(xb - xa + 1) * (yb - ya + 1), nb = (size_t)nf * 3 * nw;
  #pragma omp parallel num_threads(nthreads)
  {
    _mm_setcsr(_mm_getcsr() | 0x8040);
    ws_t w; ws_alloc(&w, L);
    double *v = malloc((size_t)L * L * 8 + 16), *buf = malloc(nb * 8), *cb = malloc(nf * 2 * 8);
    #pragma omp for schedule(dynamic, 1)
    for (long p = 0; p < npairs; p++) {
      fill_gauss(seed0 * 0x100000001b3ULL + (uint64_t)(first + p), (long)L * L, v);
      memset(buf, 0, nb * 8); memset(cb, 0, nf * 2 * 8);
      for (int sg = 0; sg < 2; sg++) {
        double b = setup(&w, v, sg ? -1.0 : 1.0, sigma, force, phi, psi0);
        for (int k = 0; k < nf; k++) { if (k) cheb(&w, times[k] - times[k - 1], b, 1.0 / b); measure(&w, xa, xb, ya, yb, 0.5, buf + k * 3 * nw, cb + 2 * k); }
      }
      #pragma omp critical
      { for (size_t i = 0; i < nb; i++) { S1[i] += buf[i]; S2[i] += buf[i] * buf[i]; }
        for (int i = 0; i < 2 * nf; i++) { C1[i] += cb[i]; C2[i] += cb[i] * cb[i]; } }
    }
    free(v); free(buf); free(cb); ws_free(&w);
  }
}
