# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q24/problem?isFullScreen=true
# Problem     Factorial Number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:08 a.m.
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
