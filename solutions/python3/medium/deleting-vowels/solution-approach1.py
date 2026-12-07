# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/deleting-vowels/problem?isFullScreen=true
# Problem     Deleting-Vowels
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:53 p.m.
# Technique   linear-scan-conditional-print
# Time        O(N)
# Space       O(1)
# Insight     The program iterates through the input string and prints only characters that are not lowercase vowels.
# Interview   Before: "How would you remove vowels from a string?" After: "I would iterate through the string and print non-vowel characters, achieving O(N) time complexity and O(1) auxiliary space, ensuring all lowercase vowels are excluded as required."
# Pitfalls    (1) The code fails to handle uppercase vowels because it only checks for lowercase 'a', 'e', 'i', 'o', and 'u'.  (2) The use of print with end='' may cause issues if the environment expects a single string return rather than character-by-character output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str1=input()
for i in range(len(str1)):
    if str1[i]=='a' or str1[i]=='e' or str1[i]=='i' or str1[i]=='o' or str1[i]=='u':
        continue
    else:
        print(str1[i],end='')
