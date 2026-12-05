#include <algorithm>
#include <cstdint>

extern "C" void scatter(int n, int ny, int nbulk, const double* buf,
    const double* survival, const int* lower, const double* left,
    const double* right, const double* weight, const int* indices,
    const double* coefficients, double* out) {
    std::fill(out, out+n*ny, 0.);
    for (int j=0; j<nbulk; ++j) {
        const double s = survival[j];
        for (int k=0; k<n; ++k) {
            const int pos = j*n+k;
            const double b = buf[pos]*s*weight[k];
            const int idx = lower[pos];
            if (idx >= 0) {
                out[idx*n+k] += b*left[pos];
                if (idx+1 < ny) out[(idx+1)*n+k] += b*right[pos];
            }
        }
    }
    const int first = nbulk*n;
    for (int pos=first; pos<n*ny; ++pos) {
        const double b = buf[pos]*survival[pos/n]*weight[pos%n];
        const int* ids = indices+4*(pos-first);
        const double* c = coefficients+4*(pos-first);
        for (int k=0; k<4; ++k) {
            if (ids[k] >= 0) out[ids[k]] += b*c[k];
        }
    }
}

extern "C" void add_sparse(int ny, int n, const double* from,
    const int* ptr, const int* col, const double* value, double* out) {
    for (int j=0; j<ny; ++j) {
        const double* a=from+j*n;
        double* b=out+j*n;
        for (int k=0; k<n; ++k) {
            double total=0.;
            for (int ix=ptr[k]; ix<ptr[k+1]; ++ix) {
                total += a[col[ix]]*value[ix];
            }
            b[k]+=total;
        }
    }
}
