# Troubleshooting drills

Read the scenario, talk through it out loud (or write it below the scenario)
before opening the hints. What matters is the order of checks and the
reasoning, so narrate: what I'd look at, what each result would rule in or out.

Default approach:

1. Clarify scope: one host or many, since when, what changed.
2. USE method per resource (CPU, memory, disk, network): utilization,
   saturation, errors.
3. Form a hypothesis, test it with one command, repeat.

---

### 1. "Disk is full" but `df -h` shows 40% used

<details><summary>Hints</summary>

- `df -i`: out of inodes (lots of tiny files, often a session or cache dir).
- If `df` says full but `du` adds up to much less: deleted files still held
  open. `lsof +L1` or `lsof | grep deleted`; restart or truncate via
  `/proc/<pid>/fd/<n>`.
- Reserved blocks on ext4 for root.
</details>

### 2. Load average is 30 on an 8-core box, but CPU is mostly idle

<details><summary>Hints</summary>

- Linux load average counts D state (uninterruptible sleep), usually I/O.
- `vmstat 1`: high `wa`, high `b` column. `iostat -x 1`: `%util`, `await`.
- `ps -eo state,pid,cmd | grep '^D'` to find the stuck processes.
- NFS hangs are a classic cause.
</details>

### 3. A web app on this host is slow, nothing obvious in its logs

<details><summary>Hints</summary>

- Run the 60-second checklist: `uptime`, `dmesg | tail`, `vmstat 1`,
  `mpstat -P ALL 1`, `pidstat 1`, `iostat -xz 1`, `free -m`, `sar -n DEV 1`,
  `sar -n TCP,ETCP 1`, `top`.
- Is it the host or a dependency? `curl -w` timing breakdown against the app
  and its backends.
- Retransmits, a full connection pool, swap, a noisy neighbour, GC pauses.
</details>

### 4. Can't SSH to a server that was fine yesterday

<details><summary>Hints</summary>

- Work up the stack: does it resolve (`dig`), does it route (`ping`, `mtr`),
  is the port open (`nc -vz host 22`), does the handshake work (`ssh -vvv`).
- Server side if there's console access: `sshd` running, disk full (sshd can
  fail to write), firewall/security group change, `/etc/hosts.deny`,
  permissions on `~/.ssh` or `authorized_keys`, expired account.
</details>

### 5. A process was killed and nobody knows why

<details><summary>Hints</summary>

- `dmesg -T | grep -i -E 'killed process|oom'`, `journalctl -k`.
- cgroup memory limits (containers get OOM-killed inside their limit, not the host's).
- Check for a supervisor or cron that kills it, and `journalctl -u <unit>`.
</details>

### 6. DNS works with `dig` but the app says "host not found"

<details><summary>Hints</summary>

- `dig` talks to DNS directly; apps go through libc and `/etc/nsswitch.conf`.
- Check `getent hosts <name>`, `/etc/hosts`, search domains in `resolv.conf`.
- Containers often have their own `resolv.conf`.
- Some runtimes cache DNS (the JVM is famous for it).
</details>

### 7. Port 8080 "already in use" but the app isn't running

<details><summary>Hints</summary>

- `ss -tulpn | grep 8080` or `lsof -i :8080` to find the owner.
- Lingering child process, or a socket in TIME_WAIT (`SO_REUSEADDR`).
</details>

### 8. Cron job works when run by hand but not from cron

<details><summary>Hints</summary>

- Different environment: minimal `PATH`, no shell profile, different user, `cwd` is home.
- `%` is special in crontab lines.
- Output goes nowhere unless redirected; check mail or `journalctl -u cron`.
</details>

### 9. Memory "used" keeps growing, but nothing is getting OOM-killed

<details><summary>Hints</summary>

- Probably page cache. `free -m` "available" column is the one that matters.
- If RSS of one process grows forever, that's a leak: `pmap`, `smem`, `/proc/<pid>/status`.
</details>

### 10. Time on the fleet is drifting and TLS handshakes are failing

<details><summary>Hints</summary>

- `timedatectl`, `chronyc tracking`/`ntpq -p`.
- Certificates aren't valid yet or already expired from the host's point of view.
- Kerberos and distributed locks also break on skew.
</details>

### 11. A bare-metal server won't boot, the disk looks like it's dying, and there's no SSH

Go as low as possible. What can still reach the box when the OS can't?

<details><summary>Hints</summary>

- **Out-of-band management.** Most servers have a BMC (baseboard management
  controller): a small separate computer on the motherboard, usually an ARM
  SoC, with its own NIC and power. It runs whether the host OS is up or not.
  Vendor names: iDRAC (Dell), iLO (HPE), XClarity/IMM (Lenovo), generic IPMI.
  Modern API is Redfish.
- From the BMC: power cycle (`ipmitool chassis power cycle`), read hardware
  logs (`ipmitool sel list`), check sensors, and get a console with
  **serial-over-LAN** (`ipmitool sol activate`) or the remote KVM.
- **Serial console** is the lowest common denominator: kernel booted with
  `console=ttyS0,115200` talks to a UART that works on basically every OS.
  Cloud equivalents: EC2 serial console, GCP serial port, Azure serial console.
- Mount a rescue ISO through the BMC's **virtual media** and boot it.
- Without a rescue image: interrupt GRUB, boot single-user / `systemd.unit=rescue.target`,
  or `init=/bin/bash` as a last resort; land in the initramfs emergency shell.
- Then the disk itself: `dmesg` for I/O errors, `smartctl -a`, mount read-only,
  `fsck` only on an unmounted filesystem, `ddrescue` to image a failing disk
  before trying anything that writes. Check `mdadm --detail` or the RAID
  controller if it's mirrored.
- Cloud version: stop the instance, detach the boot volume, attach it to a
  rescue instance, fix or copy off, reattach.
- Fleet version: is this one box or many? Should it just be drained and
  replaced instead of repaired?
</details>

---

Add new scenarios below as I hit them for real (scrubbed of anything work-specific).
