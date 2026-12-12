# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/seasons-1-1/problem?isFullScreen=true
# Problem     Seasons 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:31 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input()
month = int(s.split(":")[-1])
if month >= 1 and month <= 12:
    if month >= 3 and month <= 5:
        print("Season:Spring")
    elif month >= 6 and month <= 8:
        print("Season:Summer")
    elif month >= 9 and month <= 11:
        print("Season:Autumn")
    else:
        print("Season:Winter")
else:
    print("Invalid month")
