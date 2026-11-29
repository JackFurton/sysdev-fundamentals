# Linux

Fluency first, then troubleshooting. Scenario drills are in
[troubleshooting.md](troubleshooting.md); hands-on work is in [labs](labs/).

## Checklist

### Filesystem and permissions
- [ ] FHS: what lives in `/etc`, `/var`, `/proc`, `/sys`, `/dev`, `/run`, `/tmp`
- [ ] rwx on files vs directories; octal modes; umask
- [ ] setuid, setgid, sticky bit, and a real use of each
- [ ] Hard links vs symlinks, and what an inode holds (and doesn't)
- [ ] ACLs (`getfacl`/`setfacl`) and when they beat plain modes
- [ ] `find` by name, size, mtime, perms; `-exec` vs `xargs`

### Processes and services
- [ ] `ps`, `top`/`htop`, `pgrep`, `pstree`; reading process states (R, S, D, Z, T)
- [ ] Signals: SIGTERM vs SIGKILL vs SIGHUP vs SIGINT; `kill`, `trap`
- [ ] Foreground/background jobs, `nohup`, `disown`
- [ ] systemd: units, `systemctl`, writing a service file, timers vs cron
- [ ] `journalctl` filtering by unit, time, priority, boot
- [ ] cgroups and namespaces at a high level (what containers are made of)

### Text processing
- [ ] `grep -E`, `-v`, `-o`, `-c`, `-r`; basic regex
- [ ] `awk` fields, conditions, associative arrays, `END` blocks
- [ ] `sed` substitute, delete, in-place edit
- [ ] `sort`, `uniq -c`, `cut`, `tr`, `wc`, `head`/`tail -f`, `paste`, `join`
- [ ] Pipes, redirection, `2>&1`, process substitution, here-docs

### Shell scripting
- [ ] `set -euo pipefail` and what each flag protects against
- [ ] Quoting rules; why `"$var"` matters
- [ ] Loops, conditionals, `case`, functions, exit codes
- [ ] `getopts` argument parsing

### Networking tools
- [ ] `ip addr`, `ip route`, `ip link`
- [ ] `ss -tulpn` (and what `netstat` used to do)
- [ ] `dig`, `nslookup`, `/etc/resolv.conf`, `/etc/hosts`, `/etc/nsswitch.conf`
- [ ] `curl -v`, `nc`, `traceroute`/`mtr`, `ping`
- [ ] `tcpdump` with filters; reading a three-way handshake
- [ ] `iptables`/`nftables` basics

### Performance and debugging
- [ ] Load average: what it counts on Linux (includes D state)
- [ ] `vmstat`, `iostat -x`, `mpstat`, `sar`, `free -m`
- [ ] `strace` a process; `ltrace`; `lsof` by PID, port, deleted files
- [ ] `perf top`/`perf record` basics
- [ ] `dmesg` and the OOM killer's log lines
- [ ] Brendan Gregg's USE method and the 60-second checklist

### Storage
- [ ] `df -h` vs `df -i`; `du`; why they can disagree
- [ ] Partitions, `lsblk`, `blkid`, `mount`, `/etc/fstab`
- [ ] LVM: PV, VG, LV; growing a volume
- [ ] ext4 vs xfs at a high level

### Boot and packages
- [ ] Boot sequence: firmware, bootloader, kernel, initramfs, PID 1, targets
- [ ] `apt`/`dnf`, where packages put files, `rpm -qf`/`dpkg -S`
- [ ] Rescue paths: GRUB edit, rescue/emergency targets, initramfs shell, `init=/bin/bash`
- [ ] Serial console (`console=ttyS0`) and why it works when nothing else does
- [ ] Out-of-band management: BMC, IPMI (`ipmitool`), Redfish, serial-over-LAN, virtual media

### Fleet OS choices
- [ ] Immutable/atomic OSes and why fleets like them: NixOS, Fedora CoreOS,
      Flatcar, Bottlerocket, Ubuntu Core
- [ ] A/B partition updates and automatic rollback
- [ ] Hardened general-purpose distros (RHEL/Rocky with STIG/CIS baselines)
- [ ] Embedded builds (Yocto/Buildroot) vs a general-purpose distro
- [ ] Nix basics: the store, derivations, generations, `nix copy` for offline transfer

## Resources

- *How Linux Works* (Ward)
- Brendan Gregg, "Linux Performance Analysis in 60,000 Milliseconds"
- `man` pages, honestly. `man 7 signal`, `man 5 proc`, `man 7 inode`.
