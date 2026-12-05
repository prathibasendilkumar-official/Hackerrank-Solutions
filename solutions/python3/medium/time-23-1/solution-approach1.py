# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/time-23-1/problem?isFullScreen=true
# Problem     Time 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 12:27 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
h=int(input())
m=int(input())
s=int(input())

m = m + s // 60
s = s % 60

h = h + m // 60
m = m % 60

print("Total Number of hours is", h)
print("Total Number of minutes is", m)
print("Total Number of seconds is", s)
