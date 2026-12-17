# MTD Report Dec 1-16, 2026 — brief

Window: 1-16 Dec 2026 (last complete day; D = 31) · generated 17 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 5,872,024 (+25.3% vs Nov 1-16) · achievement 56% of pro-rated · enrollments 135 vs 92 · pending Rs 1,966,890  
  Same window earlier: Nov Rs 4,685,005 · Oct Rs 5,792,111 · Sep Rs 6,106,930 · Aug Rs 7,558,964 · Jul Rs 7,901,662 · Jun Rs 7,576,411

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 135 enrollments / 220 revenue rows = 61% — pass
- 2. Enrollments vs revenue direction: revenue x1.25, enrollments x1.47 — pass
- 3. Realisation per enrollment: Rs 43,496 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: company revenue matches to the rupee; 15 Dec rows attributed, incl. Rs 43,177 + 2 enrollments into Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 5,763 revenue rows · Rs 31,893,632 · 848 enrollments (846 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 44 IDs / 88 rows / Rs 3,649,612 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 11 / Rs 11,450 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 1 row(s) / Rs 3,000
- Workbook last date: 2026-12-16 · history rows now 6,797

## NEW anomalies — questions for you
- Restatement **into Team Uzair** (15 Dec): Rs 43,177 + 1 enrollment from a *Lead Details not Available* row now with **Anita Sharma** (Corporate law - Jyoti); **Suhail Showkat** (Elite) row gained a New enrollment flag. The rest of that Rs 90,292 row went to Nikita Agarwal (Women ai, Rs 47,115).
- Roster: **Abhishek Yadav** and **Mohammad Zain Khan** (US accounting - Central team) now *Resigned* (−Rs 3,50,000). Company targets Rs 4,13,00,000 / 89; Team Uzair unchanged at Rs 2,03,50,000.
- **Still unresolved: two likely double entries in Elite** — SBIN326342337304 (Pratishta Yadav, Rs 60,300 ×2) and pay_UCFyTeQX5e3Zsi (Piyush Singh, Rs 1,500 ×2). Team Uzair may be overstated by Rs 61,800 / 2 enrollments.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- 2 duplicate Transaction ID(s) carry the SAME amount on both rows — genuine two-course bookings or double entry? (counted per split-transaction rule)
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-16 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
