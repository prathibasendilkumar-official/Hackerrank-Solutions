# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q24/problem?isFullScreen=true
# Problem     Factorial Number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:08 a.m.
# Technique   iterative-factorial-calculation
# Time        O(n)
# Space       O(1)
# Insight     The algorithm computes the factorial by iteratively multiplying an accumulator variable from one up to the input integer n, while explicitly handling negative inputs as invalid.
# Interview   Before: "How would you calculate the factorial of a number?" After: "I would use an iterative approach with O(n) time complexity, ensuring that negative inputs are caught as invalid per the problem constraints."
# Pitfalls    (1) Failing to handle the negative input case as specified in the problem statement.  (2) Using an incorrect range in the loop, such as range(n), which would exclude the input number itself from the product.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
fact=1
if(n<0):
    print("Invalid Input")
else:
    for i in range(1,n+1):
        fact*=i
    print(f"The Factorial of {n} is {fact}")
