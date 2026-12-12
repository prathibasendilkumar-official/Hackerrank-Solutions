# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/third-largest-element-4-3/problem?isFullScreen=true
# Problem     Third Largest Element 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))

max_val=lst[0]
for i in lst:
    if i>max_val:
        max_val=i

scnd_max=None
for i in lst:
    if i!=max_val:
        if scnd_max==None or i>scnd_max:
            scnd_max=i

thrd_max=None
for i in lst:
    if i!=max_val and i!=scnd_max:
        if thrd_max==None or i>thrd_max:
            thrd_max=i

if thrd_max==None:
    print(-1)
else:
    print(thrd_max)
