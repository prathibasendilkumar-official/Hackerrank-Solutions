# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q23/problem?isFullScreen=true
# Problem     Friendly Pair
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:05 a.m.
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
