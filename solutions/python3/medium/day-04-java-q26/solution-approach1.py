# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q26/problem?isFullScreen=true
# Problem     Automorphic or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:22 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n<1 or n>9:
    print("Invalid Input")
else:
    sq=(n*n)%10
    if sq==n:
        print(f"The Number {n:.1f} is Automorphic Number")
    else:
        print(f"The Number {n:.1f} is Not Automorphic Number")
        
