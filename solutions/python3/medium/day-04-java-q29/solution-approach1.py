# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q29/problem?isFullScreen=true
# Problem     Series-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:44 a.m.
# Technique   linear-loop-multiplication
# Time        O(n)
# Space       O(1)
# Insight     The program iterates from one to n, calculating and printing the product of the current index and two in each iteration.
# Interview   Before: "How would you generate the first n even numbers?" After: "I would use a loop from 1 to n, multiplying each index by 2 to achieve O(n) time complexity, ensuring the output matches the required format exactly."
# Pitfalls    (1) The loop range(1, n+1) is required to include the nth term, as range(1, n) would omit the final value.  (2) The print statement uses end=" " to maintain the required space-separated output format, which would be broken by default newline behavior.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
sum=0
print(f"Number series from 1 to {n} is ",end="")
for i in range(1,n+1):
    sum=i*2
    print(sum,end=" ")
