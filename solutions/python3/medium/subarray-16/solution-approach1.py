# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-16/problem?isFullScreen=true
# Problem     Subarray 16
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:20 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
lst=list(map(int,input().split()))
k=int(input())

for i in range(len(lst)-k+1):
    curr_max=lst[i]
    for j in range(i+1,i+k):
        if lst[j]>curr_max:
            curr_max=lst[j]
    print(f"{curr_max}",end=' ')

