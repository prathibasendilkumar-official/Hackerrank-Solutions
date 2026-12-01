# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-arithmetic-operators/problem?isFullScreen=true
# Problem     Arithmetic Operators
# Difficulty  Easy
# Subdomain   Introduction
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 11:14 p.m.
# Technique   basic-arithmetic-operations
# Time        O(1)
# Space       O(1)
# Insight     The implementation performs standard arithmetic operations on two input integers and prints the results sequentially as required by the problem statement.
# Interview   Before: "How do I handle multiple arithmetic outputs?" After: "The solution uses O(1) time and space to compute the sum, difference, and product, ensuring each result is printed on a new line as specified by the input constraints."
# Pitfalls    (1) Failing to convert input strings to integers using int() before performing arithmetic operations.  (2) Printing the difference as b - a instead of the required a - b.
# ──────────────────────────────────────────────────

a = int(input())
b = int(input())
print(a+b)
print(a-b)
print(a*b)
