# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/pattern-08/problem?isFullScreen=true
# Problem     Pattern-08
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 10:44 p.m.
# Technique   conditional-string-construction
# Time        O(n)
# Space       O(n)
# Insight     The program iterates through n rows, printing a row of dollar signs when the current index matches the middle row index and a row of spaces otherwise.
# Interview   Before: "How would you print a hollow square pattern with a horizontal line in the middle?" After: "I iterate from 0 to n-1, using a conditional check at n // 2 to toggle between printing spaces or dollar signs, resulting in O(n) time and space complexity."
# Pitfalls    (1) The logic assumes n is at least 2, as n-2 would result in a negative multiplier for n=1.  (2) The middle row calculation n // 2 assumes integer division, which correctly identifies the center for both odd and even inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

for i in range(n):
    if i == n // 2:
        print("+" + "$" * (n - 2) + "+")
    else:
        print("+" + " " * (n - 2) + "+")
