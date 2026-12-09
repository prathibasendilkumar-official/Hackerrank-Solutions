# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:21 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
odd=0
even=0
for i in range(n):
    l.append(int(input()))
for i in l:
    if i%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd}")
print(f"Even: {even}")
