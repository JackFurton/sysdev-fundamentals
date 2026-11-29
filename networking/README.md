# Networking

Notes go here, one file per topic. Drills in [subnetting.md](subnetting.md)
and [troubleshooting.md](troubleshooting.md), hands-on in [labs](labs/).

## Checklist

### Models and the lower layers
- [ ] OSI vs TCP/IP model, and which layer each real protocol lives at
- [ ] Ethernet frames, MAC addresses, switches vs routers vs hubs
- [ ] ARP: how a host finds the MAC for an IP on its subnet; gratuitous ARP
- [ ] VLANs; MTU and fragmentation; jumbo frames

### IP and routing
- [ ] IPv4 header fields that matter (TTL, protocol, flags)
- [ ] CIDR and subnetting by hand (see drills)
- [ ] Private ranges (RFC 1918), loopback, link-local
- [ ] Routing tables, longest prefix match, default gateway
- [ ] NAT, SNAT/DNAT, port address translation
- [ ] BGP at a high level: ASes, why the internet holds together, route leaks
- [ ] IPv6 basics: address format, no NAT by default, NDP instead of ARP
- [ ] ICMP: ping, traceroute (TTL trick), "fragmentation needed"

### TCP and UDP
- [ ] Three-way handshake and four-way close, with flags and sequence numbers
- [ ] The TCP state machine; TIME_WAIT and why it exists; CLOSE_WAIT means an app bug
- [ ] Flow control (receive window) vs congestion control (cwnd, slow start, CUBIC, BBR)
- [ ] Retransmission, RTO, fast retransmit, Nagle and delayed ACKs
- [ ] When UDP is the right choice; QUIC builds reliability on top of it
- [ ] Ports, ephemeral port exhaustion, `SO_REUSEADDR`

### DNS
- [ ] Full resolution path: stub resolver, recursive resolver, root, TLD, authoritative
- [ ] Record types: A, AAAA, CNAME, MX, TXT, NS, SOA, PTR, SRV, CAA
- [ ] TTLs and caching at every layer; negative caching
- [ ] Why CNAME at the apex is a problem (and ALIAS/ANAME workarounds)
- [ ] DNS over UDP vs TCP; DNSSEC at a high level

### HTTP and TLS
- [ ] HTTP/1.1 request/response, methods, status code classes, key headers
- [ ] Keep-alive, HTTP/2 multiplexing and head-of-line blocking, HTTP/3 over QUIC
- [ ] Cookies, caching headers (`Cache-Control`, `ETag`), CORS at a high level
- [ ] TLS 1.3 handshake; certificates, chains, CAs; SNI; mTLS
- [ ] Symmetric vs asymmetric crypto and where each is used in TLS

### Infrastructure
- [ ] L4 vs L7 load balancing; health checks; algorithms (round robin, least conn, consistent hash)
- [ ] Reverse proxy vs forward proxy
- [ ] CDNs and anycast
- [ ] VPC concepts: subnets, route tables, internet/NAT gateways, security groups vs NACLs
      (stateful vs stateless), peering vs transit
- [ ] Firewalls, stateful inspection

### The big one
- [ ] "What happens when you type a URL and press enter": URL parse, DNS,
      ARP to gateway, TCP handshake, TLS, HTTP request, server side, response,
      render. Practice until it takes 15 minutes and every layer has real detail.

## Resources

- *Computer Networking: A Top-Down Approach* (Kurose, Ross)
- *High Performance Browser Networking* (Grigorik), free online
- Julia Evans's networking zines
