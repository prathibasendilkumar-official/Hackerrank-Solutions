# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-image-19/problem?isFullScreen=true
# Problem     Rotate Image 19
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:30 p.m.
# Technique   matrix-index-transformation
# Time        O(n^2)
# Space       O(n^2)
# Insight     The clockwise rotation of an n x n matrix is achieved by mapping the element at row i and column j to the position defined by row n - 1 - j and column i.
# Interview   Before: "How would you rotate this matrix in-place?" After: "While the problem asks for in-place modification, this O(n^2) time and O(n^2) space approach prints the rotated result directly by transforming indices, which is efficient for read-only output requirements."
# Pitfalls    (1) Confusing the row and column indices during the transformation formula n - 1 - j.  (2) Failing to handle the n x n input constraints correctly when reading from standard input.  (3) Incorrectly assuming the output requires modifying the original matrix structure instead of just printing the rotated values.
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
        
        
    
