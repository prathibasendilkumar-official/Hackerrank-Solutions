# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/youngest-oldest/problem?isFullScreen=true
# Problem     Youngest-oldest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:37 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
max_val=0
min_val=lst[0]
for i in range(n):
    if lst[i] > max_val:
        max_val=lst[i]
    if lst[i]<min_val:
        min_val=lst[i]
print(f"Youngest={min_val}")
print(f"Oldest={max_val}")
