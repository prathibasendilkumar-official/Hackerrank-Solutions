# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/transpose-matrix-23/problem?isFullScreen=true
# Problem     Transpose Matrix 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:14 p.m.
# Technique   nested-loop-matrix-transpose
# Time        O(n^2)
# Space       O(n^2)
# Insight     The algorithm constructs a square matrix by reading n squared inputs and then prints the transpose by iterating through columns as the primary index.
# Interview   Before: "How would you store and transpose a square matrix?" After: "I read n squared inputs into a 2D list, then print the transpose by swapping indices to O(n^2) time and space complexity, ensuring the column-major order is correctly output."
# Pitfalls    (1) The input format requires reading n squared integers sequentially, which may fail if the input stream does not provide exactly n squared values.  (2) The code assumes a square matrix input where rows and columns are equal, which may cause index errors if the input dimensions differ.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input()))
    a.append(row)
print("Array elements are:")
for i in range(n):
    for j in range(n):
        print(a[i][j], end=" ")
    print()
print("Transpose matrix is:")
for i in range(n):
    for j in range(n):
        print(a[j][i], end=" ")
    print()
