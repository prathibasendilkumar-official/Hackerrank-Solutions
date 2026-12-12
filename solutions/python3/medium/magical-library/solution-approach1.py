# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/magical-library/problem?isFullScreen=true
# Problem     Magical Library
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:26 p.m.
# Technique   row-wise-odd-sum-parity-check
# Time        O(R * C)
# Space       O(R * C)
# Insight     A row is magical if the sum of its odd elements is non-zero and divisible by two.
# Interview   Before: "How do I identify magical rows?" After: "Iterate through each row, sum the odd integers, and check if the sum is non-zero and even. This approach runs in O(R * C) time, where R is the number of rows and C is the number of columns."
# Pitfalls    (1) The condition s != 0 excludes rows where the sum of odd numbers is zero, which might be required if zero is considered an even sum.  (2) The code assumes the input format provides exactly R rows and C columns, which may fail if the input stream is malformed.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
c=int(input())
l=[]
for i in range(r):
    l.append(list(map(int,input().split())))
count=0
for i in l:
    s=0
    for j in range(c):
        if i[j]%2==1:
            s+=i[j]
    if s!=0 and s%2==0:
        count+=1
print(count)
