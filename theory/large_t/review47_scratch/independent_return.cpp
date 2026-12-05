// L^k in the divided Hermite basis H_alpha/alpha!. Integer coefficients.
// Independent packing, action tables, and canonicalization for the square symmetries.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <unordered_map>

constexpr int stride = 33;
constexpr int site_count = stride * stride + 1;
constexpr int origin = 1 + 16 * (stride + 1);
constexpr int max_order = 14;
using Occupations = std::array<uint16_t, max_order>;
struct State {
    uint16_t x, y;
    Occupations sites{};
    bool operator==(const State& other) const {
        return x == other.x && y == other.y && sites == other.sites;
    }
};
struct Hash {
    size_t operator()(const State& state) const {
        uint64_t hash = state.x + 16384ULL * state.y;
        for (auto site : state.sites) {
            if (site == 0) break;
            hash ^= site + 0x9e3779b97f4a7c15ULL + (hash << 6) + (hash >> 2);
        }
        return hash;
    }
};
struct PairImages {
    uint32_t highest = 0;
    uint16_t operations = 0;
};
std::array<std::array<uint16_t, site_count>, 8> symmetry;
static PairImages cache[site_count * site_count];

const PairImages& best_pair(const State& state) {
    auto& p = cache[state.x * site_count + state.y];
    if (p.operations != 0) return p;
    for (int d = 0; d < 8; ++d) {
        uint32_t x = symmetry[d][state.x], y = symmetry[d][state.y];
        for (int swap = 0; swap < 2; ++swap) {
            uint32_t label = (swap ? y * site_count + x : x * site_count + y);
            if (label > p.highest) {
                p.highest = label;
                p.operations = 0;
            }
            if (label == p.highest) p.operations |= 1U << (2 * d + swap);
        }
    }
    return p;
}
struct Canonical {
    State state;
    int sign;
    int orbit;
};
Canonical canonicalize(const State& from, int count, bool odd) {
    const auto& p = best_pair(from);
    State target{uint16_t(p.highest / site_count), uint16_t(p.highest % site_count)};
    int same = 0, sign = 0;
    for (unsigned bits = p.operations; bits != 0; bits &= bits-1) {
        int op = __builtin_ctz(bits);
        Occupations image{};
        for (int i = 0; i < count; ++i) image[i] = symmetry[op/2][from.sites[i]];
        std::sort(image.begin(), image.begin() + count);
        int operation_sign = odd && (op % 2) ? -1 : 1;
        if (same == 0 || target.sites < image) {
            target.sites = image;
            same = 1;
            sign = operation_sign;
        } else if (target.sites == image) {
            ++same;
            if (sign != operation_sign) sign = 0;
        }
    }
    assert(same && 16 % same == 0);
    return {target, sign, 16 / same};
}
long occupation_factor(const State& s, int count) {
    long fact = 1;
    int repeated = 1;
    for (int i = 1; i < count; ++i) {
        repeated = s.sites[i-1] == s.sites[i] ? repeated+1 : 1;
        fact *= repeated;
    }
    return fact;
}
int main() {
    for (int site = 1; site < site_count; ++site) {
        int a = (site-1) % stride - 16, b = (site-1) / stride - 16;
        std::array<int, 8> x{a, -a, a, -a, b, -b, b, -b};
        std::array<int, 8> y{b, b, -b, -b, a, a, -a, -a};
        for (int d = 0; d < 8; ++d) symmetry[d][site] = origin + x[d] + stride*y[d];
    }
    using Vector = std::unordered_map<State, mpz_class, Hash>;
    Vector current;
    current[{origin, origin}] = 1;
    for (int level = 1; level <= max_order; ++level) {
        Vector next;
        next.reserve(4 * current.size());
        for (const auto& [state, coeff] : current) {
            int length = std::find(state.sites.begin(), state.sites.end(), 0) - state.sites.begin();
            int orbit = canonicalize(state, length, (level-1)%2).orbit;
            mpz_class contribution = coeff * orbit;
            auto emit = [&](const State& candidate, int size, int factor) {
                if (level%2 && candidate.x == candidate.y) return;
                auto result = canonicalize(candidate, size, level%2);
                if (result.sign == 0) return;
                int signed_factor = result.sign * factor;
                auto& dest = next[result.state];
                if (signed_factor > 0) mpz_addmul_ui(dest.get_mpz_t(), contribution.get_mpz_t(), signed_factor);
                else mpz_submul_ui(dest.get_mpz_t(), contribution.get_mpz_t(), -signed_factor);
            };
            for (int move : {-stride, -1, 1, stride}) {
                State ket = state, bra = state;
                ket.x += move;
                bra.y += move;
                emit(ket, length, -1000);
                emit(bra, length, 1000);
            }
            if (state.x == state.y) continue;
            for (int head = 0; head < 2; ++head) {
                int position = head ? state.y : state.x;
                int charge = head ? -2309 : 2309;
                State changed = state;
                auto end = changed.sites.begin() + length;
                auto first = std::lower_bound(changed.sites.begin(), end, position);
                auto last = std::upper_bound(first, end, position);
                int hits = last - first;
                std::move_backward(last, end, end+1);
                *last = position;
                emit(changed, length+1, charge * (hits+1));
                if (hits != 0) {
                    changed = state;
                    end = changed.sites.begin() + length;
                    last = changed.sites.begin() + (last-changed.sites.begin());
                    std::move(last, end, last-1);
                    changed.sites[length-1] = 0;
                    emit(changed, length-1, charge);
                }
            }
        }
        Vector().swap(current);
        mpz_class norm = 0;
        for (auto it = next.begin(); it != next.end(); ) {
            auto& [state, total] = *it;
            if (total == 0) {
                it = next.erase(it);
                continue;
            }
            int length = std::find(state.sites.begin(), state.sites.end(), 0) - state.sites.begin();
            int orbit = canonicalize(state, length, level%2).orbit;
            assert(mpz_divisible_ui_p(total.get_mpz_t(), orbit));
            mpz_divexact_ui(total.get_mpz_t(), total.get_mpz_t(), orbit);
            long fact = occupation_factor(state, length);
            assert(mpz_divisible_ui_p(total.get_mpz_t(), fact));
            mpz_class unscaled;
            mpz_divexact_ui(unscaled.get_mpz_t(), total.get_mpz_t(), fact);
            norm += total * unscaled * orbit;
            ++it;
        }
        std::cout << level << " " << next.size() << " " << norm << std::endl;
        current = std::move(next);
    }
}
