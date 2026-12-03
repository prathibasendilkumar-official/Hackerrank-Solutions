# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q22/problem?isFullScreen=true
# Problem     Count the even and odd values
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:42 a.m.
# Technique   range-iteration-summation
# Time        O(N)
# Space       O(1)
# Insight     The program iterates through the inclusive range [a, b] and accumulates sums into separate variables based on parity, provided both inputs satisfy the constraint 1 < n < 100.
# Interview   Before: "How would you calculate the sum of even and odd numbers in a range?" After: "I iterate from a to b inclusive, checking parity with the modulo operator. This runs in O(N) time where N is the range size, while strictly enforcing the 1 < n < 100 constraint."
# Pitfalls    (1) Failing to handle the inclusive range correctly by using range(a, b) instead of range(a, b + 1).  (2) Ignoring the specific constraint that inputs must be strictly between 1 and 100, leading to incorrect 'Invalid Input' handling.  (3) Incorrectly formatting the output string, which requires two decimal places as specified in the sample output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
odd=0
even=0
if a>1 and b>1 and a<100 and b<100:
    for i in range(a,b+1):
        if(i%2==0):
            even+=i
        else:
            odd+=i
    print(f"The Even Sum value is {even:.2f}\nThe Odd Sum value is {odd:.2f}")
else:
    print("Invalid Input")
