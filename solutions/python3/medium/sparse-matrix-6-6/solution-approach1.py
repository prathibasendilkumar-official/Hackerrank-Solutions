# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sparse-matrix-6-6/problem?isFullScreen=true
# Problem     Sparse Matrix 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:24 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=[]
for i in range(n):
    newa=list(map(int,input().split()))
    a.append(newa) 
count=0
c=0
for i in range(n):
    for j in range(n):
        if a[i][j]==0:
            count+=1
        else:
            c+=1
if count>c:
    print("Matrix is a Sparse Matrix")
else:
    print("Matrix is not a Sparse Matrix")
            
