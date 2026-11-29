# Roadmap

Sized for a sustainable pace: about 4 to 6 hours a week, not a sprint. Two
tracks run in parallel the whole time.

**Track A, every week:** 2 to 3 DSA problems, done in a plain editor with a
timer, no autocomplete. Revisit failed ones per the schedule in
[dsa/problems/README.md](dsa/problems/README.md).

**Track B, one block at a time:** the systems topics below, in order. Each
block ends with a checkpoint that I do cold, out loud or on paper.

Dates are deliberately left out. Move on when the checkpoint passes.

## Phase 1: foundations (roughly months 1 to 3)

- [ ] **Programming fluency.** Do the first four exercises in
      [programming/exercises](programming/exercises/) by hand.
      Checkpoint: write the log parser from a blank file in under 25 minutes.
- [ ] **Computer fundamentals.** Work the [checklist](computer-fundamentals/).
      Checkpoint: explain what happens between `./a.out` and the first
      instruction running, and why a cache miss costs ~100x an L1 hit.
- [ ] **Linux fluency.** Commands and text processing sections of
      [linux](linux/). Checkpoint: the log-parsing lab with only shell tools.
- [ ] **DSA from scratch, part 1:** dynamic array, linked list, hash map,
      stack/queue in [dsa/from-scratch](dsa/from-scratch/).

## Phase 2: systems core (roughly months 4 to 7)

- [ ] **OS internals.** Processes, memory, filesystems. Build the
      [mini shell](os-internals/labs/minishell/).
      Checkpoint: explain fork/exec/wait and pipes, and why a zombie exists.
- [ ] **Linux troubleshooting.** Do every scenario in
      [linux/troubleshooting.md](linux/troubleshooting.md) without opening the answer.
      Checkpoint: talk through "the box is slow" for 10 minutes using the USE method.
- [ ] **Networking.** TCP, DNS, HTTP, TLS, subnetting drills, socket labs.
      Checkpoint: "what happens when you type a URL" for 15 minutes, down to
      packets, without hand-waving any layer.
- [ ] **What things cost.** Read Agner Fog's C++ optimization guide alongside the
      [cost labs](computer-fundamentals/labs/). Comes after DSA complexity is solid.
      Checkpoint: predict the speedup for 3 labs before running them, and be
      within 2x.
- [ ] **DSA from scratch, part 2:** min-heap, LRU cache, trie, graph traversals.

## Phase 3: design and integration (roughly months 8 to 12)

- [ ] **System design.** Building blocks first, then one written design every
      two weeks using the [template](system-design/designs/_template.md).
      Checkpoint: a 45-minute mock on a prompt I haven't written up.
- [ ] **Behavioral.** Draft stories in `private/` against the
      [competency list](behavioral/).
- [ ] **Mixed mocks.** One a week: a coding problem, a troubleshooting
      scenario, or a design prompt, picked at random.

## Ongoing

- [ ] Log every session in [LOG.md](LOG.md).
- [ ] Every month, re-do one old problem and one old checkpoint cold. If it
      fails, the topic goes back on the list.
