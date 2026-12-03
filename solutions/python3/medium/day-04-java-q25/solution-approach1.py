# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q25/problem?isFullScreen=true
# Problem     Perfect or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:15 a.m.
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
            
