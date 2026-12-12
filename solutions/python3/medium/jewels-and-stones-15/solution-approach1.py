# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/jewels-and-stones-15/problem?isFullScreen=true
# Problem     Jewels and stones 15
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 01:47 p.m.
# Technique   hash-set-membership-check
# Time        O(J + S)
# Space       O(J)
# Insight     The algorithm iterates through each stone and checks its existence within the set of jewels to maintain a running count of matching types.
# Interview   Before: "I would compare every stone against every jewel using nested loops." After: "By converting the jewels string into a set, I achieve O(J + S) time complexity, which is optimal given the constraints where J and S are up to 50 characters."
# Pitfalls    (1) Failing to account for case sensitivity, as the problem explicitly states 'a' and 'A' are different types.  (2) Assuming the input strings might contain non-English characters, which contradicts the problem constraints.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
jewels = input().strip()
stones = input().strip()
count = 0
for s in stones:
    if s in jewels:
        count += 1

print(count)
