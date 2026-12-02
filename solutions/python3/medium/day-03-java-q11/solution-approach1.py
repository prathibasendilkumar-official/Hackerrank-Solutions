# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q11/problem?isFullScreen=true
# Problem     Positive or Negative
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 11:47 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if(n==0):
    print(f"The Given Number {n} is Zero.")
elif(n>0):
    print(f"The Given Number {n} is Positive.")
elif(n<0):
    print(f"The Given Number {n} is Negative.")   
