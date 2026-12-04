# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-04/problem?isFullScreen=true
# Problem     Pattern-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 04:24 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(1,n):
    for j in range(1,2*n):
        if j==n+i-1 or j==n-i+1:
            print("*",end='')
        else:
            print(" ",end='')
    print()
for i in range(1,n+1):
    for j in range(1,2*n):
        if j==i or j==(2*n)-i:
            print("*",end='')
        else:
            print(' ',end='')
    print()
            
