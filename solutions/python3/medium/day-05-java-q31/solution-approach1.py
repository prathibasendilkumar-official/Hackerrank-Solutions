# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q31/problem?isFullScreen=true
# Problem     Pattern-09
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 10:50 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
num=1
for i in range(1,n+1):
    for j in range(1,n+1):
        print(f"{num:02d}", end=" ")
        num += 1
    print()
