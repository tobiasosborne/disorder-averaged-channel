#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// Base-64 coordinate encoding, with the origin 31 sites from each boundary.
enum { SIDE = 64, ORIGIN = 31 * (1 + SIDE + SIDE * SIDE) };
static const int steps[] = {1, -1, SIDE, -SIDE, SIDE * SIDE, -SIDE * SIDE};
static unsigned char visited[SIDE * SIDE * SIDE];
static uint64_t counts[27];

static void count_cubic(int site, int depth, int max_depth) {
    ++counts[depth];
    if (depth == max_depth) return;
    for (int k = 0; k < 6; ++k) {
        const int next = site + steps[k];
        if (visited[next]) continue;
        visited[next] = 1;
        count_cubic(next, depth + 1, max_depth);
        visited[next] = 0;
    }
}

enum { AXIAL, HALF_LEADING, CUBE_LEADING, HALF_NEXT, CUBE_NEXT, DETOUR };
static uint64_t layers[6];

static void count_layers(int site, int depth, int dim, int d) {
    int radius = 0, distance = 0, nonzero = 0;
    int x = site % SIDE - 31;
    for (int i = 0, w = site; i < dim; ++i, w /= SIDE) {
        int component = abs(w % SIDE - 31);
        if (component > radius) radius = component;
        distance += component;
        nonzero += component > 0;
    }
    const int axial = radius == d && nonzero == 1;
    const int along_first = axial && x == d;
    if (depth == d) {
        layers[AXIAL] += along_first;
        layers[HALF_LEADING] += x >= d;
        layers[CUBE_LEADING] += radius >= d;
    }
    if (depth == d + 1) {
        layers[HALF_NEXT] += x >= d && !along_first && distance == depth;
        layers[CUBE_NEXT] += radius >= d && !axial && distance == depth;
    }
    if (depth == d + 2) {
        layers[DETOUR] += along_first;
        return;
    }
    for (int k = 0; k < 2 * dim; ++k) {
        int next = site + steps[k];
        if (visited[next]) continue;
        visited[next] = 1;
        count_layers(next, depth + 1, dim, d);
        visited[next] = 0;
    }
}

int main(int argc, char **argv) {
    int max_depth = argc > 1 ? atoi(argv[1]) : 14;
    assert(max_depth >= 1 && max_depth <= 26);
    visited[ORIGIN] = 1;
    visited[ORIGIN + 1] = 1;
    count_cubic(ORIGIN + 1, 1, max_depth);
    visited[ORIGIN + 1] = 0;
    puts("c_0 = 1");
    for (int n = 1; n <= max_depth; ++n)
        printf("c_%d = %" PRIu64 "\n", n, 6 * counts[n]);
    puts("D d axial half cube half-next cube-next detour");
    for (int dim = 1; dim <= 3; ++dim) {
        for (int d = 1; d <= 4; ++d) {
            for (int k = 0; k < 6; ++k) layers[k] = 0;
            count_layers(ORIGIN, 0, dim, d);
            assert(layers[AXIAL] == 1 && layers[HALF_LEADING] == 1);
            assert(layers[CUBE_LEADING] == (uint64_t)(2 * dim));
            int half = 1 + 2 * (dim - 1) * (d + 1);
            int cube = d == 1 ? 2 * dim + 4 * dim * (dim - 1) : 2 * dim * half;
            assert(layers[HALF_NEXT] == (uint64_t)half);
            assert(layers[CUBE_NEXT] == (uint64_t)cube);
            assert(layers[DETOUR] == (uint64_t)((dim - 1) * d * (d + 1)));
            printf("%d %d", dim, d);
            for (int k = 0; k < 6; ++k) printf(" %" PRIu64, layers[k]);
            putchar('\n');
        }
    }
}
