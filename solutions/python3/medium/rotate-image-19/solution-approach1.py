# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-image-19/problem?isFullScreen=true
# Problem     Rotate Image 19
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:35 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
mat=[]
for i in range(n):
    row=list(map(int,input().split()))
    mat.append(row)
print("After Rotation")
for i in range(n):
    for j in range(n):
        print(mat[n - 1 - j][i], end=" ")
    print()
        
        
    
