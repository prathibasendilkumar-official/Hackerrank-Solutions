# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/difference-of-the-character/problem?isFullScreen=true
# Problem     Difference of the character
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:02 p.m.
# Technique   linear-scan-frequency-counting
# Time        O(N)
# Space       O(1)
# Insight     The algorithm calculates the absolute difference between the counts of '*' and '#' characters and formats the output string based on the parity of that difference.
# Interview   Before: "How would you determine the imbalance between two character types in a string?" After: "I iterate through the string once in O(N) time to count occurrences, then compute the absolute difference. The output formatting requires specific padding based on whether the difference is even or odd, ensuring O(1) auxiliary space usage."
# Pitfalls    (1) The output format requires specific zero-padding (02d for even, 03d for odd) which is easily missed if not strictly following the sample output requirements.  (2) The problem statement implies a specific string format for the output that must be printed exactly as 'The Difference of the character in the given string: ' followed by the value.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str1=input()
star=0
hashs=0
for i in range(len(str1)):
    if str1[i]=='*':
        star=star+1
    else:
        hashs=hashs+1
diff=abs(star-hashs)
if diff%2==0:
    print(f"The Difference of the character in the given string: {diff:02d}")
else:
    print(f"The Difference of the character in the given string: {diff:03d}")
    
    
