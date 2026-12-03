# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q23/problem?isFullScreen=true
# Problem     Friendly Pair
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:05 a.m.
# Technique   divisor-sum-ratio-comparison
# Time        O(a + b)
# Space       O(1)
# Insight     The program determines if two numbers are friendly by comparing the ratio of the sum of their divisors to the numbers themselves.
# Interview   Before: "How do you check if two numbers share the same abundance?" After: "I calculate the sum of divisors for each number in O(a+b) time and compare their ratios. This approach handles the definition of friendly pairs directly by checking if sum(divisors)/n is equal for both inputs."
# Pitfalls    (1) Using integer division // instead of floating-point division might cause incorrect results if the abundance ratios are not integers.  (2) The code assumes the input numbers are positive, which may fail if zero or negative integers are provided.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
sum_a=0
sum_b=0
for i in range(1,a+1):
    if a%i==0:
        sum_a+=i
for i in range(1,b+1):
    if b%i==0:
        sum_b+=i
if sum_a//a==sum_b//b:
    print(f"The Given Number {a} and {b} are Friendly Pairs.")
else:
    print(f"The Given Number {a} and {b} are Not Friendly Pairs.")
