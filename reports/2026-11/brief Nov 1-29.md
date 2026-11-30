# MTD Report Nov 1-29, 2026 — brief

Window: 1-29 Nov 2026 (last complete day; D = 30) · generated 30 Nov 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 9,717,251 (-17.4% vs Oct 1-29) · achievement 48% of pro-rated · enrollments 198 vs 247 · pending Rs 1,404,952  
  Same window earlier: Oct Rs 11,758,370 · Sep Rs 14,349,368 · Aug Rs 15,693,922 · Jul Rs 17,133,473 · Jun Rs 15,215,713

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 198 enrollments / 311 revenue rows = 64% — pass
- 2. Enrollments vs revenue direction: revenue x0.83, enrollments x0.80 — pass
- 3. Realisation per enrollment: Rs 49,077 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: revenue matches to the rupee; 28 Nov rows attributed outside Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 9,795 revenue rows · Rs 52,175,787 · 1516 enrollments (1516 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 71 IDs / 143 rows / Rs 6,095,041 (1 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 12 / Rs 13,230 — included
- Text-formatted fees: 3 (Rs 44,427) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-11-29 · history rows now 6,253

## NEW anomalies — questions for you
- Restatement of 28 Nov (revenue unchanged; **Team Uzair unchanged**): the 2 *Lead Details not Available* rows (Rs 94,363) are now Bhumika Bhatt (US accounting closures - Deepanshi, Rs 52,025, +1 enrollment) and Prawal Singh (Changemakers, Rs 42,338).
- FYI: 29 Nov had 126 bootcamp seat bookings (Bootcamp - Direct, Rs 3,77,975) and 41 Direct enrollments — outside all segments.

## Still open (raised before, defaults applied)
- 3 fee value(s) stored as text (Rs 44,427) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- 1 duplicate Transaction ID(s) carry the SAME amount on both rows — genuine two-course bookings or double entry? (counted per split-transaction rule)
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-11/MTD Report Nov 1-29 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
