// Adapted from M17_moment_bounds/gram.cpp and ultimately the M09 augmented graph.
// Resolve the exact product Legendre Gram by spatial orbit.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <unordered_map>
#include <vector>

#include <gmpxx.h>

using Integer = mpz_class;
using Configuration = __uint128_t;
constexpr int site_bits = 9;
constexpr unsigned site_mask = (1 << site_bits) - 1;
constexpr int entry_bits = site_bits + 4;
constexpr unsigned entry_mask = (1 << entry_bits) - 1;

struct State {
    Configuration config;
    int x;
    int y;
    bool operator==(const State&) const = default;
};

struct Hash {
    size_t operator()(const State& s) const {
        uint64_t a = static_cast<uint64_t>(s.config);
        uint64_t b = static_cast<uint64_t>(s.config >> 64);
        a ^= b * 0x9e3779b97f4a7c15ULL;
        a ^= static_cast<uint64_t>((s.x+15)*31+s.y+15) * 0xbf58476d1ce4e5b9ULL;
        a = (a ^ (a >> 30)) * 0xbf58476d1ce4e5b9ULL;
        a = (a ^ (a >> 27)) * 0x94d049bb133111ebULL;
        return a ^ (a >> 31);
    }
};
using Layer = std::unordered_map<State, Integer, Hash>;
using Buckets = std::unordered_map<uint64_t, Integer>;

struct Lattice {
    std::array<std::array<unsigned, 31>, 31> ids{};
    std::vector<std::array<unsigned, 8>> images;

    explicit Lattice(int order) {
        for (int x = -order; x <= order; ++x) {
            for (int y = -order; y <= order; ++y) {
                if (std::abs(x)+std::abs(y) <= order) {
                    ids[x+15][y+15] = images.size();
                    images.emplace_back();
                }
            }
        }
        if (images.size() > 1+site_mask) throw std::runtime_error("site encoding overflow");
        for (int x = -order; x <= order; ++x) {
            for (int y = -order; y <= order; ++y) {
                if (std::abs(x)+std::abs(y) > order) continue;
                for (int i = 0; i < 8; ++i) {
                    auto [u,v] = image(x, y, i);
                    images[id(x,y)][i] = id(u,v);
                }
            }
        }
    }

    unsigned id(int x, int y) const { return ids[x+15][y+15]; }

    static std::pair<int,int> image(int x, int y, int i) {
        if (i & 4) std::swap(x,y);
        return {(i & 1) ? -x : x, (i & 2) ? -y : y};
    }

    Configuration transform(Configuration c, int i) const {
        std::array<unsigned, 9> entries;
        int n = 0;
        while (c) {
            const unsigned item = c & entry_mask;
            entries[n++] = (images[item & site_mask][i] << 4) | (item >> site_bits);
            c >>= entry_bits;
        }
        for (int j = 1; j < n; ++j) {
            const unsigned item = entries[j];
            int k = j;
            while (k && entries[k-1] > item) {
                entries[k] = entries[k-1];
                --k;
            }
            entries[k] = item;
        }
        Configuration result = 0;
        while (n) {
            const unsigned item = entries[--n];
            result = (result << entry_bits) | ((item >> 4) | ((item & 15) << site_bits));
        }
        return result;
    }

    State canonical(State s) const {
        const int x = std::max(std::abs(s.x), std::abs(s.y));
        const int y = std::min(std::abs(s.x), std::abs(s.y));
        Configuration best = ~static_cast<Configuration>(0);
        for (int i = 0; i < 8; ++i) {
            if (image(s.x, s.y, i) == std::pair{x,y}) {
                best = std::min(best, transform(s.config, i));
            }
        }
        return {best, x, y};
    }

    unsigned orbit(State s) const {
        unsigned stabilizer = 0;
        for (int i = 0; i < 8; ++i) {
            if (image(s.x, s.y, i) == std::pair{s.x,s.y} && transform(s.config, i) == s.config)
                ++stabilizer;
        }
        return 8 / stabilizer;
    }
};

struct LegendreStep {
    unsigned level;
    Configuration raised;
    Configuration lowered;
};

LegendreStep change(Configuration c, unsigned site) {
    Configuration prefix = 0;
    int shift = 0;
    while (c && (c & site_mask) < site) {
        prefix |= (c & entry_mask) << shift;
        c >>= entry_bits;
        shift += entry_bits;
    }
    const unsigned entry = c & entry_mask;
    if (c && (entry & site_mask) == site) {
        const unsigned level = entry >> site_bits;
        Configuration up = c + (1 << site_bits);
        Configuration down = level > 1 ? c - (1 << site_bits) : c >> entry_bits;
        return {level, prefix | (up << shift), prefix | (down << shift)};
    }
    Configuration up = (c << entry_bits) | (site | (1 << site_bits));
    return {0, prefix | (up << shift), 0};
}

uint64_t norm_denominator(Configuration c) {
    uint64_t den = 1;
    while (c) {
        den *= 2*((c & entry_mask) >> site_bits)+1;
        c >>= entry_bits;
    }
    return den;
}

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    const int w = std::stoi(argv[1]);
    const int order = std::stoi(argv[2]);
    if (order < 1 || order > 14 || w < 0 || w > 64) return 2;
    const Lattice lattice(order);
    uint64_t hop_scale = 1;
    for (int n = 0; n < order; ++n) hop_scale = std::lcm(hop_scale, uint64_t(2*n+1));
    hop_scale *= 2;
    const auto start = std::chrono::steady_clock::now();
    std::vector<Layer> layers(order+1);
    layers[0][{0,0,0}] = 1;
    // The integer at a representative is orbit size times its per-site coefficient.
    // Forward accumulation therefore needs no division when representatives collide.
    std::cout << "scale," << hop_scale << '\n';
    for (int k = 0; k <= order; ++k) {
        const auto& current = layers[k];
        std::vector<std::array<Buckets,49>> gram(k+1);
        for (const auto& [state, a] : current) {
            if (state.x > 6) continue;
            const uint64_t norm = norm_denominator(state.config) * lattice.orbit(state);
            for (int j = k%2; j <= k; j += 2) {
                if (const auto it = layers[j].find(state); it != layers[j].end()) {
                    gram[j][7*state.x + state.y][norm] += a * it->second;
                }
            }
        }
        for (int j = k%2; j <= k; j += 2) {
            for (int orbit = 0; orbit < 49; ++orbit) {
                for (const auto& [den,num] : gram[j][orbit])
                    std::cout << "moment," << j << ',' << k << ',' << orbit/7 << ',' << orbit%7 << ',' << den
                              << ',' << num << '\n';
            }
        }
        const auto elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now()-start);
        std::cout << "cost," << k << ',' << current.size() << ',' << elapsed.count() << '\n';
        if (k == order) break;
        auto& next = layers[k+1];
        next.reserve(current.size()*3);
        for (const auto& [s, a] : current) {
            const Integer hopping = a*hop_scale;
            for (auto [dx,dy] : {std::pair{1,0}, {-1,0}, {0,1}, {0,-1}}) {
                next[lattice.canonical({s.config,s.x+dx,s.y+dy})] += hopping;
            }
            if (w) {
                const auto [level, up, down] = change(s.config, lattice.id(s.x,s.y));
                const Integer common = a*(w*(hop_scale/2)/(2*level+1));
                next[lattice.canonical({up,s.x,s.y})] += common*(level+1);
                if (level) next[lattice.canonical({down,s.x,s.y})] += common*level;
            }
        }
    }
}
