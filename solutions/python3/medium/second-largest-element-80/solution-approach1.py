# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/second-largest-element-80/problem?isFullScreen=true
# Problem     Second Largest Element 80
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:33 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
m1,m2=float('-inf'),float('-inf')
for i in l:
    if m1<i:
        m2=m1
        m1=i
    elif m2<i and i<m1:
        m2=i
print(m2 if m2!=float('-inf') else -1)
