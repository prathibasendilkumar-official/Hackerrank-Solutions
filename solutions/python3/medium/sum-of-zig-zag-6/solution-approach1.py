# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sum-of-zig-zag-6/problem?isFullScreen=true
# Problem     Sum of Zig-Zag 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:08 p.m.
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
        if i==0 or i==n-1 or (i + j == m - 1):
            sums+=lst[i][j]
print(f"Sum of Zig-Zag pattern is {sums}")
        
