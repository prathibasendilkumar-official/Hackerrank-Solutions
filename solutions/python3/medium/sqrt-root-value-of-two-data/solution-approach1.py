# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/sqrt-root-value-of-two-data/problem?isFullScreen=true
# Problem     Sqrt root value of two data
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math

a, b = map(int, input().split())

print(f"{math.sqrt(a):.2f} {math.sqrt(b):.2f}")
