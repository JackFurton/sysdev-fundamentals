# System design

Building blocks first, then written designs in [designs](designs/) using the
[template](designs/_template.md). Longer prompts with hints are in [prompts](prompts/).

## Framework (~45 min, timeboxed)

1. **Requirements (5 min).** Functional: what it does. Non-functional: scale,
   latency, availability, consistency, durability. Ask, don't assume.
2. **Estimates (5 min).** Users, QPS (average and peak), storage per year,
   bandwidth. Round aggressively.
3. **API (5 min).** The handful of calls that matter.
4. **Data model (5 min).** Entities, access patterns, then pick the store.
5. **High-level design (10 min).** Boxes and arrows for the main flows.
6. **Deep dives (10 min).** The two or three hardest parts, where the real trade-offs are.
7. **Bottlenecks and failure (5 min).** What breaks first at 10x, what happens
   when a node, a zone, or a dependency dies. How it's monitored and deployed.

For infrastructure-heavy systems, step 7 is where most of the substance is: operability, observability,
failure modes, and safe deployment.

## Building blocks checklist

### Scaling and traffic
- [ ] Vertical vs horizontal scaling; stateless services
- [ ] Load balancers (L4/L7), health checks, connection draining
- [ ] Caching: client, CDN, reverse proxy, application, DB. Cache-aside vs
      write-through vs write-back; invalidation; thundering herd
- [ ] Rate limiting and load shedding; backpressure
- [ ] Consistent hashing and why plain `hash % n` hurts on resize

### Data
- [ ] SQL vs NoSQL: access patterns decide, not hype
- [ ] Indexes: B-tree vs LSM-tree, and the read/write trade-off
- [ ] Replication: leader-follower, multi-leader, leaderless; replication lag
- [ ] Partitioning/sharding: by range, by hash; hot partitions
- [ ] Transactions, isolation levels, and what each anomaly looks like
- [ ] Blob/object storage vs block vs file
- [ ] Search indexes, time-series DBs, when each fits

### Distributed systems
- [ ] CAP and PACELC, honestly stated
- [ ] Consistency models: strong, linearizable, eventual, read-your-writes
- [ ] Consensus at a high level (Raft): leader election, log replication, quorums
- [ ] Idempotency keys, at-least-once vs exactly-once (and why "exactly once" is effectively-once)
- [ ] Clocks: why wall clocks lie; logical clocks; leases
- [ ] Message queues vs logs (SQS-style vs Kafka-style); ordering and partitions
- [ ] Sagas and the outbox pattern

### Reliability and operations
- [ ] SLIs, SLOs, error budgets
- [ ] Redundancy across hosts, zones, regions; blast radius and cells
- [ ] Timeouts, retries with backoff and jitter, circuit breakers
- [ ] Deployment: rolling, blue/green, canary, feature flags, automatic rollback
- [ ] Observability: metrics, logs, traces; RED and USE methods; alerting on symptoms
- [ ] Capacity planning and load testing
- [ ] Graceful degradation and static stability

## Object-oriented design

Some loops have a separate round for this: design the classes and interfaces
for one component, then code part of it. Practice in Python.

- [ ] Identify entities, responsibilities, and the public interface before any code
- [ ] Composition over inheritance; when an interface/ABC earns its place
- [ ] Prompts: LRU cache, parking lot, rate limiter class, job scheduler API,
      file system (dirs, files, `ls`, `mkdir`), elevator, in-memory key-value store with TTL

## Prompts to work through

General:
- [ ] URL shortener
- [ ] Rate limiter (distributed)
- [ ] Key-value store
- [ ] Distributed cache
- [ ] Notification service
- [ ] News feed
- [ ] Chat
- [ ] Web crawler

Infrastructure and systems flavoured:
- [ ] Log aggregation pipeline (ingest from 100k hosts, search, retention)
- [ ] Metrics and alerting system
- [ ] Distributed job scheduler (cron for a fleet)
- [ ] Deployment system that rolls out to a fleet safely
- [ ] Configuration management / service discovery
- [ ] Fleet health monitoring with automated remediation
- [ ] Object storage service
- [ ] DNS service
- [ ] Telemetry ingestion from intermittently connected edge devices
- [ ] [Package distribution over a relay chain](prompts/relay-chain-updates.md)

## Resources

- *Designing Data-Intensive Applications* (Kleppmann), the most important book here
- *System Design Interview* vol. 1 and 2 (Xu)
- The Amazon Builders' Library articles (timeouts, retries, static stability, shuffle sharding)
- Google SRE book, free online
- Papers: Dynamo, Bigtable, GFS, Spanner, Raft
