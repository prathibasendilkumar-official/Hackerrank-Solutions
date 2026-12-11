# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/balloon-1/problem?isFullScreen=true
# Problem     Balloon 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
b=list(map(str,input().split()))
found = 0
for i in range(n):
    count = 0
    for j in range(n):
        if b[i] == b[j]:
            count += 1

    if count % 2 != 0:
        print(b[i])
        found = 1
        break

if found == 0:
    print("All are even")            
            
