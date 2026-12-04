# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-02-2-2/problem?isFullScreen=true
# Problem     Pattern-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 12:03 p.m.
# Technique   nested-loop-conditional-printing
# Time        O(n^2)
# Space       O(1)
# Insight     The algorithm iterates through an n-by-n grid, printing a border of asterisks when the current row or column index is at the boundary and incrementing a counter for interior cells.
# Interview   Before: "How would you print a hollow square pattern with an incrementing counter inside?" After: "I used nested loops to check boundary conditions in O(n^2) time, ensuring the counter only increments for interior cells while maintaining O(1) auxiliary space."
# Pitfalls    (1) Failing to handle the boundary condition where i=1 or i=n results in incorrect asterisk placement.  (2) Incorrectly incrementing the counter v inside the boundary condition blocks instead of only for interior cells.  (3) Using an incorrect range in the nested loops that fails to cover the full n-by-n grid dimensions.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
v=1
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n:
            print("*",end=' ')
        elif j==1 or j==n:
            print("*",end=' ')
        else:
            print(f"{v}",end=' ')
            v=v+1
    print()
