# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q32/problem?isFullScreen=true
# Problem     Pattern-10
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 12:24 a.m.
# Technique   nested-loop-formatted-printing
# Time        O(n^2)
# Space       O(1)
# Insight     The program prints a triangular pattern of numbers where the i-th row contains i integers, incrementing a global counter and using tab-separated formatting for all but the last element in each row.
# Interview   Before: "How would you print a triangular sequence of numbers?" After: "I would use nested loops to iterate through rows and columns, printing the incrementing counter with O(n^2) time complexity, ensuring the final column in each row avoids the trailing tab character."
# Pitfalls    (1) Using standard print instead of f-string formatting fails the requirement to display numbers with leading zeros.  (2) Incorrectly placing the tab character after the last element of each row violates the expected output format.  (3) Miscalculating the range of the inner loop prevents the pattern from correctly displaying i elements per row.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

num = 1

for i in range(1, n + 1):
    for j in range(i):
        if j == i - 1:
            print(f"{num:02d}", end="")
        else:
            print(f"{num:02d}", end="\t")
        num += 1
    print()
