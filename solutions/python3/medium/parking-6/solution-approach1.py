# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/parking-6/problem?isFullScreen=true
# Problem     Parking 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:08 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
a=[]
for i in range(r):
    lst=list(map(int,input().split()))
    a.append(lst)
max_count=0
row_no=0

for i in range(r):
    count=0
    for j in range(c):
        if a[i][j]==1:
            count=count+1
    if count>=max_count:
        max_count=count
        row_no=i+1

print("Row",row_no,"has maximum number of 1's")
