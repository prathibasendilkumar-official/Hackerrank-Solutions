# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/neon-number-9-2/problem?isFullScreen=true
# Problem     NEON-NUMBER
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:12 p.m.
# Technique   digit-sum-square-check
# Time        O(log(n^2))
# Space       O(1)
# Insight     The program validates if the input falls within the range [1, 9] and then computes the sum of digits of the square to verify the neon number property.
# Interview   Before: "How do you check if a number is a neon number?" After: "I square the number and iteratively extract digits using modulo and division to sum them, comparing the result to the original. This runs in O(log(n^2)) time, while strictly enforcing the 1-9 range constraint."
# Pitfalls    (1) Failing to handle the specific output formatting requirements for neon and non-neon numbers as defined in the sample cases.  (2) Incorrectly validating the input range, as the problem explicitly requires rejecting any input outside the 1 to 9 range.  (3) Assuming the sum of digits logic works for negative numbers without checking the range constraint first.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
if n < 1 or n > 9:
    print("Invalid Input")
else:
    square = n * n
    sum = 0

    while square > 0:
        digit = square % 10
        sum = sum + digit
        square = square // 10

    if sum == n:
        print(f"{n:03d} is a Neon Number.")
    else:
        print(f"{n:04d} is not a Neon Number.")
