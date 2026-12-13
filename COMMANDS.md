# TCPdump Commands — From the Video

Every command shown in the Shield Spectrum TCPdump video, in the order it
appears. **Lab only: your machine, your traffic.** Live capture needs
`sudo`; reading a saved `.pcap` file does not.

## Setup & Lab

```bash
tcpdump --version          # check the version
which tcpdump              # check where it lives
sudo apt install tcpdump   # install if missing (already installed = it says so)
ip link                    # list your network interfaces
```

First capture — loopback only, ping traffic:

```bash
sudo tcpdump -i lo -n -c 2 host 127.0.0.1
ping -c 2 127.0.0.1
```

## Reading the Output

```bash
tcpdump -r pcaps/capture-basics.pcap -n          # read a saved capture
tcpdump -r pcaps/capture-basics.pcap -n -c 3     # first 3 packets only
tcpdump -r pcaps/capture-basics.pcap -n -v -c 2  # verbose: more detail
tcpdump -r lab.pcap -n -tttt                     # full date + time
tcpdump -r lab.pcap -n -X -c 1                   # hex + ASCII dump of 1 packet
```

Each line: time, source, destination, protocol, length.

## Filters

```bash
tcpdump -r pcaps/capture-basics.pcap -n 'host 8.8.8.8' -c 3
tcpdump -r pcaps/capture-basics.pcap -n 'udp port 53' -c 3
tcpdump -r pcaps/capture-basics.pcap -n 'tcp and port 80' -c 2
tcpdump -r pcaps/capture-basics.pcap -n 'icmp or udp port 53' -c 3
tcpdump -r pcaps/capture-basics.pcap -n 'not udp' -c 2
```

The filter is the question. `host`, `port`, protocol, `and` / `or` / `not`.

## The TCP Handshake

Start the lab server, capture the connection, request the page:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
sudo tcpdump -i lo -n -w lab.pcap port 8000
curl -s http://127.0.0.1:8000/ > /dev/null
```

Stop the capture with Ctrl+C, then find the handshake (SYN, SYN-ACK, ACK):

```bash
tcpdump -r lab.pcap -n | head -3
tcpdump -r lab.pcap -n | tail -2
tcpdump -r lab.pcap -n 'tcp[tcpflags] & tcp-syn != 0'
tcpdump -r pcaps/tcp-deep-dive.pcap -n 'tcp[tcpflags] & tcp-syn != 0'
```

## HTTP on the Wire

Print packet contents as readable text (`-A`):

```bash
tcpdump -r lab.pcap -n -A | grep -i 'GET'
tcpdump -r lab.pcap -n -A | grep -A 3 'HTTP'
```

No lock means anyone capturing can read the request and the answer.
That is why HTTPS exists.

## DNS

```bash
tcpdump -r pcaps/dns.pcap -n | head -4
tcpdump -r pcaps/dns.pcap -n | wc -l
tcpdump -r pcaps/dns.pcap -n 'udp port 53 and host 1.1.1.1'
```

Before the browser talks to any site, it asks DNS first. That question
is visible on the wire.

## Saving & Reading PCAPs

```bash
sudo tcpdump -i lo -n -w lab.pcap -c 4 icmp
ping -c 4 127.0.0.1
ls -l lab.pcap
tcpdump -r lab.pcap -n
tcpdump -r lab.pcap -n icmp
```

Save first, read second. A live capture is gone when the terminal
closes; the file stays.

## Defense — What a Defender Looks For

```bash
tcpdump -r pcaps/udp-icmp.pcap -n | head -6
tcpdump -r pcaps/udp-icmp.pcap -n icmp
```

Normal ping traffic is steady: request, reply, request, reply. A sweep
looks different — many requests, few replies, many targets. Know your
baseline, and what does not belong stands out.
