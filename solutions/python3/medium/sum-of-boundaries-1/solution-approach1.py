# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-boundaries-1/problem?isFullScreen=true
# Problem     Sum of Boundaries 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:21 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
lst=[]
for i in range(n):
    new_lst=list(map(int,input().split()))
    lst.append(new_lst)
sums=0
for i in range(n):
    for j in range(m):
        if i==0 or j==0 or i==n-1 or j==n-1:
            sums+=lst[i][j]
print(f"Sum of boundary is {sums}")        
