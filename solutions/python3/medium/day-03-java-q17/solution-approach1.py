# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q17/problem?isFullScreen=true
# Problem     Arithmetic Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:48 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
ch=input()
if ch=='+' :
    print(f"Addition of two number is {a+b:.1f}")
elif ch=='-':
    print(f"Subtraction of two number is {a-b:.1f}")
elif ch=='*':
    print(f"Multiplication of two number is {a*b:.1f}")
elif ch=='/':
    print(f"Division of two number is {a/b:.1f}")
elif ch=='%':
    print(f"Modulo of two number is {a%b:.1f}")
else:
    print("Invalid Input") 
