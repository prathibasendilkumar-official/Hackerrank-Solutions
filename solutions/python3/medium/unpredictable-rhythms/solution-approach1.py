# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/unpredictable-rhythms/problem?isFullScreen=true
# Problem     Unpredictable Rhythms
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 01:56 p.m.
# Technique   trial-division-nested-loops
# Time        O((b-a) * b)
# Space       O(1)
# Insight     The algorithm iterates through the inclusive range [a, b] and identifies prime numbers by counting divisors using a while loop for each integer.
# Interview   Before: "How would you find primes in a range?" After: "I iterate from a to b, using a while loop to count divisors for each number. This O((b-a)*b) approach handles the validation rules where a must be less than b and both must be positive integers."
# Pitfalls    (1) Failing to handle the input validation rule where a must be strictly less than b.  (2) Incorrectly identifying 1 as a prime number due to the divisor count logic.  (3) Violating the requirement to use both a for loop and a while loop in the implementation.
# ──────────────────────────────────────────────────

a=int(input())
b=int(input())

if a <= 0 or b <= 0 or a >= b:
    print("Provide valid input")
else:
    for i in range(a, b + 1):
        count = 0
        j = 1

        while j <= i:
            if i % j == 0:
                count += 1
            j += 1

        if count == 2:
            print(i, end=" ")
