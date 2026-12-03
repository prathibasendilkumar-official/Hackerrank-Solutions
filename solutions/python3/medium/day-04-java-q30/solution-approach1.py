# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q30/problem?isFullScreen=true
# Problem     Series-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:02 p.m.
# ──────────────────────────────────────────────────

n=int(input())
a=1
b=1
print(f"Number series from 1 to {n} is",end=" ")
for i in range(1,n+1):
    if i%2==0:
        print(a*3,end=" ")
        a+=1
    else:
         print(b*2,end=" ")
         b+=1
