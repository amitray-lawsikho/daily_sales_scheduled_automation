# MTD Report Dec 1-17, 2026 — brief

Window: 1-17 Dec 2026 (last complete day; D = 31) · generated 18 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 6,406,990 (+27.3% vs Nov 1-17) · achievement 57% of pro-rated · enrollments 143 vs 100 · pending Rs 1,804,290  
  Same window earlier: Nov Rs 5,033,284 · Oct Rs 6,166,508 · Sep Rs 6,784,112 · Aug Rs 8,771,283 · Jul Rs 8,456,160 · Jun Rs 8,067,373

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 143 enrollments / 235 revenue rows = 61% — pass
- 2. Enrollments vs revenue direction: revenue x1.27, enrollments x1.43 — pass
- 3. Realisation per enrollment: Rs 44,804 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 6,396 revenue rows · Rs 34,329,484 · 866 enrollments (864 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 48 IDs / 96 rows / Rs 3,953,257 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 14 / Rs 29,530 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 1 row(s) / Rs 3,000
- Workbook last date: 2026-12-17 · history rows now 6,831

## NEW anomalies — questions for you
- none

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-17 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
