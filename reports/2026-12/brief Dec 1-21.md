# MTD Report Dec 1-21, 2026 — brief

Window: 1-21 Dec 2026 (last complete day; D = 31) · generated 22 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 7,491,768 (+18.4% vs Nov 1-21) · achievement 54% of pro-rated · enrollments 168 vs 126 · pending Rs 1,965,840  
  Same window earlier: Nov Rs 6,325,214 · Oct Rs 7,575,221 · Sep Rs 8,680,852 · Aug Rs 11,264,869 · Jul Rs 10,658,305 · Jun Rs 9,621,536

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 168 enrollments / 281 revenue rows = 60% — pass
- 2. Enrollments vs revenue direction: revenue x1.18, enrollments x1.33 — pass
- 3. Realisation per enrollment: Rs 44,594 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 8,370 revenue rows · Rs 40,483,129 · 1204 enrollments (1202 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 59 IDs / 118 rows / Rs 4,816,302 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 18 / Rs 37,130 — included
- Text-formatted fees: 2 (Rs 64,920) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-21 · history rows now 6,936

## NEW anomalies — questions for you
- Roster: 24 rows added (240 → 264) with no Vertical assigned yet and **no target change** (Rs 4,13,00,000 / 89; Team Uzair Rs 2,03,50,000). Likely a new joiner batch not yet mapped; no revenue on them, so no effect on the report.

## Still open (raised before, defaults applied)
- 2 fee value(s) stored as text (Rs 64,920) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-21 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
