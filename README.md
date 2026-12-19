Log Analyzer

A Python login script that records every login attempt and flags suspicious IP addresses.

## What it does
- Asks for a username, password, and IP address
- Checks the login against a stored username and password
- Logs each attempt as SUCCESS or FAILED in `attempts.log`
- Flags and blocks an IP address after 3 failed attempts

## How to run it
1. Install Python 3
2. Download `login.py`
3. Run `python login.py` in your terminal

## What I learned
- Reading and writing files in Python
- Using dictionaries to count failed attempts per IP
- The basics of detecting brute-force login attempts

## Built with
Python, PyCharm
