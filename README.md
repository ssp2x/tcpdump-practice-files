# TCPdump Practice Files — Shield Spectrum

Practice files for the Shield Spectrum video: **Your Traffic Is Not Private — Watch TCPdump Read It (Your Lab Only)**

Video: <add your YouTube video link>

> **Lab only.** Everything here is for your own machine and your own traffic.
> Never capture traffic on a network you do not own or do not have written
> permission to test. Capturing other people's traffic without permission is
> illegal in most countries.

## Setup

Check if tcpdump is installed:

```bash
tcpdump --version
which tcpdump
```

If it is missing, install it (Kali / Debian / Ubuntu):

```bash
sudo apt install tcpdump
```

If tcpdump is already installed, the command simply says so — that is fine.

See your network interfaces:

```bash
ip link
```

In this lab everything runs on the loopback interface (`lo`, address
`127.0.0.1`) — your own machine talking to itself. Nothing leaves your
computer.

## What's in this repo

| Path | What it is |
|---|---|
| `COMMANDS.md` | Every command shown in the video, in order |
| `lab/index.html` | The tiny lab web page served in the video |
| `lab/login_server.py` | Loopback-only demo login server (never logs or stores the password) |
| `pcaps/capture-basics.pcap` | Saved capture used for reading output + filters |
| `pcaps/dns.pcap` | Saved capture used for the DNS section |
| `pcaps/tcp-deep-dive.pcap` | Saved capture used for the TCP handshake section |
| `pcaps/udp-icmp.pcap` | Saved capture used for ping / ICMP + defense |

## How to use

1. **Read a saved capture** (no root needed):

   ```bash
   tcpdump -r pcaps/capture-basics.pcap -n
   ```

2. **Run the lab web server** (loopback only, port 8000):

   ```bash
   cd lab
   python3 -m http.server 8000 --bind 127.0.0.1
   ```

   In a second terminal, capture while you request the page:

   ```bash
   sudo tcpdump -i lo -n port 8000
   curl -s http://127.0.0.1:8000/
   ```

3. **Demo login server** (the hook): start it, capture, then send a demo
   login with curl and read it back in plain text — then notice why
   encryption matters.

   ```bash
   cd lab
   python3 login_server.py
   ```

   Use a made-up demo username and password only. Never type a real
   password into a lab.

4. **Save and read your own capture:**

   ```bash
   sudo tcpdump -i lo -n -w lab.pcap -c 4 icmp
   ping -c 4 127.0.0.1
   tcpdump -r lab.pcap -n
   ```

Full command list with explanations: see `COMMANDS.md`.

## The defense lesson

Anything sent without encryption can be read by anyone capturing the
traffic. Use HTTPS everywhere, never log in over plain HTTP, and learn to
read your own traffic so you can spot what does not belong.

## Links

- Cyberlium — Ethical Hacking App (free): https://play.google.com/store/apps/details?id=com.cyberlium.app
- Wireshark practice files: https://github.com/ssp2x/wireshark-practice-files
