#pragma once

#include <algorithm>
#include <chrono>
#include <cstdio>
#include <vector>

// Stops the optimizer deleting work whose result is never used.
template <typename T>
inline void do_not_optimize(T const& value) {
    asm volatile("" : : "r,m"(value) : "memory");
}

// Runs fn `reps` times after one warm-up and prints the fastest run.
// The minimum filters out noise from interrupts and other processes.
template <typename Fn>
double bench(const char* name, Fn&& fn, int reps = 5) {
    fn();
    std::vector<double> ms;
    for (int i = 0; i < reps; ++i) {
        auto start = std::chrono::steady_clock::now();
        fn();
        auto end = std::chrono::steady_clock::now();
        ms.push_back(std::chrono::duration<double, std::milli>(end - start).count());
    }
    double best = *std::min_element(ms.begin(), ms.end());
    std::printf("%-24s %9.2f ms\n", name, best);
    return best;
}
