# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/replace-odd-even/problem?isFullScreen=true
# Problem     Replace-odd-even
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:30 p.m.
# Technique   in-place-parity-mapping
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input list once, applying a modulo-based parity check to transform each element into either zero or one in-place.
# Interview   Before: "How would you transform an array based on parity?" After: "I iterate through the array in O(n) time, replacing even numbers with 0 and odd numbers with 1, ensuring the output matches the required format for any array size n."
# Pitfalls    (1) Failing to handle the specific output string format required by the problem statement.  (2) Incorrectly assuming the input array size is provided on a separate line from the array elements when they are provided as two distinct inputs.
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
