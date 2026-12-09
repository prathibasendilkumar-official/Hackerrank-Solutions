# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisible-by-specified-number/problem?isFullScreen=true
# Problem     Divisible-by-specified-number
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:23 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
div=int(input())
l=[]
print(f"The elements that are divisible by {div} is",end=' ')
for i in lst:
    if i%div==0:
        l.append(i)
        print(i,end=" ")
sum=0
count=0
print()
for i in l:
    sum=sum+i
    count=count+1
print(f"The Count of the value that is divisible by {div} is {count}")
print(f"The Sum of value that is divisible by {div} is {sum}")
    
    
