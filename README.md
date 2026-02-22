# Simple Python Telnet Honeypot

A basic, single-file Telnet honeypot written in Python. This project is for educational purposes to demonstrate how honeypots work and to observe automated scanning activity on the internet.

## How It Works

The `honeypot.py` script opens a TCP socket on port 23 (the standard Telnet port) and listens for incoming connections. When a connection is received, it:

1.  Presents a fake `Username:` prompt.
2.  Receives and logs the input.
3.  Presents a fake `Password:` prompt.
4.  Receives and logs the input.
5.  Prints a "Login incorrect" message and closes the connection.

All interactions, including the timestamp and the source IP address, are appended to `honeypot.log`.

## WARNING

**Do not run this on a network you do not own or have explicit permission to test on.** Running a honeypot can attract malicious traffic and may violate the terms of service of your ISP or cloud provider. Use this in a secure, isolated environment (like a dedicated VPS or a firewalled home lab) for educational purposes only.

## Usage

```bash
python3 honeypot.py
```

The script will start listening on `0.0.0.0:23`. You can then use a telnet client to connect to it from another machine to test it:

```bash
telnet [honeypot_ip]
```

Any interactions will be printed to the console and logged to `honeypot.log`.

## What You Can Learn

By leaving this running on a public IP address, you can:
-   See how quickly automated scanners find open ports.
-   Collect a list of common usernames and passwords used in brute-force attacks.
-   Identify the IP addresses of systems performing scans.

This provides a real, first-hand look at the automated threat landscape.
