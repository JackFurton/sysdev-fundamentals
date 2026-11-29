# Network troubleshooting drills

Same rules as [the Linux drills](../linux/troubleshooting.md): talk it through
before opening the hints.

The broad prompt ("how would you debug a VPC?") is really asking for a
method. Mine should sound like: scope it, then walk the packet's path from
source to destination and back, checking each hop's config and then its
evidence (logs, counters), and say what each result rules out.

Packet path checklist, in order:

1. Source host: interface up, IP, route table, local firewall, DNS resolution.
2. Source subnet: route table entry for the destination.
3. Filters leaving: security group/firewall rule egress, network ACL outbound.
4. The hop: internet gateway, NAT gateway, peering, transit gateway, VPN,
   interconnect. Each has its own routing and limits.
5. Filters arriving: network ACL inbound, security group/firewall ingress.
6. Destination host: listening on the right interface and port, local firewall.
7. The return path, which is where stateless filters and asymmetric routing bite.

Evidence: VPC flow logs (look for REJECT and which direction), AWS Reachability
Analyzer / GCP Connectivity Tests, `tcpdump` on both ends, load balancer
access logs and target health.

---

### 1. A new instance in a private subnet can't reach the internet

<details><summary>Hints</summary>

- Private subnet needs a route `0.0.0.0/0` to a NAT gateway, and the NAT
  gateway must sit in a public subnet whose route goes to the internet gateway.
- Can it resolve names at all? Try `curl` by IP vs by name to split DNS from routing.
- Egress rules on the security group; outbound and inbound (ephemeral ports
  1024 to 65535) on the NACL.
- GCP: no external IP means Cloud NAT is required; check firewall egress rules
  and that the route to the default internet gateway hasn't been deleted.
</details>

### 2. Two peered VPCs can't talk to each other

<details><summary>Hints</summary>

- Both sides need routes to the other's CIDR, not just the peering link.
- Overlapping CIDRs can't peer at all.
- Peering isn't transitive: A-B and B-C doesn't give A-C. That's what a
  transit gateway or hub-and-spoke is for.
- Security groups on each side must allow the other side's CIDR (or SG
  reference, where supported).
- Private DNS resolution across the peering may need to be turned on separately.
</details>

### 3. Connections time out from one subnet but work from another

<details><summary>Hints</summary>

- Timeout (dropped) vs connection refused (reached the host, nothing
  listening) is the first split.
- Diff the two subnets: route tables and NACLs are per subnet.
- NACLs are stateless: return traffic on ephemeral ports needs its own rule.
- Flow logs on the destination ENI: is the packet arriving at all?
</details>

### 4. A service behind a load balancer returns 502/504 intermittently

<details><summary>Hints</summary>

- 502: the LB got a bad response or the connection was reset. 504: the
  target didn't answer in time.
- Target health checks flapping? Health check path, port, and timeout.
- Keep-alive mismatch: if the backend's idle timeout is shorter than the
  LB's, the LB reuses a connection the backend just closed.
- Some targets in an AZ with a broken route or full disk.
</details>

### 5. On-prem can reach the cloud over VPN, but not the other way

<details><summary>Hints</summary>

- Asymmetric routing: the cloud side's route table may not send on-prem
  CIDRs back over the VPN (route propagation off).
- On-prem firewall allowing only outbound-initiated flows.
- BGP: are the routes being advertised in both directions?
- MTU over the tunnel: small packets work and large ones hang. Check MSS clamping.
</details>
