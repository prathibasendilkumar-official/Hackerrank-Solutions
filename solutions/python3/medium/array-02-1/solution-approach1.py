# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:32 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
l=list(map(int,input().split()))
count,total=0,0
print("The Perfect Square Values are",end=' ')
for i in l:
    if math.floor(math.sqrt(i))**2==i:
        print(i,end=' ')
        count+=1
        total+=i
print()
print(f"The Number of Perfect Squares are {count}")
print(f"The Sum of Perfect Square is {total}")
