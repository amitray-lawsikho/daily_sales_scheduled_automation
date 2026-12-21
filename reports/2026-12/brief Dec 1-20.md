# MTD Report Dec 1-20, 2026 — brief

Window: 1-20 Dec 2026 (last complete day; D = 31) · generated 21 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 7,213,505 (+20.5% vs Nov 1-20) · achievement 55% of pro-rated · enrollments 161 vs 124 · pending Rs 1,915,440  
  Same window earlier: Nov Rs 5,985,274 · Oct Rs 6,835,629 · Sep Rs 7,999,467 · Aug Rs 10,638,943 · Jul Rs 9,933,754 · Jun Rs 9,495,874

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 161 enrollments / 269 revenue rows = 60% — pass
- 2. Enrollments vs revenue direction: revenue x1.21, enrollments x1.30 — pass
- 3. Realisation per enrollment: Rs 44,804 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: revenue matches to the rupee; one 14 Dec row attributed outside Team Uzair
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 7,823 revenue rows · Rs 38,355,567 · 1137 enrollments (1135 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 56 IDs / 112 rows / Rs 4,573,224 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 16 / Rs 34,630 — included
- Text-formatted fees: 2 (Rs 64,920) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-20 · history rows now 6,903

## NEW anomalies — questions for you
- 20 Dec: a fee stored as **text** ("42,500.44", Direct) — parsed and included per the Oct rule (2 such rows in December, Rs 64,920, both Direct; none in Team Uzair).
- 14 Dec: Rs 3,000 *Lead Details not Available* row attributed to Gagandeep Kaur Saluja (ID - Community, Team Garima), +1 enrollment. Team Uzair unchanged.

## Still open (raised before, defaults applied)
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-20 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
