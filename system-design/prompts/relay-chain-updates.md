# Package distribution over a relay chain

## Prompt

There's one source node (1) that publishes software packages, and three
remote sites (2, 3, 4). The network is a chain:

```
1 <-> 2 <-> 3 <-> 4
```

- Packages can only move downstream one hop at a time: 1 to 2, 2 to 3, 3 to 4.
  Site 4 never talks to 1 directly.
- Anything going back upstream (acks, status, alerts) also goes hop by hop:
  4 to 3 to 2 to 1.
- The sites need different packages. Each one subscribes to its own set of
  channels, which may or may not overlap. Site 2 still has to carry site 4's
  packages even if it doesn't install them.
- Links are slow and can be down for hours or days. Sites are remote, in a
  harsh environment (heat, dust, unreliable power), and hard to visit.

Design the update system. Then: what OS would you run on the sites, and why?

Write my answer in [../designs/](../designs/) with the template. Only open the
hints after a timed first attempt.

## Hints

<details><summary>Clarifying questions worth asking</summary>

- How big are packages and how fast are the links? Hours per package or seconds?
- How long can a link be down? Minutes, days?
- Does every site need every version, or only the latest?
- Are some updates urgent (security patches) and some not?
- Can a relay site be compromised? Do downstream sites trust it?
- What does "done" mean to the source: delivered, installed, or verified healthy?
</details>

<details><summary>Core idea: store and forward with custody</summary>

- Each hop is a durable queue. A node accepts a bundle, writes it to disk,
  acks the previous hop, and only then forwards. If the next link is down,
  it holds the bundle until the link comes back.
- This is delay/disruption-tolerant networking (DTN). The Bundle Protocol
  (RFC 9171) and its "custody transfer" idea are the reference.
- Relays keep a per-downstream outbox: site 2 stores bundles addressed to 3 or
  4 without installing them, and can drop its copy once 3 takes custody.
- Retries are hop by hop, not end to end, so one bad link doesn't force a full
  resend from the source.
</details>

<details><summary>Routing by subscription</summary>

- Each site advertises its subscribed channels upstream. A relay's forwarding
  set is the union of everything downstream of it (site 2 forwards for 3 and 4).
- Ship a signed manifest per channel: package names, versions, sizes, hashes.
  Nodes diff the manifest against what they have and pull only what's missing.
- Content addressing (name blobs by hash) makes dedup free when two sites
  share a package, and makes transfers idempotent.
</details>

<details><summary>Bandwidth and unreliable links</summary>

- Chunk large packages and make transfers resumable (byte ranges or chunk
  hashes), so a link drop doesn't restart from zero.
- Delta updates (binary diffs, or rsync-style rolling checksums) when the old
  version is already on site.
- Priority queues: security fixes jump ahead of routine updates.
- Compression; batch small items.
- Expiry: a superseded package that hasn't left the relay yet can be dropped.
</details>

<details><summary>Security: don't trust the relays</summary>

- Sign packages and manifests at the source. Every site verifies signatures
  itself, so a compromised relay can delay or drop updates but can't inject or
  modify them.
- Prevent rollback and freeze attacks: version numbers and expiry timestamps
  in signed metadata, so a relay can't replay an old vulnerable version or hide
  newer ones forever.
- The Update Framework (TUF) and Uptane (its automotive variant) solve exactly
  this "untrusted mirrors" problem; worth knowing by name.
- Key management: offline root key, rotation, revocation.
- Encrypt in transit per hop (mTLS) and, if sites shouldn't read each other's
  packages, end to end per destination.
</details>

<details><summary>The upstream path: acks and status</summary>

- Each site sends a status report: what's installed, health after install,
  disk, errors. Relays queue these upstream the same store-and-forward way.
- Aggregate at each relay to save bandwidth: site 2 can send one combined
  report for 2, 3, and 4.
- The source keeps a desired-state vs reported-state view per site and can
  show "last heard from site 4: 3 days ago".
- Distinguish acks for delivery (custody) from acks for install (outcome).
</details>

<details><summary>Failure modes</summary>

- Site 2 dies: 3 and 4 are cut off. A chain has a single point of failure at
  every hop. Mitigations: a backup link or path, a physical courier (sneakernet)
  fallback, or more capacity at 2.
- Disk full on a relay: bound the queue, evict by priority and expiry, alert upstream.
- Power loss mid-install: updates must be atomic (see OS choice) and resumable.
- Bad package: staged rollout. Install on one site, wait for healthy status,
  then release to the rest. Automatic rollback if the health check fails.
- Clock drift with no NTP for days: signed metadata expiry needs a tolerance,
  or a monotonic version counter instead of wall time.
</details>

<details><summary>OS choice for the sites</summary>

- Want: atomic updates, reliable rollback, reproducible builds, a small attack
  surface, survives power loss, and can be fully updated from an offline bundle.
- NixOS: declarative config, every build is reproducible, each change is a new
  generation you can boot back into, and `nix copy` can export a closure to a
  file for offline transfer. Strong fit for a disconnected fleet. Costs: steep
  learning curve and less familiar to accreditors.
- Image-based alternatives: Fedora CoreOS/Flatcar/Bottlerocket (A/B partitions,
  container workloads), Ubuntu Core, or a custom Yocto image for embedded hardware.
- Hardened RHEL/Rocky with a STIG baseline if compliance and vendor support matter more.
- Whatever the OS: read-only root, a hardware watchdog to reboot hangs, ECC
  memory, journaling filesystem, out-of-band management, and remote logs
  queued for upstream.
- Hardware: fanless/ruggedized, wide temperature range, sealed against dust,
  UPS or graceful shutdown on power loss.
</details>

<details><summary>Follow-ups to be ready for</summary>

- What if the topology becomes a tree or a mesh instead of a chain?
- How would you test this without real sites? (Simulate links with `tc netem`
  for delay, loss, and outages.)
- How do you push an emergency fix to site 4 fastest?
- How does an operator at site 3 know their updates are stuck at site 2?
</details>
