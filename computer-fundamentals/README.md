# Computer fundamentals

How the machine actually works, below the OS. Notes go in this folder, one file
per topic (`caches.md`, `number-representation.md`, ...).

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
- [ ] Cache lines, spatial and temporal locality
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

- [ ] Write a C program that sums a large 2D array row-major then column-major
      and time both. Explain the gap.
- [ ] `objdump -d` a tiny compiled function and annotate each instruction.
- [ ] Print the address of a global, a local, and a `malloc` result. Map them to
      the ELF/process layout.

## Resources

- *Computer Systems: A Programmer's Perspective* (Bryant, O'Hallaron), chapters 1 to 9
- *Code* (Petzold) for the gentle version
- Nand2Tetris, first half, if I want to build it bottom up
