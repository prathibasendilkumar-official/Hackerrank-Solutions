# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/student-profile-formatter/problem?isFullScreen=true
# Problem     Student Profile Formatter
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:33 p.m.
# ──────────────────────────────────────────────────

roll_no, cgpa, section, name, address = input().split(maxsplit=4)

cgpa = int(float(cgpa) * 10) / 10

print(f"[TAG-{roll_no}-{section}] {name}: {address} (${cgpa:.1f})")
