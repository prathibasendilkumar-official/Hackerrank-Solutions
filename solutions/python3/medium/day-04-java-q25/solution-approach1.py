# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q25/problem?isFullScreen=true
# Problem     Perfect or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:15 a.m.
# Technique   linear-factor-summation
# Time        O(n)
# Space       O(1)
# Insight     The algorithm calculates the sum of all proper divisors of n by iterating from 1 to n-1 and checks if the total equals the original number.
# Interview   Before: "How would you determine if a number is perfect?" After: "I iterate from 1 to n-1 to sum proper factors, resulting in O(n) time complexity. I handle negative inputs as invalid per the problem constraints."
# Pitfalls    (1) The loop range(1, n) correctly excludes n itself, but fails for n=0 or n=1, which are not perfect numbers.  (2) The code uses floating-point formatting {n:.1f} in the output string, which is required to match the sample output format exactly.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
fact_sum=0
if(n<0):
    print("Invalid Input")
else:
    for i in range(1,n):
        if n%i==0:
            fact_sum+=i
    if fact_sum==n:
        print(f"The Number {n:.1f} is a Perfect Number.")
    else:
        print(f"The Number {n:.1f} is a Not Perfect Number.")
            
