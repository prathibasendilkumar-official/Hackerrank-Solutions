# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reorder-list-7-1/problem?isFullScreen=true
# Problem     Reorder List 7
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:42 p.m.
# Technique   two-pointers-list-reconstruction
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates from both ends of the list simultaneously, appending elements to a new list until the pointers meet or cross in the middle.
# Interview   Before: "How would you reorder the list to interleave elements from the front and back?" After: "I used a two-pointer approach with O(n) time and O(n) space to collect elements from both ends, ensuring the middle element is handled correctly when n is odd."
# Pitfalls    (1) The membership check 'if x in new' creates an O(n) operation inside the loop, resulting in O(n^2) total time complexity for large inputs.  (2) The logic fails to handle duplicate values correctly because 'if x in new' triggers a premature break if the list contains repeating numbers.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
lst=list(map(int,input().split()))
print("Reorder List is:")
new=[]
for i in range(math.ceil(n/2)):
    new.append(lst[i])
    x=(lst[n-i-1])
    if x in new:
        break
    else:
        new.append(x)
print(new)
