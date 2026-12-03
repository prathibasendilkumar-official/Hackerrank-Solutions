# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/collatz-sequence-6/problem?isFullScreen=true
# Problem     Collatz Sequence 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 02:06 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
print("Enter a number")
n=int(input())
print(n)
count=0
while(n>1):
    if(n%2==0):
        n=n//2
        print(n)
        count+=1
    else:
        n=(3*n)+1
        print(n)
        count+=1
print(f"count:{count}")
