# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q12/problem?isFullScreen=true
# Problem     Grading System
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:04 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
name = input()
m_1 = int(input())
m_2 = int(input())
m_3 = int(input())
m_4 = int(input())
m_5 = int(input())
tot = m_1 + m_2 + m_3 + m_4 + m_5
avg = tot / 5
print(f"Name of the Student:{name}")
print(f"Total Mark:{tot}")
print(f"Average Mark:{avg}")

if avg == 100:
    print("Grade Mark:S")
elif avg >= 90:
    print("Grade Mark:A")
elif avg >= 80:
    print("Grade Mark:B")
elif avg >= 70:
    print("Grade Mark:C")
elif avg >= 60:
    print("Grade Mark:D")
elif avg >= 50:
    print("Grade Mark:E")
else:
    print("Grade Mark:Fail")
