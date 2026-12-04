# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-06-1/problem?isFullScreen=true
# Problem     Pattern-06
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 04:38 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
ch=64
for i in range(1,n+1):
    for j in range(1,2*n):
        if i==1 or j==i or j==2*n-i:
            print('*',end='')
        elif j>=i+1 and j<2*n-i:
            print(chr(ch),end='')
        else:
            print(" ",end='')
    ch+=1
    print()
