# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-17/problem?isFullScreen=true
# Problem     Subarray 17
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:22 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))
k = int(input())
count = 0
for i in range(n):
   curr_sum=0
   for j in range(i,n):
    curr_sum+=lst[j]
    if curr_sum==k:
        count+=1
print(count)
