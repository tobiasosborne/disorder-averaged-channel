#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

constexpr int depth = 19;
constexpr int origin = depth + 1;
constexpr int side = 2 * origin + 1;
constexpr int dx[] = {1, -1, 0, 0};
constexpr int dy[] = {0, 0, 1, -1};
std::array<std::uint64_t, side> visited{};
std::array<std::uint64_t, depth + 1> counts{};

// Enumerate all absolute directions, including each of the four first headings.
// Occupation is represented by one bitset per row.
void count(int x, int y, int length) {
    ++counts[length];
    if (length == depth) return;
    for (int direction = 0; direction < 4; ++direction) {
        const int row = y + dy[direction];
        const int col = x + dx[direction];
        const std::uint64_t bit = std::uint64_t{1} << col;
        if (visited[row] & bit) continue;
        visited[row] |= bit;
        count(col, row, length + 1);
        visited[row] ^= bit;
    }
}

int main() {
    visited[origin] = std::uint64_t{1} << origin;
    count(origin, origin, 0);
    for (int n = 1; n <= depth; ++n) {
        assert(counts[n] % 4 == 0);
        std::cout << n << ' ' << counts[n] << ' ' << counts[n] / 4 << '\n';
    }
    assert(counts[8] == 5916 && counts[19] == 335116620);
}
