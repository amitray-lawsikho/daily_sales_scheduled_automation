# MTD Report Nov 1-28, 2026 — brief

Window: 1-28 Nov 2026 (last complete day; D = 30) · generated 29 Nov 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 9,301,718 (-15.8% vs Oct 1-28) · achievement 48% of pro-rated · enrollments 193 vs 233 · pending Rs 1,574,353  
  Same window earlier: Oct Rs 11,049,953 · Sep Rs 13,206,467 · Aug Rs 15,223,071 · Jul Rs 16,482,932 · Jun Rs 14,625,154

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 193 enrollments / 301 revenue rows = 64% — pass
- 2. Enrollments vs revenue direction: revenue x0.84, enrollments x0.83 — pass
- 3. Realisation per enrollment: Rs 48,195 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 9,302 revenue rows · Rs 50,315,989 · 1332 enrollments (1332 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 70 IDs / 141 rows / Rs 6,018,316 (1 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 11 / Rs 5,060 — included
- Text-formatted fees: 3 (Rs 44,427) — parsed and included
- Lead Details not Available → Direct: 2 row(s) / Rs 94,363
- Workbook last date: 2026-11-28 · history rows now 6,220

## NEW anomalies — questions for you
- none

## Still open (raised before, defaults applied)
- 3 fee value(s) stored as text (Rs 44,427) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- 1 duplicate Transaction ID(s) carry the SAME amount on both rows — genuine two-course bookings or double entry? (counted per split-transaction rule)
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-11/MTD Report Nov 1-28 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
