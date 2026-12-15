# MTD Report Dec 1-14, 2026 — brief

Window: 1-14 Dec 2026 (last complete day; D = 31) · generated 15 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 4,937,131 (+29.4% vs Nov 1-14) · achievement 53% of pro-rated · enrollments 117 vs 80 · pending Rs 2,151,640  
  Same window earlier: Nov Rs 3,814,490 · Oct Rs 4,672,108 · Sep Rs 4,753,567 · Aug Rs 7,197,853 · Jul Rs 6,423,609 · Jun Rs 5,777,278

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 117 enrollments / 187 revenue rows = 63% — pass
- 2. Enrollments vs revenue direction: revenue x1.29, enrollments x1.46 — pass
- 3. Realisation per enrollment: Rs 42,198 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: totals match to the rupee; 3-8 Dec rows re-attributed, incl. Rs 40,637 into Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 4,864 revenue rows · Rs 26,675,945 · 810 enrollments (809 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 36 IDs / 72 rows / Rs 3,050,438 (1 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 6 / Rs 9,330 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 1 row(s) / Rs 3,000
- Workbook last date: 2026-12-14 · history rows now 6,720

## NEW anomalies — questions for you
- **Scheduled runs for 10, 11 and 14 Dec did not reach the session** (the schedule fired today normally). This report covers Dec 1-14 in full, so no data is lost.
- **New Team Uzair team "US ACC-Counsellors"** (5 callers, no target). Shubham's 8 Dec Rs 42,780 / 1 enrollment moved there from US accounting closures - Sana. Revenue counts in Team Uzair's Rs 49,37,131 but not in achievement (no target). Also on the roster: *Corporate law trainees* (8) and *US accounting counselors - Sana* (12), both without targets. Should US ACC-Counsellors get a target, or be merged into an existing team?
- **Restatement into Team Uzair:** the 8 Dec *Lead Details not Available* row (Rs 40,637) is now **Anita Sharma** (Corporate law - Jyoti).
- **Team Uzair target is now Rs 2,03,50,000** (36 holders; was Rs 1,99,50,000 / 35). Company targets Rs 4,16,50,000 / 91: Team Mayur now loaded (Rs 34,50,000 / 10), Central team Rs 33,50,000 / 10, Anmol Rs 89,00,000 / 21, Darshan Rs 46,00,000 / 13, Deepanshi Rs 10,00,000 / 1.
- More Deepanshi → Central team moves (Shruti Sharma, Shivani Sharma; 3-8 Dec). Totals unchanged.
- **Still unresolved: likely double entry** SBIN326342337304 (8 Dec, Pratishta Yadav, Elite, Rs 60,300 ×2) — Team Uzair may be overstated by Rs 60,300 and 1 enrollment.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- 1 duplicate Transaction ID(s) carry the SAME amount on both rows — genuine two-course bookings or double entry? (counted per split-transaction rule)
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-14 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
