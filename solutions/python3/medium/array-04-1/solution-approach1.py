# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:57 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
for i in range(n):
    l.append(int(input()))
max_val=0
for i in l:
    if i>max_val:
        max_val=i
scnd_max=0
for i in l:
    if i>scnd_max and i!=max_val:
        scnd_max=i
print(f"The Second Largest Number is {scnd_max}")
