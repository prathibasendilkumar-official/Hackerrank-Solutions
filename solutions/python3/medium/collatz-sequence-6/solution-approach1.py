# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/collatz-sequence-6/problem?isFullScreen=true
# Problem     Collatz Sequence 6
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 02:06 p.m.
# Technique   iterative-collatz-simulation
# Time        O(L) where L is the sequence length
# Space       O(1)
# Insight     The algorithm iteratively applies the Collatz transformation rules to the input integer until it reaches one, tracking the total number of transformations performed.
# Interview   Before: "How would you generate the Collatz sequence for a given integer?" After: "I would use a while loop to apply the parity-based transformation rules until the value reaches one, resulting in O(L) time complexity where L is the sequence length."
# Pitfalls    (1) Failing to print the initial number before starting the transformation loop.  (2) Incorrectly formatting the final count output as required by the problem statement.  (3) Using integer division instead of standard division, which is necessary to maintain integer values throughout the sequence.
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
