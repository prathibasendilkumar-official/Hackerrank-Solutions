# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-04/problem?isFullScreen=true
# Problem     Pattern-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 04:24 p.m.
# Technique   nested-loop-conditional-printing
# Time        O(n^2)
# Space       O(1)
# Insight     The program generates a diamond-like pattern by iterating through two distinct row ranges and applying conditional logic to place asterisks at specific column indices relative to the input integer n.
# Interview   Before: "How would you print a diamond pattern of size n?" After: "I would use two nested loops to iterate through rows and columns, applying conditional checks to determine where to print asterisks, resulting in O(n^2) time complexity and O(1) auxiliary space."
# Pitfalls    (1) The logic uses two separate loops for the upper and lower halves, which may cause an extra or missing middle row if the range boundaries are not carefully aligned.  (2) The column condition j==n+i-1 or j==n-i+1 relies on the specific input n, which may fail if the pattern requires different spacing or symmetry for even versus odd inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(1,n):
    for j in range(1,2*n):
        if j==n+i-1 or j==n-i+1:
            print("*",end='')
        else:
            print(" ",end='')
    print()
for i in range(1,n+1):
    for j in range(1,2*n):
        if j==i or j==(2*n)-i:
            print("*",end='')
        else:
            print(' ',end='')
    print()
            
