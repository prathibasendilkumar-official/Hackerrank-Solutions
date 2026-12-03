# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/day-04-java-q30/problem?isFullScreen=true
# Problem     Series-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:02 p.m.
# Technique   alternating-multiplication-counters
# Time        O(n)
# Space       O(1)
# Insight     The program generates a sequence by alternating between multiplying an incrementing counter by two for odd indices and multiplying a separate incrementing counter by three for even indices.
# Interview   Before: "How do you handle the alternating logic for this series?" After: "I use two separate counters, a and b, incrementing them based on the parity of the index i to achieve O(n) time complexity for n inputs."
# Pitfalls    (1) The output format requires a specific prefix string that must match the problem statement exactly.  (2) The loop range must be inclusive of n, requiring range(1, n + 1) to correctly process all terms.  (3) The counters a and b must be initialized to 1 to ensure the first terms are 2 and 3 respectively.
# ──────────────────────────────────────────────────

n=int(input())
a=1
b=1
print(f"Number series from 1 to {n} is",end=" ")
for i in range(1,n+1):
    if i%2==0:
        print(a*3,end=" ")
        a+=1
    else:
         print(b*2,end=" ")
         b+=1
