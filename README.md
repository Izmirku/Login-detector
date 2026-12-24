# Login Detector

A small Python program that reads an SSH log and finds possible brute-force attacks. It counts failed logins per IP and alerts if an IP logs in after too many failures.

It reads logs in this format:

```
Dec 24 09:02:14 myserver sshd[1010]: Failed password for anna from 192.0.2.10 port 50122 ssh2
Dec 24 09:02:21 myserver sshd[1010]: Accepted password for anna from 192.0.2.10 port 50122 ssh2
```

## How to run

```bash
cd login_detector
python3 detector.py
```

## Example output

```
ALERT ALERT this 198.51.100.23 may have guessed the password
Total failed logins: 16
Failures per IP: {'192.0.2.10': 1, '203.0.113.5': 8, '198.51.100.23': 6, '192.0.2.44': 1}
203.0.113.5 had 8 failed logins
198.51.100.23 had 6 failed logins
```

## How it works

1. It reads the log line by line.
2. For each failed password, it finds the IP and adds 1 to that IP's count in a dictionary.
3. For each accepted password, it checks how many times that IP has already failed. If that is at or above the limit (5), it prints an alert.
4. At the end, it shows the totals and lists every IP at or above the limit.

## Limitations

- An attacker can use many IPs and stay below the limit on each one.
- It ignores time, so 5 failures in 10 seconds count the same as 5 over a year.

## Note

The log data in this project is made up.
