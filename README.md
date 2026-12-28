# Login Detector

A Python tool that reads an SSH log and finds possible brute-force attacks. It flags IPs that fail to log in many times within a minute, and alerts if one of them then gets in.

## How to run

It needs Python 3 and no extra libraries.

```bash
cd login_detector
python3 detector.py sample_auth.log
```

Use your own log file's name in place of `sample_auth.log`.

## Example output

```
ALERT ALERT this 198.51.100.23 may have guessed the password
Total failed logins: 17
IP : 192.0.2.10 , Count 1
First failure : 2026-12-24 09:02:14
Last failure : 2026-12-24 09:02:14

IP : 203.0.113.5 , Count 8
First failure : 2026-12-24 09:31:02
Last failure : 2026-12-24 09:31:16

IP : 198.51.100.23 , Count 6
First failure : 2026-12-24 11:47:01
Last failure : 2026-12-24 11:47:21

IP : 192.0.2.44 , Count 1
First failure : 2026-12-24 12:20:48
Last failure : 2026-12-24 12:20:48

IP : 203.0.113.99 , Count 1
First failure : 2026-12-24 14:00:00
Last failure : 2026-12-24 14:00:00

203.0.113.5 had more or equal to 5 failures in a minute, TOTAL 8 failed logins
198.51.100.23 had more or equal to 5 failures in a minute, TOTAL 6 failed logins
```

- **ALERT:** an IP that attacked and then logged in
- **IP blocks:** every IP that failed, with its first and last failure
- **Last lines:** IPs with 5 or more failures within a minute

## How it works

1. It reads the log line by line and saves the time of every failed password, grouped by IP.
2. For each IP, it takes 5 failures in a row and compares the first with the last: 1st to 5th, then 2nd to 6th, and so on. If any group fits within 60 seconds, it counts as an attack.
3. If an IP that attacked earlier in the log then logs in with a password, it prints an alert.

## Design choices

- **The IP is read from the end of the line.** An attacker can choose the username but not what comes after it. An earlier version searched for the word `from`, so the username `from` could fool it.
- **A missing file stops the program.** Otherwise it would report 0 failed logins, which looks like good news when nothing was checked.
- **Any later login from an attacking IP raises the alert,** even days afterwards. A false alarm costs less than a missed break-in.

## Limitations

- An attacker can use many IPs and stay below the limit on each one.
- A slow attacker with fewer than 5 failures a minute isn't flagged.
- The log has no year, so a log that crosses New Year gives wrong time gaps.
- It only reads times written like `Dec 24 09:31:02`.

## Note

The log data in this project is made up.
