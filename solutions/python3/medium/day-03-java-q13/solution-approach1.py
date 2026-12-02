# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q13/problem?isFullScreen=true
# Problem     Sum of Digits
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:24 p.m.
# Technique   string-digit-summation
# Time        O(1)
# Space       O(1)
# Insight     The implementation validates the input length to ensure it contains exactly two digits before performing arithmetic summation and zero-padded string formatting.
# Interview   Before: "How would you handle the sum of digits for a two-digit integer?" After: "I check if the input length is exactly two, then sum the digits and format the output with leading zeros. This approach runs in O(1) time and space, correctly handling the invalid input constraint for values like 100."
# Pitfalls    (1) Failing to handle inputs with length other than two, which triggers the Invalid Input condition.  (2) Incorrectly formatting the output sum as a standard integer instead of the required three-digit zero-padded string.  (3) Assuming the input is always a valid integer without considering the specific length constraints provided in the problem.
# ──────────────────────────────────────────────────

n=input()
if len(n)==2:
    print(f"Sum of Digit {n} is {(int(n[0])+int(n[1])):03d}")  
else:
    print("Invalid Input")
