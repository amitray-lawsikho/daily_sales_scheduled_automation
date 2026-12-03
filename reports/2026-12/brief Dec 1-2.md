# MTD Report Dec 1-2, 2026 — brief

Window: 1-2 Dec 2026 (last complete day; D = 31) · generated 03 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 347,363 (-24.1% vs Nov 1-2) · achievement 27% of pro-rated · enrollments 13 vs 11 · pending Rs 0  
  Same window earlier: Nov Rs 457,903 · Oct Rs 500,180 · Sep Rs 677,141 · Aug Rs 271,089 · Jul Rs 804,812 · Jun Rs 533,938

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 13 enrollments / 17 revenue rows = 76% — pass
- 2. Enrollments vs revenue direction: revenue x0.76, enrollments x1.18 — pass
- 3. Realisation per enrollment: Rs 26,720 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 699 revenue rows · Rs 3,271,760 · 30 enrollments (30 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 8 IDs / 16 rows / Rs 687,439 (0 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 1 / Rs 1,310 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-02 · history rows now 6,352

## NEW anomalies — questions for you
- **December targets are now loaded**: Rs 2,55,50,000 across 50 holders company-wide; **Team Uzair Rs 1,99,50,000 across 35 holders** (Nov: Rs 2,08,00,000 / 38). Pending revenue is still not loaded (Rs 0). Confirm the targets are final?

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-2 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
