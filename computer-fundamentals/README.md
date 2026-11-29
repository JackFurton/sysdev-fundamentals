# Computer fundamentals

How the machine actually works, below the OS, and what each thing costs.
Notes go in this folder, one file per topic (`caches.md`,
`number-representation.md`, ...). Hands-on C++ labs are in [labs](labs/).

Big-O says how work grows. The second half of this page is about the constant
factor, which at real sizes is often 10x to 100x. The same instincts work a
layer up: a cache miss and a cross-region call are the same shape of problem.

## Checklist

### Number representation
- [ ] Binary, hex, octal conversions in my head for small values
- [ ] Two's complement: why it works, negating a number, overflow
- [ ] Bitwise ops: masks, shifts, set/clear/test a bit, `x & (x - 1)`
- [ ] Floating point: sign, exponent, mantissa; why `0.1 + 0.2 != 0.3`
- [ ] Endianness, and where it shows up (network byte order, file formats)
- [ ] Characters: ASCII, Unicode code points, UTF-8 encoding

### CPU and execution
- [ ] Fetch, decode, execute; registers; program counter
- [ ] Pipelining, branch prediction, and why mispredicts hurt
- [ ] Multi-core vs hyperthreading
- [ ] Instruction sets at a glance: x86-64 vs ARM64
- [ ] Privilege rings / exception levels and why user code can't touch hardware

### Memory hierarchy
- [ ] Registers, L1/L2/L3, RAM, SSD, disk: rough latency of each
- [ ] Cache lines (64 bytes on most x86, 128 on Apple Silicon); spatial and temporal locality
- [ ] Prefetching, and why it rewards predictable access
- [ ] Why iterating a 2D array row-major vs column-major differs in speed
- [ ] Cache coherence (MESI at a high level) and false sharing
- [ ] NUMA and why it matters on big servers

### From source to process
- [ ] Compile, assemble, link; static vs dynamic linking
- [ ] ELF layout: text, data, bss, heap, stack
- [ ] What the loader does, what `ld.so` is, what `ldd` shows
- [ ] Calling conventions and stack frames

### Storage and I/O
- [ ] HDD vs SSD behaviour; IOPS vs throughput vs latency
- [ ] Interrupts vs polling; DMA
- [ ] RAID 0/1/5/10 trade-offs

### What things cost
- [ ] Array of structs vs struct of arrays
- [ ] Pointer chasing (linked lists, trees, `std::map`) vs contiguous memory (`std::vector`)
- [ ] Branchless code; why sorting the input can speed up a loop
- [ ] Dependency chains vs independent operations (instruction-level parallelism)
- [ ] Aliasing and why the compiler can't always keep values in registers
- [ ] Inlining, virtual call cost, devirtualization
- [ ] Heap allocation cost and why allocators and object pools exist
- [ ] SIMD: what it is, how to tell if a loop vectorized
- [ ] Measuring: warm-up, repetitions, preventing dead-code elimination,
      reporting the minimum or median, not one run
- [ ] Profilers: `perf` on Linux, Instruments on macOS

### Back up a layer
Write a note for each: where does the same idea show up in distributed systems?
- [ ] Locality: batching requests, colocating compute with data, replicas near users
- [ ] Prefetching: readahead, CDN warming, speculative loads
- [ ] False sharing: hot partitions and contended locks across a fleet
- [ ] Dependency chains: serial round trips vs fan-out in parallel
- [ ] Measure first: tracing tells you where latency goes, intuition doesn't

## Numbers to know

Approximate, for reasoning, not trivia.

| Operation | Time |
|-----------|------|
| L1 cache hit | ~1 ns |
| Branch mispredict | ~3 ns |
| L2 cache hit | ~4 ns |
| Main memory access | ~100 ns |
| Read 1 MB sequentially from RAM | ~10 us |
| SSD random read | ~16 to 100 us |
| Round trip within a datacenter | ~500 us |
| Read 1 MB sequentially from SSD | ~50 us to 1 ms |
| Disk seek | ~2 to 10 ms |
| Round trip US east to west | ~60 to 70 ms |

## Labs

The C++ cost labs are in [labs](labs/). Smaller ones:

- [ ] `objdump -d` a tiny compiled function and annotate each instruction.
- [ ] Print the address of a global, a local, and a `malloc` result. Map them to
      the ELF/process layout.

## Resources

- Agner Fog, *Optimizing software in C++*
  (https://www.agner.org/optimize/optimizing_cpp.pdf). Not really about C++:
  it's about what matters in a modern CPU and how to measure it. Only the first
  manual in the series; the rest go deep into microarchitecture and assembly.
  Read with a compiler open, in this order, each ending with a lab:
  - [ ] Finding the biggest time consumers
  - [ ] Choosing the optimal algorithm (ties back to [dsa](../dsa/))
  - [ ] Efficiency of different C++ constructs
  - [ ] Optimizations in the compiler
  - [ ] Optimizing memory access (the most transferable one, read twice)
  - [ ] Multithreading
  - [ ] Out of order execution
  - [ ] Vectorization
  - [ ] Testing speed
- *Computer Systems: A Programmer's Perspective* (Bryant, O'Hallaron), chapters 1 to 9
- *Code* (Petzold) for the gentle version
- Nand2Tetris, first half, if I want to build it bottom up
