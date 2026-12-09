# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:16 p.m.
# Technique   reverse-linear-scan-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm maintains a running maximum while traversing the array in reverse, printing each element that exceeds the current maximum.
# Interview   Before: "How would you identify elements that are strictly greater than all elements to their right?" After: "By scanning the array from right to left and tracking the running maximum, we achieve an O(n) time complexity, ensuring we only print elements that establish a new peak."
# Pitfalls    (1) The code prints the last element unconditionally, which may be incorrect if the problem implies only elements strictly greater than all subsequent elements should be printed.  (2) The output format requires a specific prefix string that must match the problem statement exactly to pass automated tests.  (3) The loop range(n-2, -1, -1) correctly processes all elements except the last one, which is handled separately before the loop.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
m=l[n-1]
print("The Best Leaders are",m,end=' ')
for i in range(n-2,-1,-1):
    if m<l[i]:
        m=l[i]
        print(m,end=' ')
    
        
