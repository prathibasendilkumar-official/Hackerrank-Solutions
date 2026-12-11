# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/transpose-matrix-23/problem?isFullScreen=true
# Problem     Transpose Matrix 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 12:14 p.m.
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
