# Networking labs

## Packet watching
- [ ] `sudo tcpdump -i any -nn port 80` while running `curl http://example.com`.
      Label SYN, SYN-ACK, ACK, request, response, FIN sequence.
- [ ] `dig +trace example.com` and explain each hop.
- [ ] `curl -w '%{time_namelookup} %{time_connect} %{time_appconnect} %{time_starttransfer} %{time_total}\n' -o /dev/null -s https://example.com`
      and say what each number measures.
- [ ] `openssl s_client -connect example.com:443 -servername example.com` and
      read the certificate chain.
- [ ] `traceroute` and `mtr` to a far-away host; explain the asterisks.

## Socket programming (Python stdlib `socket` only)
- [ ] `echo_server.py`: TCP echo server, one client at a time. Test with `nc localhost 9000`.
- [ ] Make it handle many clients with threads.
- [ ] Make it handle many clients with `selectors` (no threads). Compare.
- [ ] `port_scan.py`: try to connect to ports 1 to 1024 on localhost with a
      short timeout and report which are open. Then make it concurrent.
- [ ] Minimal HTTP/1.1 server that serves files from a directory and returns
      proper 200/404 with `Content-Length`. Hit it with `curl -v`.
- [ ] UDP: send a datagram, then try to make it "reliable" with acks and retries.
      Notice how much of TCP I just reinvented.
