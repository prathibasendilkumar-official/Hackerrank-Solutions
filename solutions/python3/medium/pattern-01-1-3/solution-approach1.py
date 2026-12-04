# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-01-1-3/problem?isFullScreen=true
# Problem     Pattern-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 11:57 a.m.
# Technique   nested-loop-character-printing
# Time        O(n^2)
# Space       O(1)
# Insight     The program iterates through rows and columns, printing spaces for padding, the character '1' at the boundaries, and incrementing ASCII characters for the interior of the pattern.
# Interview   Before: "How would you generate this symmetric character pattern?" After: "I used a nested loop structure with O(n^2) time complexity to handle the row-by-row character generation, ensuring the boundary '1's and the incrementing alphabet sequence are correctly placed based on the row index."
# Pitfalls    (1) Incorrectly calculating the range for the inner loop, which must cover 2*n-1 columns to accommodate the full width of the pattern.  (2) Failing to reset the character variable 'ch' to 65 at the start of each row, causing incorrect character sequences.  (3) Miscalculating the boundary conditions for printing '1' versus the incrementing characters, leading to malformed pattern edges.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(1, n+1):
    ch = 65
    for j in range(1, 2*n):
        if j <= n-i:
            print(" ", end="")
        elif j == n-i+1 or j == n+i-1:
            print("1", end="")
        elif j < n+i-1:
            print(chr(ch), end="")
            ch += 1
    print()
