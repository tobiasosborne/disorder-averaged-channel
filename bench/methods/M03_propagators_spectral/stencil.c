/* Fused Dirichlet Chebyshev recurrence for a source at the center. */
#include <stddef.h>

static int larger(int x, int y) { return x > y ? x : y; }
static int smaller(int x, int y) { return x < y ? x : y; }

static double h_at(const double *v, const double *q, int n, int i, int j)
{
    size_t index = (size_t)i * n + j;
    double value = v[index] * q[index];
    if (i > 0) value -= q[index - n];
    if (i + 1 < n) value -= q[index + n];
    if (j > 0) value -= q[index - 1];
    if (j + 1 < n) value -= q[index + 1];
    return value;
}

void projected_moments(const double *v, double *moments, double *previous,
                       double *current, double *next, int n, int r, int degree, double a)
{
    int center = n / 2;
    int width = 2*r + 1;
    size_t area = (size_t)width * width;
    previous[(size_t)center*n + center] = 1.0;
    for (int k = 0; k <= degree; ++k) {
        const double *state;
        if (k == 0) {
            state = previous;
        } else if (k == 1) {
            for (int i = center - 1; i <= center + 1; ++i) {
                for (int j = center - 1; j <= center + 1; ++j) {
                    current[(size_t)i*n+j] = h_at(v, previous, n, i, j) / a;
                }
            }
            state = current;
        } else {
            const double scale = 2.0 / a;
            for (int i = larger(0, center-k); i <= smaller(n-1, center+k); ++i) {
                int row_distance = i >= center ? i - center : center - i;
                int span = k - row_distance;
                int lo = larger(0, center-span);
                int hi = smaller(n-1, center+span);
                size_t index = (size_t)i*n;
                if (lo == 0) {
                    next[index] = scale*h_at(v, current, n, i, 0) - previous[index];
                }
                if (hi == n-1) {
                    next[index+hi] = scale*h_at(v, current, n, i, hi) - previous[index+hi];
                }
                for (int j = larger(1, lo); j <= smaller(n-2, hi); ++j) {
                    size_t place = index + j;
                    double value = v[place]*current[place];
                    if (i > 0) value -= current[place-n];
                    if (i + 1 < n) value -= current[place+n];
                    value -= current[place-1];
                    value -= current[place+1];
                    next[place] = scale*value - previous[place];
                }
            }
            double *old = previous;
            previous = current;
            current = next;
            next = old;
            state = current;
        }
        for (int i = 0; i < width; ++i) {
            for (int j = 0; j < width; ++j) {
                size_t point = (size_t)(center-r+i)*n + center-r+j;
                moments[(size_t)k*area + (size_t)i*width + j] = state[point];
            }
        }
    }
}
