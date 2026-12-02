# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q18/problem?isFullScreen=true
# Problem     Greatest of Three Numbers
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:03 p.m.
# Technique   conditional-if-elif-else-chain
# Time        O(1)
# Space       O(1)
# Insight     The code determines the maximum of three integers by evaluating a sequence of conditional statements, defaulting to the third number if neither the first nor second is strictly greater than the others.
# Interview   Before: "How would you find the maximum of three numbers?" After: "I would use a conditional chain to compare them, which runs in O(1) time and space, ensuring the third number is selected if it is equal to or greater than the others."
# Pitfalls    (1) The logic fails to correctly identify the maximum when multiple numbers are equal, as the final else block defaults to Number3 regardless of whether Number1 or Number2 is equal to it.  (2) The output format requires a specific string template with a float precision of one decimal place, which is strictly enforced by the f-string formatting.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print(f"Number1 is maximum with value of {a:.1f}")
elif b>a and b>c:
    print(f"Number2 is maximum with value of {b:.1f}")
else:
    print(f"Number3 is maximum with value of {c:.1f}")
