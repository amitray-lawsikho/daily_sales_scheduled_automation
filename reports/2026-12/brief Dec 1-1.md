# MTD Report Dec 1-1, 2026 — brief

Window: 1-1 Dec 2026 (last complete day; D = 31) · generated 02 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 224,652 (+26.0% vs Nov 1-1) · achievement — of pro-rated · enrollments 6 vs 4 · pending Rs 0  
  Same window earlier: Nov Rs 178,317 · Oct Rs 341,059 · Sep Rs 256,994 · Aug Rs 83,931 · Jul Rs 333,915 · Jun Rs 316,857

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 6 enrollments / 10 revenue rows = 60% — pass
- 2. Enrollments vs revenue direction: revenue x1.26, enrollments x1.50 — pass
- 3. Realisation per enrollment: Rs 37,442 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 350 revenue rows · Rs 1,515,978 · 12 enrollments (12 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 3 IDs / 6 rows / Rs 245,317 (0 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 0 / Rs 0 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-01 · history rows now 6,323

## NEW anomalies — questions for you
- **December roster has no targets and no pending revenue loaded yet** (229 rows, all targets 0) — achievement %, pace flags and the pending KPI are suppressed until ops fills them in.
- 1 Dec: one fee stored as text (Rs 22,420, Direct) — parsed and included per the Oct rule.
- 1 Dec was a week-off on your schedule; Rs 15.16 lakh company revenue was still booked (Team Uzair Rs 2,24,652).

## Still open (defaults applied)
- Same-amount duplicate Transaction ID 631099243254 (Nov, Rahul Kumar); ID Closure - Chandan / ID Closures - Mudasir; Sreya / Siddhant verticals; 19 Nov Rs 55,800 owner; Team Karman Kaur July history not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-1 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
