# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-the-number-of-vowels-2-1/problem?isFullScreen=true
# Problem     Count the Number of Vowels 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:29 p.m.
# Technique   linear-scan-vowel-check
# Time        O(N)
# Space       O(1)
# Insight     The algorithm iterates through each character of the input string and increments a counter whenever the character matches any of the ten defined uppercase or lowercase English vowels.
# Interview   Before: "How would you count vowels in a string?" After: "I iterate through the string once, checking each character against a set of vowels. This O(N) approach handles the 1000-character constraint efficiently by performing a constant-time check for each character."
# Pitfalls    (1) Failing to account for both uppercase and lowercase vowels as required by the problem statement.  (2) Assuming the input string contains only alphabetic characters, ignoring the possibility of digits or special characters.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT7
str1=input()
count=0
for i in range(len(str1)):
    if str1[i]=='a'or str1[i]=='e' or str1[i]=='i' or str1[i]=='o' or str1[i]=='u'or str1[i]=='A' or str1[i]=='E' or str1[i]=='I' or str1[i]=='O'or str1[i]=='U':
        count=count+1
print(count)
    

