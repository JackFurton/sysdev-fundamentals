# Cost labs

C++, built with optimizations on. `make perf LAB=01_traversal` builds and runs
one lab. [bench.h](bench.h) has a small timing helper; everything else is mine
to write.

For each lab: write down a prediction (how much faster, and why) before
running it, then explain the gap or the surprise in a comment at the bottom
of the file. Try `-O0` vs `-O2` vs `-O3 -march=native` too
(`make perf LAB=... OPT="-O0"`).

- [x] **01_traversal**: row-major vs column-major sum of a 2D array (worked example)
- [ ] **02_list_vs_vector**: sum 10M ints from `std::vector` vs `std::list`.
      Then shuffle the list nodes' allocation order and run again.
- [ ] **03_branch_prediction**: sum elements above a threshold in random data,
      then the same data sorted. Then write a branchless version.
- [ ] **04_aos_vs_soa**: particles as `struct {x, y, z, mass}` array vs four
      separate arrays; update only `x`.
- [ ] **05_false_sharing**: two threads each increment their own counter a
      billion times. Counters adjacent vs padded to a cache line
      (`alignas(std::hardware_destructive_interference_size)` or 128).
- [ ] **06_dependency_chain**: sum an array with one accumulator vs four
      independent accumulators.
- [ ] **07_containers**: 1M lookups in `std::map` vs `std::unordered_map` vs
      a sorted `std::vector` with `std::lower_bound`, at 100, 10k, and 1M elements.
- [ ] **08_virtual_calls**: call a tiny function 100M times directly, through a
      virtual call, and through `std::function`.
- [ ] **09_allocation**: allocate and free 10M small objects with `new` vs a
      simple pool.
- [ ] **10_vectorize**: a loop that auto-vectorizes and one that doesn't.
      Prove it with `-Rpass=loop-vectorize` (clang) or
      `-fopt-info-vec` (gcc).

Cache sizes on this machine: `sysctl hw.l1dcachesize hw.l2cachesize hw.cachelinesize`
on macOS, `lscpu` on Linux.
