# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/semester-maximum-score/problem?isFullScreen=true
# Problem     Semester Maximum Score
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:20 p.m.
# Technique   iterative-max-validation
# Time        O(N)
# Space       O(N)
# Insight     The algorithm processes semester marks sequentially, tracking a global invalidity flag to ensure all inputs are validated against the 0-100 range before outputting results.
# Interview   Before: "How would you handle invalid input ranges while calculating semester maximums?" After: "I would use a boolean flag to track invalid marks during the O(N) input traversal, ensuring that if any mark falls outside the 0-100 range, the program reports the error instead of displaying the maximums."
# Pitfalls    (1) Failing to account for the requirement that any mark outside the 0-100 range triggers an invalid message instead of the maximum.  (2) Incorrectly assuming the program should stop immediately upon encountering an invalid mark rather than processing all inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
semesters = int(input())
print("Enter no of semester:")
print(semesters)
subjects = []
for s in range(1, semesters + 1):
    print(f"Enter no of subjects in {s} semester:")
    n = int(input())
    print(n)
    subjects.append(n)

results = []
invalid = False

for s in range(1, semesters + 1):
    print(f"Marks obtained in semester {s}:")
    marks = []

    for i in range(subjects[s-1]):
        m = int(input())
        print(m)

        if m < 0 or m > 100:
            invalid = True

        marks.append(m)

    results.append(max(marks))

if invalid:
    print("You have entered invalid mark.")
else:
    for s in range(semesters):
        print(f"Maximum mark in {s+1} semester:{results[s]}")
        
        
        
