# Subnetting drills

By hand, no calculator. Check answers with `ipcalc` or Python's `ipaddress`
module after.

```bash
python3 -c "import ipaddress as i; n=i.ip_network('10.4.37.0/22', strict=False); print(n, n.netmask, n.broadcast_address, n.num_addresses)"
```

## Things to have memorized

- Powers of two up to 2^16
- /24 = 256, /16 = 65,536, /8 = 16,777,216 addresses
- Mask octets: 128, 192, 224, 240, 248, 252, 254, 255
- Cloud subnets usually reserve a handful of addresses (AWS reserves 5 per subnet)

## Drills

For each: network address, broadcast, usable host range, number of usable hosts.

1. `192.168.10.77/26`
2. `10.4.37.200/22`
3. `172.16.5.130/25`
4. `10.0.0.0/20` split into /24s: how many, and what's the 7th one?
5. Smallest prefix that holds 500 hosts
6. Do `10.1.2.0/23` and `10.1.3.128/25` overlap?
7. Summarize `10.0.4.0/24`, `10.0.5.0/24`, `10.0.6.0/24`, `10.0.7.0/24` into one route
8. A VPC is `10.20.0.0/16`. Carve out 3 AZs x (public /24, private /20, data /22)
   without overlaps, leaving room to grow.
9. Is `100.64.0.0/10` private? What is it for?
10. Which route wins for `10.1.2.3`: `10.0.0.0/8`, `10.1.0.0/16`, or `0.0.0.0/0`?

Write answers below. Make up new drills when these get easy.
