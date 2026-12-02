# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q11/problem?isFullScreen=true
# Problem     Positive or Negative
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 11:47 a.m.
# Technique   conditional-if-elif-ladder
# Time        O(1)
# Space       O(1)
# Insight     The code evaluates the integer input against three mutually exclusive conditions to determine if it is zero, positive, or negative.
# Pitfalls    (1) Failing to handle the zero case explicitly, as the problem requires a specific output for zero.  (2) Incorrectly formatting the output string, which must match the exact template provided in the sample output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if(n==0):
    print(f"The Given Number {n} is Zero.")
elif(n>0):
    print(f"The Given Number {n} is Positive.")
elif(n<0):
    print(f"The Given Number {n} is Negative.")   
