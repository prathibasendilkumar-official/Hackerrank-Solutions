# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/magical-library/problem?isFullScreen=true
# Problem     Magical Library
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:26 p.m.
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
