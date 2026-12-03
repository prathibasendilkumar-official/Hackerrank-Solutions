# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/fibonacci-series-122/problem?isFullScreen=true
# Problem     Fibonacci series
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 03:01 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
s=0
if n<1 or n>20 or m<1 or n>20:
    print("Invalid Input")
else:
    a=0
    b=1
    l=[0,1]
    for i in range(2,21): 
        c=b+a
        l.append(c)
        a=b
        b=c        
    for i in range(n,m+1):
        s=s+l[i-1]
    
    print(f"The Sum of Fibonacci value is {s:.1f}")
        
        
        
