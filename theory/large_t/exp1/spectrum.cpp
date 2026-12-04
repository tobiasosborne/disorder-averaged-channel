#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

#ifdef SCIPY_BLAS
#define dsyevd_ scipy_dsyevd_
#define dsbevd_ scipy_dsbevd_
#define dsyrk_ scipy_dsyrk_
#endif
extern "C" {
void dsyevd_(const char*, const char*, const int*, double*, const int*, double*,
             double*, const int*, int*, const int*, int*);
void dsbevd_(const char*, const char*, const int*, const int*, double*, const int*, double*,
             double*, const int*, double*, const int*, int*, const int*, int*);
void dsyrk_(const char*, const char*, const int*, const int*, const double*,
            const double*, const int*, const double*, double*, const int*);
}

namespace {
constexpr int field_side = 105;
constexpr double log_min = -16.0;
constexpr int bins_per_decade = 200;
constexpr int bin_count = 19 * bins_per_decade + 1;
constexpr double saturation_time = 1e8;
constexpr std::array<double, 10> audit_log_time = {-2, -1, 0, 0.5, 1, 2, 3, 5, 8, 12};
constexpr char upper = 'U', lower = 'L', vectors = 'V', no_transpose = 'N';
constexpr double one = 1.0, quarter = 0.25;

struct Site {
    int index;
    int multiplicity;
};

template <typename T>
void write(std::ostream& out, const T& value) {
    out.write(reinterpret_cast<const char*>(&value), sizeof(T));
}

template <typename T>
void write_array(std::ostream& out, const T* first, size_t count) {
    out.write(reinterpret_cast<const char*>(first), count * sizeof(T));
}

struct Patch {
    int side, n, center, max_d;
    std::vector<std::vector<Site>> shells;
    std::vector<double> energies, eigvecs, weighted, gram, shell_vectors;

    Patch(int side, int max_d, bool spectral)
        : side(side), n(side * side), center(n / 2), max_d(max_d), shells(max_d + 1),
          energies(n), eigvecs(size_t(n) * n),
          weighted(spectral ? size_t(n) * n : 0), gram(spectral ? size_t(n) * n : 0) {
        for (int site = 0; site < n; ++site) {
            const int dx = std::abs(site % side - side / 2);
            const int dy = std::abs(site / side - side / 2);
            const int x_shell = std::min(dx, max_d);
            const int y_shell = std::min(dy, max_d);
            if (x_shell == y_shell) {
                if (x_shell > 0) shells[x_shell].push_back({site, 2});
            } else {
                if (x_shell > 0) shells[x_shell].push_back({site, 1});
                if (y_shell > 0) shells[y_shell].push_back({site, 1});
            }
        }
        size_t max_shell = 0;
        for (const auto& shell : shells) max_shell = std::max(max_shell, shell.size());
        if (spectral) shell_vectors.resize(max_shell * n);
    }

    void diagonalize(double sigma, int seed, int sample) {
        const char* driver = std::getenv("EXP1_DRIVER");
        const bool band = driver && std::string(driver) == "band";
        const int ld_band = side + 1;
        std::vector<double> band_matrix(band ? size_t(ld_band) * n : 0);
        if (!band) std::fill(eigvecs.begin(), eigvecs.end(), 0.0);
        double* hamiltonian = band ? band_matrix.data() : eigvecs.data();
        const int stride = band ? ld_band : n + 1;
        std::seed_seq sequence{seed, sample};
        std::mt19937_64 rng(sequence);
        std::normal_distribution<double> gaussian;
        const int offset = (field_side - side) / 2;
        for (int y = 0; y < field_side; ++y) {
            for (int x = 0; x < field_side; ++x) {
                const double potential = sigma * gaussian(rng);
                const int ix = x - offset, iy = y - offset;
                if (ix < 0 || iy < 0 || ix >= side || iy >= side) continue;
                const int site = iy * side + ix;
                const size_t diagonal = size_t(site) * stride;
                hamiltonian[diagonal] = potential;
                if (ix + 1 < side) hamiltonian[diagonal + 1] = -1;
                if (iy + 1 < side) hamiltonian[diagonal + side] = -1;
            }
        }
        double work_query;
        int iwork_query, info, query = -1;
        if (band)
            dsbevd_(&vectors, &lower, &n, &side, band_matrix.data(), &ld_band, energies.data(),
                    eigvecs.data(), &n, &work_query, &query, &iwork_query, &query, &info);
        else
            dsyevd_(&vectors, &lower, &n, eigvecs.data(), &n, energies.data(), &work_query,
                    &query, &iwork_query, &query, &info);
        if (info != 0) throw std::runtime_error("LAPACK workspace query failed");
        const int lwork = int(work_query), liwork = iwork_query;
        std::vector<double> work(lwork);
        std::vector<int> iwork(liwork);
        if (band)
            dsbevd_(&vectors, &lower, &n, &side, band_matrix.data(), &ld_band, energies.data(),
                    eigvecs.data(), &n, work.data(), &lwork, iwork.data(), &liwork, &info);
        else
            dsyevd_(&vectors, &lower, &n, eigvecs.data(), &n, energies.data(), work.data(),
                    &lwork, iwork.data(), &liwork, &info);
        if (info != 0) throw std::runtime_error("LAPACK eigensolver failed");
        if (std::adjacent_find(energies.begin(), energies.end(),
                               [](double a, double b) { return !(a < b); }) != energies.end())
            throw std::runtime_error("Unordered or numerically degenerate spectrum");
    }

    void diagonal(std::ostream& out) {
        std::vector<double> density(n), half(max_d + 1);
        for (int i = 0; i < n; ++i) {
            const double* u = eigvecs.data() + size_t(i) * n;
            const double launch = u[center] * u[center];
            for (int x = 0; x < n; ++x) density[x] += launch * u[x] * u[x];
        }
        const double total = [&] {
            double sum = 0;
            for (double p : density) sum += p;
            return sum;
        }();
        double escape10 = 0;
        for (int x = 0; x < n; ++x)
            if (std::max(std::abs(x % side - side / 2), std::abs(x / side - side / 2)) > 10)
                escape10 += density[x];
        write(out, density[center]);
        write(out, escape10);
        write(out, total);
        double cumulative = 0;
        for (int d = max_d; d >= 1; --d) {
            for (const Site& site : shells[d])
                cumulative += quarter * site.multiplicity * density[site.index];
            half[d] = cumulative;
        }
        write_array(out, half.data() + 1, max_d);
    }

    void spectral(std::ostream& out, bool audit) {
        // Transpose in tiles to gather vectors contiguous in the eigenstate index.
        for (int ib = 0; ib < n; ib += 48)
            for (int xb = 0; xb < n; xb += 48)
                for (int x = xb; x < std::min(xb + 48, n); ++x)
                    for (int i = ib; i < std::min(ib + 48, n); ++i) {
                        const double* u = eigvecs.data() + size_t(i) * n;
                        weighted[size_t(x) * n + i] = u[center] * u[x];
                    }
        const size_t pair_count = size_t(n) * (n - 1) / 2;
        std::vector<uint16_t> left_bin(pair_count);
        std::vector<double> fraction(pair_count), envelope(pair_count);
        size_t pair = 0;
        for (int j = 0; j < n; ++j) {
            for (int i = 0; i < j; ++i, ++pair) {
                const double gap = energies[j] - energies[i];
                const double location = (std::log10(gap) - log_min) * bins_per_decade;
                if (!(location >= 0 && location < bin_count - 1))
                    throw std::runtime_error("Gap outside archive grid");
                left_bin[pair] = int(location);
                fraction[pair] = location - left_bin[pair];
                envelope[pair] = std::min(1.0, 1 / (saturation_time * gap));
            }
        }

        for (int d = max_d; d >= 1; --d) {
            const int k = shells[d].size();
            for (int col = 0; col < k; ++col) {
                const auto [site, multiplicity] = shells[d][col];
                const double* from = weighted.data() + size_t(site) * n;
                double* to = shell_vectors.data() + size_t(col) * n;
                if (multiplicity == 1) std::copy_n(from, n, to);
                else for (int i = 0; i < n; ++i) to[i] = std::sqrt(2.0) * from[i];
            }
            const double beta = d == max_d ? 0.0 : one;
            dsyrk_(&upper, &no_transpose, &n, &k, &quarter, shell_vectors.data(), &n,
                   &beta, gram.data(), &n);
            summarize(out, left_bin, fraction, envelope, audit);
        }
    }

    void summarize(std::ostream& out, const std::vector<uint16_t>& left_bin,
                   const std::vector<double>& fraction, const std::vector<double>& envelope,
                   bool audit) const {
        std::array<double, bin_count> histogram{};
        std::array<double, audit_log_time.size()> exact{};
        double plateau = 0, total = 0, abs_bound = 0, dominant = 0;
        double dominant_gap = std::numeric_limits<double>::quiet_NaN();
        size_t pair = 0;
        for (int j = 0; j < n; ++j) {
            const double* col = gram.data() + size_t(j) * n;
            plateau += col[j];
            for (int i = 0; i < j; ++i, ++pair) {
                const double w = 2 * col[i];
                const double abs_w = std::abs(w);
                const int bin = left_bin[pair];
                const double right_w = w * fraction[pair];
                histogram[bin] += w - right_w;
                histogram[bin + 1] += right_w;
                total += w;
                abs_bound += abs_w * envelope[pair];
                if (abs_w > std::abs(dominant)) {
                    dominant = w;
                    dominant_gap = energies[j] - energies[i];
                }
                if (audit) {
                    const double gap = energies[j] - energies[i];
                    for (size_t t = 0; t < audit_log_time.size(); ++t) {
                        const double z = gap * std::exp(audit_log_time[t]);
                        exact[t] += w * (1 - std::sin(z) / z);
                    }
                }
            }
        }
        write(out, plateau);
        write(out, std::log10(dominant_gap));
        write(out, dominant);
        write(out, abs_bound);
        write(out, plateau + total);
        int32_t first = 0, stop = bin_count;
        while (first < stop && histogram[first] == 0) ++first;
        while (stop > first && histogram[stop - 1] == 0) --stop;
        write(out, first);
        write(out, stop);
        write_array(out, histogram.data() + first, stop - first);
        if (audit) {
            for (double& value : exact) value = -value;
            write_array(out, exact.data(), exact.size());
        }
    }
};
}

int main(int argc, char** argv) {
    if (argc != 9) {
        std::cerr << "usage: spectrum SIDE SIGMA D_MAX SEED FIRST COUNT MODE OUTPUT\n"
                     "MODE is full, diagonal, or audit\n";
        return 2;
    }
    const int side = std::stoi(argv[1]), max_d = std::stoi(argv[3]), seed = std::stoi(argv[4]);
    const int first = std::stoi(argv[5]), count = std::stoi(argv[6]);
    const double sigma = std::stod(argv[2]);
    const std::string mode = argv[7];
    if (side < 9 || side > field_side || side % 2 == 0 || max_d < 1 || max_d > side / 2 ||
        count < 1 || (mode != "full" && mode != "diagonal" && mode != "audit")) return 2;
    try {
        Patch patch(side, max_d, mode != "diagonal");
        std::ofstream out(argv[8], std::ios::binary);
        out.exceptions(std::ios::failbit | std::ios::badbit);
        const std::array<int32_t, 9> header = {1062196, side, max_d, seed, first, count,
                                               mode == "diagonal" ? 0 : mode == "full" ? 1 : 2,
                                               bins_per_decade, bin_count};
        write_array(out, header.data(), header.size());
        write(out, sigma);
        write(out, log_min);
        for (int j = first; j < first + count; ++j) {
            const auto start = std::chrono::steady_clock::now();
            patch.diagonalize(sigma, seed, j);
            const auto eigen_time = std::chrono::steady_clock::now() - start;
            patch.diagonal(out);
            if (mode != "diagonal") patch.spectral(out, mode == "audit");
            out.flush();
            const auto duration = std::chrono::steady_clock::now() - start;
            if (j == first || (j - first + 1) % 8 == 0 || j == first + count - 1)
                std::cout << side << ' ' << sigma << " sample " << j << ' '
                          << std::chrono::duration<double>(duration).count() << " s, eigh "
                          << std::chrono::duration<double>(eigen_time).count() << " s" << std::endl;
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
