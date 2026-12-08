# MTD Report Dec 1-7, 2026 — brief

Window: 1-7 Dec 2026 (last complete day; D = 31) · generated 08 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 1,917,392 (-13.3% vs Nov 1-7) · achievement 43% of pro-rated · enrollments 51 vs 48 · pending Rs 1,742,100  
  Same window earlier: Nov Rs 2,211,321 · Oct Rs 2,055,295 · Sep Rs 1,999,228 · Aug Rs 2,998,077 · Jul Rs 2,344,386 · Jun Rs 1,904,674

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 51 enrollments / 79 revenue rows = 65% — pass
- 2. Enrollments vs revenue direction: revenue x0.87, enrollments x1.06 — pass
- 3. Realisation per enrollment: Rs 37,596 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: company revenue −Rs 44,840 / −1 enrollment (1 Dec row removed, outside Team Uzair) plus team moves (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 2,520 revenue rows · Rs 11,639,252 · 432 enrollments (432 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 22 IDs / 44 rows / Rs 1,882,834 (0 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 3 / Rs 5,900 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-07 · history rows now 6,483

## NEW anomalies — questions for you
- Restatement (**Team Uzair unchanged**): the 1 Dec row **Mayank (SA - Shivam), Rs 44,840, New enrollment** is no longer in the sheet — company revenue for Dec 1-6 is Rs 44,840 lower and enrollments −1. Deleted on purpose (refund/duplicate) or moved to another date?
- Moves (net zero): Dibya Shankar Jha's 2 & 4 Dec rows (Rs 1,65,864) moved from *SA - Shivam* to a new team **ID - Anmol** (Team Anmol); the 4 Dec *Lead Details not Available* row (Rs 20,300) is now Himanshi (Changemakers).
- Roster: 1 row removed (226 → 225), no target change.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-7 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
