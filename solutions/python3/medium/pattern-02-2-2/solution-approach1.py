# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-02-2-2/problem?isFullScreen=true
# Problem     Pattern-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 12:03 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
v=1
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n:
            print("*",end=' ')
        elif j==1 or j==n:
            print("*",end=' ')
        else:
            print(f"{v}",end=' ')
            v=v+1
    print()
