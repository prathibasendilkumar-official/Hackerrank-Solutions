# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q26/problem?isFullScreen=true
# Problem     Automorphic or Not
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:22 a.m.
# Technique   modulo-arithmetic-check
# Time        O(1)
# Space       O(1)
# Insight     The code determines if a single-digit number is automorphic by comparing the number to the last digit of its square using the modulo operator.
# Interview   Before: "How would you check if a number is automorphic?" After: "I would compare the number to its square modulo 10, which runs in O(1) time. Given the constraint 1 < N < 9, this approach correctly handles the input range while identifying the automorphic property."
# Pitfalls    (1) The code fails to handle multi-digit automorphic numbers like 25 because it only checks the last digit using modulo 10.  (2) The constraint 1 < N < 9 is strictly enforced, causing the program to print Invalid Input for valid automorphic numbers like 25 or 76.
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
        
