#include <math.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

static int minimum(int a, int b) { return a < b ? a : b; }

static double *entry(double *a, int stride, int i, int j)
{
    if (i < j) {
        const int tmp = i;
        i = j;
        j = tmp;
    }
    return a + (size_t)stride * j + i - j;
}

/* Symmetric Givens chasing followed by updates to panels of requested rows.
   Panels keep the row accumulators cache resident when the lattice is large. */
typedef struct {
    double c, s;
    int lower;
} Rotation;

static void apply_panels(double *q, int n, int rows, const Rotation *rotations,
                         size_t length, int panel_width)
{
    for (int first = 0; first < rows; first += panel_width) {
        const int width = minimum(panel_width, rows-first);
        double *const panel = q + (size_t)first*n;
        for (size_t l = 0; l < length; ++l) {
            const Rotation rot = rotations[l];
            double *restrict qi = panel + (size_t)(rot.lower-1)*width;
            double *restrict qj = qi + width;
            for (int k = 0; k < width; ++k) {
                const double left = qi[k], right = qj[k];
                qi[k] = rot.c*left + rot.s*right;
                qj[k] = rot.c*right - rot.s*left;
            }
        }
    }
}

int reduce_band_tiled(double *a, int n, int bandwidth, double *q, int rows)
{
    enum { column_batch = 8, max_panel = 24 };
    const int stride = bandwidth + 2;
    const int panel_width = n < 2700 ? rows : max_panel;
    const size_t capacity = (size_t)column_batch*(n+bandwidth);
    Rotation *rotations = malloc(capacity*sizeof(*rotations));
    double *panels = malloc((size_t)n*rows*sizeof(*panels));
    if (rotations == NULL || panels == NULL) {
        free(rotations);
        free(panels);
        return 1;
    }

    for (int first = 0; first < rows; first += panel_width) {
        const int width = minimum(panel_width, rows-first);
        for (int j = 0; j < n; ++j) {
            memcpy(panels+(size_t)first*n+(size_t)j*width,
                   q+(size_t)j*rows+first, (size_t)width*sizeof(*q));
        }
    }

    size_t count = 0;
    for (int col = 0; col < n - 2; ++col) {
        for (int lower = minimum(n - 1, col + bandwidth); lower > col + 1; --lower) {
            int target = col;
            for (int j = lower; j < n; j += bandwidth) {
                const int i = j - 1;
                double *remove = entry(a, stride, j, target);
                if (*remove == 0.0) break;
                double *retain = remove - 1;
                const double r = hypot(*retain, *remove);
                const double c = *retain / r;
                const double s = *remove / r;
                *retain = r;
                *remove = 0.0;

                // Rows to the left of target are already zero at both sites.
                double *x = entry(a, stride, i, target+1);
                for (int k = target + 1; k < i; ++k) {
                    const double u = x[0], v = x[1];
                    x[0] = c*u + s*v;
                    x[1] = c*v - s*u;
                    x += stride-1;
                }
                x = entry(a, stride, j+1, i);
                double *y = x + stride-1;
                const int last = minimum(n - 1, j + bandwidth);
                for (int k = j + 1; k <= last; ++k) {
                    const double u = *x, v = *y;
                    *x++ = c*u + s*v;
                    *y++ = c*v - s*u;
                }

                x = entry(a, stride, i, i);
                y = x + stride;
                const double u = *x, v = *y, w = x[1];
                const double csw = 2*c*s*w;
                *x = c*c*u + s*s*v + csw;
                *y = s*s*u + c*c*v - csw;
                x[1] = c*s*(v-u) + (c*c-s*s)*w;
                rotations[count++] = (Rotation){c, s, j};
                target = i;
            }
        }
        if ((col+1) % column_batch == 0 || col == n-3) {
            apply_panels(panels, n, rows, rotations, count, panel_width);
            count = 0;
        }
    }

    for (int first = 0; first < rows; first += panel_width) {
        const int width = minimum(panel_width, rows-first);
        for (int j = 0; j < n; ++j) {
            memcpy(q+(size_t)j*rows+first,
                   panels+(size_t)first*n+(size_t)j*width, (size_t)width*sizeof(*q));
        }
    }
    free(panels);
    free(rotations);
    return 0;
}

/* Apply a short Chebyshev propagator with one zero halo cell along each edge.
   Work holds the two previous real and imaginary vectors and an output stencil. */
void cheb_step(double *psi_re, double *psi_im, const double *v, int side, double inv_a,
               const double *coefficients, int order, double *work)
{
    const size_t n = (size_t)side * side;
    double *prev_re = work, *prev_im = work+n, *cur_re = work+2*n, *cur_im = work+3*n;
    double *next_re = work+4*n, *next_im = work+5*n;
    for (size_t p = 0; p < n; ++p) {
        cur_re[p] = psi_re[p]; cur_im[p] = psi_im[p];
        prev_re[p] = 0.; prev_im[p] = 0.;
        psi_re[p] *= coefficients[0]; psi_im[p] *= coefficients[0];
    }
    for (int k = 1; k <= order; ++k) {
        const double factor = k == 1 ? inv_a : 2*inv_a;
        const double c = coefficients[k];
        for (int y = 1; y < side-1; ++y) {
            const size_t end = (size_t)(y+1)*side - 1;
            for (size_t p = (size_t)y*side + 1; p < end; ++p) {
                const double re = factor * (v[p]*cur_re[p] - cur_re[p-1] - cur_re[p+1]
                                            - cur_re[p-side] - cur_re[p+side]) - prev_re[p];
                const double im = factor * (v[p]*cur_im[p] - cur_im[p-1] - cur_im[p+1]
                                            - cur_im[p-side] - cur_im[p+side]) - prev_im[p];
                next_re[p] = re;
                next_im[p] = im;
                if (k % 2 == 0) {
                    psi_re[p] += c*re;
                    psi_im[p] += c*im;
                } else {
                    psi_re[p] -= c*im;
                    psi_im[p] += c*re;
                }
            }
        }
        double *swap = prev_re; prev_re = cur_re; cur_re = next_re; next_re = swap;
        swap = prev_im; prev_im = cur_im; cur_im = next_im; next_im = swap;
    }
}
