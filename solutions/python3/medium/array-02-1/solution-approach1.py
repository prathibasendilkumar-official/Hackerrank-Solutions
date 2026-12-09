# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:32 p.m.
# Technique   linear-scan-perfect-square-check
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input list once, identifying perfect squares by verifying if the square of the integer square root equals the original element.
# Interview   Before: "How would you identify and aggregate perfect squares in an array?" After: "I iterate through the array in O(n) time, using math.sqrt to check each element. This approach efficiently handles the O(n) space requirement for storing the input list while calculating the count and sum in a single pass."
# Pitfalls    (1) The code assumes all input elements are non-negative, as math.sqrt raises a ValueError for negative numbers.  (2) The implementation prints values directly during the loop, which may fail if the output format requires specific spacing or trailing whitespace handling.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
l=list(map(int,input().split()))
count,total=0,0
print("The Perfect Square Values are",end=' ')
for i in l:
    if math.floor(math.sqrt(i))**2==i:
        print(i,end=' ')
        count+=1
        total+=i
print()
print(f"The Number of Perfect Squares are {count}")
print(f"The Sum of Perfect Square is {total}")
