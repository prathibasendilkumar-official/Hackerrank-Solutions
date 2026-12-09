# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/learning-digital-lock/problem?isFullScreen=true
# Problem     Learning Digital Lock
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:12 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input().strip())

bits = n.bit_length()

mask = (1 << bits) - 1

result = n ^ mask
print(result)
