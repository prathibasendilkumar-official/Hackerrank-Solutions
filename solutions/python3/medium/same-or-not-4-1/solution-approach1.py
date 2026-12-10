# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/same-or-not-4-1/problem?isFullScreen=true
# Problem     Same or Not 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 03:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=[]
for i in range(n):
    x=int(input())
    lst.append(x)
count_ev=0
count_odd=0
for i in lst:
    if i%2==0:
        count_ev+=1
    elif i%2!=0:
        count_odd+=1
if count_ev==n:
    print("Even")
elif count_odd==n:
    print("Odd")
else:
    print("Mixed")

    
