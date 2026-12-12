# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/jewels-and-stones-15/problem?isFullScreen=true
# Problem     Jewels and stones 15
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
jewels = input().strip()
stones = input().strip()
count = 0
for s in stones:
    if s in jewels:
        count += 1

print(count)
