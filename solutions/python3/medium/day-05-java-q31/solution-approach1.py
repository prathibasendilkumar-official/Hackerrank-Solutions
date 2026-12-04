# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-05-pattern/challenges/day-05-java-q31/problem?isFullScreen=true
# Problem     Pattern-09
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 10:50 p.m.
# Technique   nested-loop-formatted-printing
# Time        O(n^2)
# Space       O(1)
# Insight     The program iterates through an n-by-n grid, printing an incrementing counter formatted as a two-digit integer with a leading zero for values less than ten.
# Interview   Before: "How would you print a square grid of numbers?" After: "I used nested loops to print an n-by-n grid, ensuring each number is formatted to two digits using f-string padding. This approach runs in O(n^2) time and O(1) auxiliary space, correctly handling the input integer n."
# Pitfalls    (1) Failing to use the :02d format specifier results in single-digit numbers instead of the required two-digit output.  (2) Using an incorrect range in the nested loops prevents the grid from reaching the required n-by-n dimensions.  (3) Printing an extra space at the end of each line may violate strict output formatting requirements.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
num=1
for i in range(1,n+1):
    for j in range(1,n+1):
        print(f"{num:02d}", end=" ")
        num += 1
    print()
