#include <algorithm>
#include <cmath>
#include <cstddef>
#include <vector>

// Two-part 2*pi keeps phase reduction accurate when the phase is large.
// Reducing first also keeps the vector libm call on its small-argument path.
inline double sinc(double phase) {
    constexpr double turn_hi = 6.283185307179586232;
    constexpr double turn_lo = 2.449293598294706414e-16;
    constexpr double inverse_turn = 0.15915494309189533577;
    if (phase <= 1e-8) return 1.0;
    if (phase > 1e16) return 0.0;  // Absolute sinc envelope is below roundoff.
    const double turns = std::nearbyint(phase * inverse_turn);
    const double reduced = std::fma(-turns, turn_lo, std::fma(-turns, turn_hi, phase));
    return std::sin(reduced) / phase;
}

// Keep sine evaluation separate from the signed reduction so both loops can
// vectorize. A separate bounded buffer avoids building the full time matrix.
[[gnu::noinline]] void fill_sinc(int n, const double* gaps, double time, double* output) {
    for (int j = 0; j < n; ++j)
        output[j] = sinc(gaps[j] * time);
}

// Evaluate one triangle of the exact signed spectrum. A single landing supplies
// the outer product implicitly. A region supplies its lower Gram triangle.
extern "C" int windows(int n, int nt, const double* energies, const double* times,
                       const double* gram, const double* marks, double* output) {
    constexpr int block = 2048;
    alignas(32) double gaps[block], weights[block], kernels[block];
    int used = 0;
    double plateau = 0, cancellation = 0, absolute = 0;
    for (int i = 0; i < n; ++i)
        plateau += gram ? gram[std::size_t(i) * n + i] : marks[i] * marks[i];
    std::fill_n(output, nt, plateau);
    double envelope = 0;

    auto flush = [&] {
        for (int k = 0; k < nt; ++k) {
            fill_sinc(used, gaps, times[k], kernels);
            double total = 0;
            for (int j = 0; j < used; ++j)
                total += weights[j] * kernels[j];
            output[k] += total;
        }
        used = 0;
    };

    for (int i = 0; i < n; ++i) {
        const double* column = gram ? gram + std::size_t(i) * n : nullptr;
        for (int j = i + 1; j < n; ++j) {
            const double gap = energies[j] - energies[i];
            if (!(gap > 0)) return 1;
            const double w = 2 * (gram ? column[j] : marks[i] * marks[j]);
            gaps[used] = gap;
            weights[used++] = w;
            absolute += std::abs(w);
            cancellation += w;
            envelope += std::abs(w) / gap;
            if (used == block) flush();
        }
    }
    if (used) flush();
    output[nt] = plateau;
    output[nt + 1] = envelope;
    output[nt + 2] = plateau + cancellation;
    output[nt + 3] = absolute;
    return 0;
}

// Row-major kernel matrix for a tile shared by all spatial shells.
extern "C" void kernel_tile(int n, int nt, const double* gaps, const double* times,
                            double* result) {
    for (int k = 0; k < nt; ++k)
        for (int j = 0; j < n; ++j) {
            const double x = gaps[j] * times[k];
            result[std::size_t(k) * n + j] = sinc(x);
        }
}
