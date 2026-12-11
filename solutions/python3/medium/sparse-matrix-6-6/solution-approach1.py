# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/sparse-matrix-6-6/problem?isFullScreen=true
# Problem     Sparse Matrix 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:24 p.m.
# Technique   nested-loop-zero-counting
# Time        O(N^2)
# Space       O(N^2)
# Insight     The algorithm determines if a matrix is sparse by comparing the total count of zero elements against the count of non-zero elements.
# Interview   Before: "How do you define a sparse matrix?" After: "A sparse matrix is one where zero elements outnumber non-zero elements. This implementation iterates through the N by N matrix in O(N^2) time to count zeros and non-zeros, then compares them to determine sparsity."
# Pitfalls    (1) The code assumes a square matrix based on the input loop range(n), which may fail if the input dimensions are not equal.  (2) The logic assumes that the count of zeros must be strictly greater than the count of non-zeros to be considered sparse.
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
            
