# MTD Report Dec 1-22, 2026 — brief

Window: 1-22 Dec 2026 (last complete day; D = 31) · generated 23 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 8,063,511 (+25.6% vs Nov 1-22) · achievement 56% of pro-rated · enrollments 175 vs 131 · pending Rs 1,543,740  
  Same window earlier: Nov Rs 6,421,583 · Oct Rs 8,287,758 · Sep Rs 9,530,053 · Aug Rs 11,825,774 · Jul Rs 11,641,203 · Jun Rs 10,313,382

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 175 enrollments / 296 revenue rows = 59% — pass
- 2. Enrollments vs revenue direction: revenue x1.26, enrollments x1.34 — pass
- 3. Realisation per enrollment: Rs 46,077 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 9,004 revenue rows · Rs 43,477,624 · 1221 enrollments (1219 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 65 IDs / 130 rows / Rs 5,301,636 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 21 / Rs 42,280 — included
- Text-formatted fees: 2 (Rs 64,920) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-12-22 · history rows now 6,974

## NEW anomalies — questions for you
- Roster: 2 more rows added (264 → 266), **no target change** (Rs 4,13,00,000 / 89). No effect on the report.

## Still open (raised before, defaults applied)
- 2 fee value(s) stored as text (Rs 64,920) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-22 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
