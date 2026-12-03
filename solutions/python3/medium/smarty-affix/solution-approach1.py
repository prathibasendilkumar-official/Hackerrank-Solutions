# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/smarty-affix/problem?isFullScreen=true
# Problem     Smarty Affix
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 01:36 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
m = int(input())
n = int(input())
for i in range(m, n+1):
    print(f"{i:0{len(str(n))}d}", end=" ")
