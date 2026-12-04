#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>

// For each closed walk, mark a possible endpoint common to its two branches.
// The key records the multiset of (left visits, right visits) across sites.
constexpr int MAX_HOPS = 32;
constexpr int SIDE = 2 * MAX_HOPS + 1;
constexpr int SITES = SIDE * SIDE;
constexpr int KEY_WORDS = 8;
using Key = std::array<uint64_t, KEY_WORDS>;

struct KeyHash {
    size_t operator()(const Key& key) const {
        uint64_t hash = 0;
        for (auto word : key) {
            hash ^= word + 0x9e3779b97f4a7c15ULL + (hash << 6) + (hash >> 2);
        }
        return hash;
    }
};

struct Field {
    int word = 0;
    int shift = 0;
    uint64_t mask = 0;
};

class WalkCounter {
    using Counts = std::unordered_map<Key, uint64_t, KeyHash>;
    int hops;
    bool large_box;
    uint64_t leaves = 0;
    std::array<int, SITES> left{}, right{};
    std::array<int, MAX_HOPS + 1> path{}, radius{};
    std::array<std::array<Field, MAX_HOPS + 3>, MAX_HOPS + 3> fields{};
    std::array<Counts, MAX_HOPS / 2 + 1> zero{}, outside{};
    Key long_branch{};

    void change(Key& key, int a, int b, bool add) const {
        if (a == 0 && b == 0) {
            return;
        }
        const auto& field = fields[a][b];
        const uint64_t unit = uint64_t{1} << field.shift;
        key[field.word] += add ? unit : -unit;
    }

    void record(bool vertical) {
        ++leaves;
        Key key = long_branch;
        for (int j = 0; j <= hops / 2; ++j) {
            // Quarter-turns, reflection of the first vertical step, and branch exchange.
            const uint64_t multiplicity = 4 * (vertical ? 2 : 1) * (j == hops / 2 ? 1 : 2);
            if (!large_box && radius[j] == 0) {
                zero[j][key] += multiplicity;
            }
            if (radius[j] > (large_box ? 10 : 3)) {
                outside[j][key] += multiplicity;
            }
            if (j == hops / 2) {
                break;
            }
            const int old_site = path[j];
            const int new_site = path[j + 1];
            change(key, left[old_site], right[old_site], false);
            --right[old_site];
            change(key, left[old_site], right[old_site], true);
            change(key, left[new_site], right[new_site], false);
            ++left[new_site];
            change(key, left[new_site], right[new_site], true);
        }
        for (int j = 0; j < hops / 2; ++j) {
            ++right[path[j]];
            --left[path[j + 1]];
        }
    }

    void visit(int depth, int x, int y, bool escaped, bool vertical) {
        const int ax = std::abs(x);
        const int ay = std::abs(y);
        const int r = std::max(ax, ay);
        const int remaining = hops - depth;
        if (ax + ay > remaining) {
            return;
        }
        escaped = escaped || r > 10;
        if (large_box && !escaped && 22 - r + std::min(ax, ay) > remaining) {
            return;
        }
        const int site = (x + MAX_HOPS) * SIDE + y + MAX_HOPS;
        path[depth] = site;
        radius[depth] = r;
        change(long_branch, left[site], right[site], false);
        ++right[site];
        change(long_branch, left[site], right[site], true);
        if (depth == hops) {
            record(vertical);
        } else {
            visit(depth + 1, x + 1, y, escaped, vertical);
            visit(depth + 1, x - 1, y, escaped, vertical);
            visit(depth + 1, x, y + 1, escaped, true);
            if (vertical) {
                visit(depth + 1, x, y - 1, escaped, true);
            }
        }
        change(long_branch, left[site], right[site], false);
        --right[site];
        change(long_branch, left[site], right[site], true);
    }

    void write_counts(int box, const decltype(zero)& all) const {
        for (int j = 0; j <= hops / 2; ++j) {
            for (const auto& [key, count] : all[j]) {
                std::cout << hops << ',' << box << ',' << j << ',' << count;
                for (int a = 0; a <= hops / 4 + 1; ++a) {
                    for (int b = 0; b <= hops / 2 + 1; ++b) {
                        if (a + b == 0 || a + b > hops / 2 + 2) {
                            continue;
                        }
                        const auto& field = fields[a][b];
                        const auto multiplicity = (key[field.word] >> field.shift) & field.mask;
                        for (unsigned repeat = 0; repeat < multiplicity; ++repeat) {
                            std::cout << ',' << a << ',' << b;
                        }
                    }
                }
                std::cout << '\n';
            }
        }
    }

public:
    WalkCounter(int order, bool only_large_box) : hops(order), large_box(only_large_box) {
        int word = 0;
        int shift = 0;
        for (int a = 0; a <= hops / 4 + 1; ++a) {
            for (int b = 0; b <= hops / 2 + 1; ++b) {
                if (a + b == 0 || a + b > hops / 2 + 2) {
                    continue;
                }
                int bits = 1;
                while ((1 << bits) <= (hops + 2) / (a + b)) {
                    ++bits;
                }
                if (shift + bits > 64) {
                    ++word;
                    shift = 0;
                }
                if (word >= KEY_WORDS) {
                    std::abort();
                }
                fields[a][b] = {word, shift, (uint64_t{1} << bits) - 1};
                shift += bits;
            }
        }
    }

    void run() {
        const auto start = std::chrono::steady_clock::now();
        const int origin = MAX_HOPS * SIDE + MAX_HOPS;
        path[0] = origin;
        left[origin] = right[origin] = 1;
        change(long_branch, 1, 1, true);
        visit(1, 1, 0, false, false);
        if (!large_box) {
            write_counts(0, zero);
        }
        write_counts(large_box ? 10 : 3, outside);
        const double seconds = std::chrono::duration<double>(
            std::chrono::steady_clock::now() - start).count();
        std::cerr << hops << ',' << (large_box ? 10 : 0) << ',' << leaves << ',' << seconds << '\n';
    }
};

int main(int argc, char** argv) {
    const int maximum = argc > 1 ? std::atoi(argv[1]) : 16;
    const int maximum_large = argc > 2 ? std::atoi(argv[2]) : 28;
    const int minimum = argc > 3 ? std::atoi(argv[3]) : 2;
    const int minimum_large = argc > 4 ? std::atoi(argv[4]) : 22;
    if (maximum > MAX_HOPS || maximum_large > MAX_HOPS || minimum < 2 || minimum % 2
        || minimum_large < 22 || minimum_large % 2) {
        return 2;
    }
    std::ios::sync_with_stdio(false);
    std::cerr << "h,box_family,walk_representatives,wall_s\n";
    for (int h = minimum; h <= maximum; h += 2) {
        WalkCounter(h, false).run();
    }
    for (int h = minimum_large; h <= maximum_large; h += 2) {
        WalkCounter(h, true).run();
    }
}
