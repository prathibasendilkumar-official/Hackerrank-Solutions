# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/semester-maximum-score/problem?isFullScreen=true
# Problem     Semester Maximum Score
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:20 p.m.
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
        
        
        
