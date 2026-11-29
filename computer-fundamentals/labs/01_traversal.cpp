// Prediction: column-major is several times slower once the matrix is far
// bigger than the L2 cache, because each step jumps a whole row ahead.

#include <cstdint>
#include <vector>

#include "bench.h"

constexpr int N = 4096;  // 4096 * 4096 * 4 bytes = 64 MB, well past L2

int main() {
    std::vector<int32_t> m(static_cast<size_t>(N) * N, 1);

    double rows = bench("row-major", [&] {
        int64_t sum = 0;
        for (int r = 0; r < N; ++r)
            for (int c = 0; c < N; ++c)
                sum += m[static_cast<size_t>(r) * N + c];
        do_not_optimize(sum);
    });

    double cols = bench("column-major", [&] {
        int64_t sum = 0;
        for (int c = 0; c < N; ++c)
            for (int r = 0; r < N; ++r)
                sum += m[static_cast<size_t>(r) * N + c];
        do_not_optimize(sum);
    });

    std::printf("column-major is %.1fx slower\n", cols / rows);
}

// Why: row-major walks memory sequentially, so every byte of each cache line
// gets used and the hardware prefetcher stays ahead. Column-major touches one
// int per line, then jumps 16 KB, so nearly every access misses and the
// prefetcher can't help much. Row-major also vectorizes.
