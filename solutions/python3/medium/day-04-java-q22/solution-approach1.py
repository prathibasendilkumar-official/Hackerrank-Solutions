# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q22/problem?isFullScreen=true
# Problem     Count the even and odd values
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:42 a.m.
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
