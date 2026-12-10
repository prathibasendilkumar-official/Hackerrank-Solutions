# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/k-target/problem?isFullScreen=true
# Problem     K Target
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:38 p.m.
# Technique   linear-scan-frequency-counter
# Time        O(N)
# Space       O(N)
# Insight     The algorithm counts occurrences of the target value and outputs the count decremented by one if the target exists, or negative one otherwise.
# Interview   Before: "How would you count occurrences of K in an array?" After: "I would iterate through the list once to track the frequency in O(N) time and O(N) space, then return count minus one if found, or negative one if the target is absent."
# Pitfalls    (1) The implementation prints count minus one instead of the actual frequency, which contradicts the standard definition of repetition count.  (2) The code fails to handle cases where the target appears exactly once, as it outputs zero instead of one.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n, k = map(int, input().split())
l = list(map(int, input().split()))
def fun():
    count = 0
    for i in l:
        if i == k:
            count += 1
    if count > 0:
        print(count-1)
    else:
        print(-1)

fun()
