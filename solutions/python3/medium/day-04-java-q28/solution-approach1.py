# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q28/problem?isFullScreen=true
# Problem     Series-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:31 a.m.
# Technique   iterative-triangular-number-summation
# Time        O(n)
# Space       O(1)
# Insight     The program calculates the n-th triangular number by maintaining a running sum of integers from 1 to n and printing each intermediate total.
# Interview   Before: "How do I generate this sequence?" After: "You can compute the series in O(n) time by maintaining a running sum variable, where each term i is added to the previous total to produce the next value in the sequence."
# Pitfalls    (1) The print statement includes a trailing space which might cause formatting issues in strict output checkers.  (2) The loop range(1, n+1) correctly includes n, but failing to handle n=0 might lead to an empty series output if not expected.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
sum=0
print(f"Number series from 1 to {n} is ",end="")
for i in range(1,n+1):
    sum+=i
    print(sum,end=" ")
