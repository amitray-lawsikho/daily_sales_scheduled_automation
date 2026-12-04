# MTD Report Dec 1-3, 2026 — brief

Window: 1-3 Dec 2026 (last complete day; D = 31) · generated 04 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 857,386 (-10.8% vs Nov 1-3) · achievement 44% of pro-rated · enrollments 20 vs 19 · pending Rs 1,235,000  
  Same window earlier: Nov Rs 961,449 · Oct Rs 500,180 · Sep Rs 900,334 · Aug Rs 594,862 · Jul Rs 1,306,559 · Jun Rs 730,413

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 20 enrollments / 33 revenue rows = 61% — pass
- 2. Enrollments vs revenue direction: revenue x0.89, enrollments x1.05 — pass
- 3. Realisation per enrollment: Rs 42,869 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 1,038 revenue rows · Rs 5,055,477 · 50 enrollments (50 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 8 IDs / 16 rows / Rs 687,439 (0 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 2 / Rs 1,580 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-03 · history rows now 6,387

## NEW anomalies — questions for you
- Roster: December targets still filling in — Team Anmol Rs 94,00,000 / 22 holders newly loaded (total now Rs 3,49,50,000 / 72: Uzair Rs 1,99,50,000 / 35 unchanged, Darshan Rs 52,00,000 / 14, Sreya Rs 4,00,000). Team Deepanshi and Team Mayur have no December targets yet. **Pending revenue is now loaded** (Team Uzair Rs 12,35,000).

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-3 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
