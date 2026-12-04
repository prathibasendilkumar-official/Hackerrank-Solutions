# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-01-1-3/problem?isFullScreen=true
# Problem     Pattern-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 11:57 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(1, n+1):
    ch = 65
    for j in range(1, 2*n):
        if j <= n-i:
            print(" ", end="")
        elif j == n-i+1 or j == n+i-1:
            print("1", end="")
        elif j < n+i-1:
            print(chr(ch), end="")
            ch += 1
    print()
