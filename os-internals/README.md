# OS internals

The "why" behind the Linux commands. Notes go here, one file per topic.

## Checklist

### Processes and threads
- [ ] Process vs thread: what's shared (address space, fds) and what isn't (stack, registers)
- [ ] `fork`, `exec`, `wait`, `exit`; copy-on-write
- [ ] Zombies and orphans; what PID 1 does about them
- [ ] Process states and transitions
- [ ] The PCB / `task_struct`: what the kernel tracks per process
- [ ] User vs kernel threads; green threads and goroutines

### Scheduling
- [ ] Context switch: what's saved, why it costs
- [ ] Preemptive vs cooperative; time slices
- [ ] CFS and its successor EEVDF at a high level (vruntime, fairness)
- [ ] Nice values, real-time classes, CPU affinity
- [ ] Priority inversion

### Memory
- [ ] Virtual memory: why every process thinks it owns the address space
- [ ] Pages, page tables, multi-level page tables, the TLB
- [ ] Page faults: minor vs major
- [ ] Stack vs heap; how `malloc` gets memory (`brk`, `mmap`)
- [ ] `mmap` for files vs anonymous memory
- [ ] Swap, overcommit, the OOM killer and `oom_score`
- [ ] Page cache and why "free" memory is wasted memory
- [ ] RSS vs VSZ vs PSS

### System calls and the kernel boundary
- [ ] User mode vs kernel mode; what a syscall actually does (trap, mode switch)
- [ ] Interrupts, exceptions, and signals as the user-space analogue
- [ ] vDSO and why `gettimeofday` is cheap
- [ ] Kernel modules; monolithic vs microkernel

### Files and I/O
- [ ] File descriptors, the open file table, inodes: three layers
- [ ] What `dup2` does and how shells use it for redirection
- [ ] VFS: one API over ext4, procfs, sockets, pipes
- [ ] Buffered vs direct I/O; `fsync` and durability
- [ ] Blocking, non-blocking, `select`/`poll`/`epoll`, io_uring at a high level
- [ ] Journaling filesystems and what a crash does mid-write

### Concurrency
- [ ] Race conditions and critical sections
- [ ] Mutex, spinlock, semaphore, condition variable, read-write lock: when each
- [ ] Atomics and compare-and-swap
- [ ] Deadlock: four conditions, prevention, detection
- [ ] Producer/consumer with a bounded buffer

### IPC
- [ ] Pipes and FIFOs, Unix domain sockets, shared memory, message queues, signals
- [ ] Which one to pick and why

### Containers and virtualization
- [ ] Namespaces (pid, net, mnt, uts, ipc, user) and cgroups (v2)
- [ ] What a container image is (layers, overlayfs)
- [ ] Hypervisors type 1 vs type 2; hardware virtualization; what Nitro-style
      offload cards change

## Labs

- [ ] [Mini shell in C](labs/minishell/): fork/exec/wait, redirection, pipes
- [ ] Write a program that forks 5 children and deliberately leaves zombies;
      see them in `ps`, then reap them
- [ ] Two threads incrementing a shared counter a million times without a
      lock; show the lost updates; fix with a mutex, then with an atomic
- [ ] Use `mmap` to read a file and compare speed to `read()` in a loop
- [ ] Build a container by hand: `unshare --pid --fork --mount-proc`, then a
      cgroup memory limit, then `chroot` into a minimal rootfs

## Resources

- *Operating Systems: Three Easy Pieces* (free online), the main text
- *The Linux Programming Interface* (Kerrisk) as reference
- MIT 6.S081 / xv6 if I want to go deep
