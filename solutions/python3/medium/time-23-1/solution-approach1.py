# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/time-23-1/problem?isFullScreen=true
# Problem     Time 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 12:27 a.m.
# Technique   modular-arithmetic-time-normalization
# Time        O(1)
# Space       O(1)
# Insight     The program normalizes time components by propagating overflows from seconds to minutes and minutes to hours using integer division and modulo operations.
# Interview   Before: "How would you handle time overflow if given arbitrary seconds and minutes?" After: "I use modular arithmetic to carry over overflows, ensuring O(1) time and space complexity while correctly handling any input magnitude."
# Pitfalls    (1) Failing to account for multiple overflows when seconds exceed 120 or minutes exceed 120.  (2) Incorrectly ordering the normalization sequence by processing hours before minutes.  (3) Using floating-point division instead of integer division, which would introduce precision errors.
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
