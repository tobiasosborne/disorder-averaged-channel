#include <algorithm>
#include <cmath>
#include <complex>
#include <vector>

using Complex = std::complex<double>;
extern "C" void scipy_zgesv_(const int*, const int*, Complex*, const int*, int*,
                             Complex*, const int*, int*);

// Inverse surface matrices and right surface matrices are symmetric. Solve
// their difference against the preconditioned left source for each field pair.
extern "C" int join_pairs(int n, int w, int targets, const Complex* left_inverse,
                          const Complex* source, const Complex* right_surface,
                          const Complex* marks, Complex* values, Complex* contact) {
    int failures = 0;
    const int one = 1;
    #pragma omp parallel reduction(+:failures)
    {
        std::vector<Complex> matrix(w*w), rhs(w);
        std::vector<int> pivots(w);
        #pragma omp for schedule(static)
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                for (int k = 0; k < w*w; ++k)
                    matrix[k] = left_inverse[i*w*w+k] - right_surface[j*w*w+k];
                std::copy_n(source+i*w, w, rhs.begin());
                int info = 0;
                scipy_zgesv_(&w, &one, matrix.data(), &w, pivots.data(), rhs.data(), &w, &info);
                failures += (info != 0);
                if (contact)
                    std::copy_n(rhs.begin(), w, contact+(static_cast<long>(i)*n+j)*w);
                for (int x = 0; x < targets; ++x) {
                    const Complex* mark = marks+(j*targets+x)*w;
                    Complex value = 0;
                    for (int k = 0; k < w; ++k) value += mark[k]*rhs[k];
                    values[(static_cast<long>(x)*n+i)*n+j] = value;
                }
            }
        }
    }
    return failures;
}

// Rectangular open patch. Chebyshev recurrence in real arrays, followed by
// linear combinations with complex Bessel coefficients at the requested times.
extern "C" void propagate(int tasks, int nx, int ny, int origin, int degree,
                          int times, int targets, const int* left_map,
                          const int* right_map, const double* left, const double* right,
                          int nl, int nr, const int* pairs, const int* landings,
                          const double* scale, const int* scale_idx, const Complex* weights, Complex* values) {
    const int sites = nx*ny;
    #pragma omp parallel
    {
        std::vector<double> potential(sites), before(sites), current(sites), next(sites);
        #pragma omp for schedule(static)
        for (int task = 0; task < tasks; ++task) {
            int i = pairs[2*task], j = pairs[2*task+1];
            double step = 1.0/scale[task];
            for (int k = 0; k < sites; ++k) {
                int l = left_map[k], r = right_map[k];
                potential[k] = step*(l >= 0 ? left[i*nl+l] : right[j*nr+r]);
            }
            std::fill(before.begin(), before.end(), 0.0);
            std::fill(current.begin(), current.end(), 0.0);
            before[origin] = 1.0;
            current[origin] = potential[origin];
            for (int offset : {-ny, ny, -1, 1}) current[origin+offset] = -step;
            for (int order = 0; order <= degree; ++order) {
                for (int t = 0; t < times; ++t) {
                    Complex coeff = weights[(static_cast<long>(scale_idx[task])*times+t)*(degree+1)+order];
                    if (coeff == Complex(0,0)) continue;
                    for (int x = 0; x < targets; ++x) {
                        auto out = (static_cast<long>(t)*tasks+task)*targets+x;
                        values[out] += coeff*before[landings[x]];
                    }
                }
                if (order+1 >= degree) {
                    before.swap(current);
                    continue;
                }
                for (int x = 0; x < nx; ++x) {
                    const double* slab = current.data()+x*ny;
                    double* out = next.data()+x*ny;
                    const double* prev = before.data()+x*ny;
                    const double* onsite = potential.data()+x*ny;
                    const double* minus = x > 0 ? slab-ny : nullptr;
                    const double* plus = x+1 < nx ? slab+ny : nullptr;
                    for (int y = 0; y < ny; ++y) {
                        double neighbours = (minus ? minus[y] : 0) + (plus ? plus[y] : 0);
                        neighbours += (y > 0 ? slab[y-1] : 0) + (y+1 < ny ? slab[y+1] : 0);
                        out[y] = 2*(onsite[y]*slab[y]-step*neighbours) - prev[y];
                    }
                }
                before.swap(current);
                current.swap(next);
            }
        }
    }
}
