#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>

constexpr int max_depth = 20;
constexpr int side = 2 * max_depth + 3;
constexpr std::array radii{0, 3, 10};
std::array<bool, side * side> visited{};
std::array<std::array<std::uint64_t, 4>, max_depth + 1> counts{};

void walk(int x, int y, int site, int depth, int limit) {
    auto& row = counts[depth];
    ++row[0];
    const int radius = std::max(std::abs(x), std::abs(y));
    for (unsigned i = 0; i < radii.size(); ++i) {
        row[i + 1] += radius > radii[i];
    }
    if (depth == limit) return;
    visited[site] = true;
    if (!visited[site + 1]) walk(x + 1, y, site + 1, depth + 1, limit);
    if (!visited[site - 1]) walk(x - 1, y, site - 1, depth + 1, limit);
    if (!visited[site + side]) walk(x, y + 1, site + side, depth + 1, limit);
    if (!visited[site - side]) walk(x, y - 1, site - side, depth + 1, limit);
    visited[site] = false;
}

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    const int limit = std::atoi(argv[1]);
    if (limit < 1 || limit > max_depth) return 1;
    const auto start = std::chrono::steady_clock::now();
    const int origin = side * side / 2;
    visited[origin] = true;
    walk(1, 0, origin + 1, 1, limit);
    std::cout << "n,total,R0,R3,R10\n0,1,0,0,0\n";
    for (int n = 1; n <= limit; ++n) {
        std::cout << n;
        for (auto count : counts[n]) std::cout << ',' << 4 * count;
        std::cout << '\n';
    }
    const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
    std::cerr << "SAW depth " << limit << " took " << elapsed.count() << " s\n";
}
