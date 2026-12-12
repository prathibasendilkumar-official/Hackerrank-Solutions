# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reorder-list-7-1/problem?isFullScreen=true
# Problem     Reorder List 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:42 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
lst=list(map(int,input().split()))
print("Reorder List is:")
new=[]
for i in range(math.ceil(n/2)):
    new.append(lst[i])
    x=(lst[n-i-1])
    if x in new:
        break
    else:
        new.append(x)
print(new)
