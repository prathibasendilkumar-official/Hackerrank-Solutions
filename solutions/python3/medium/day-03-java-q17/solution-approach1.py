# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q17/problem?isFullScreen=true
# Problem     Arithmetic Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:48 p.m.
# Technique   conditional-branching-arithmetic
# Time        O(1)
# Space       O(1)
# Insight     The program maps a single character operator to its corresponding arithmetic operation and formats the result as a float with one decimal place.
# Interview   Before: "How would you implement a basic calculator?" After: "I would use a conditional structure to map operators to arithmetic functions, ensuring O(1) time complexity. I must handle the 'Invalid Input' case for non-arithmetic characters and ensure the output matches the required float formatting."
# Pitfalls    (1) Failing to format the output to one decimal place as required by the sample outputs.  (2) Neglecting to handle the 'Invalid Input' case when the operator character is not one of the five specified symbols.  (3) Assuming integer division instead of floating-point division for the division operator.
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
