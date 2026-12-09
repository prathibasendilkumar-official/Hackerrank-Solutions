# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/replace-odd-even/problem?isFullScreen=true
# Problem     Replace-odd-even
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
print(f"Before Replacement of value 0 and 1:",end='')
for i in lst:
    print(i,end=' ')
print()
for idx in range(n):
  if lst[idx] % 2 == 0:
    lst[idx] = 0
  else:
    lst[idx] = 1
print(f"After Replacement of value 0 and 1:",end='')
for i in lst:
    print(i,end=' ')
print()
