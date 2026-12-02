# MTD Report Nov 1-30, 2026 — brief

Window: 1-30 Nov 2026 (last complete day; D = 30) · generated 02 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 10,541,477 (-16.0% vs Oct 1-30) · achievement 51% of pro-rated · enrollments 209 vs 256 · pending Rs 982,000  
  Same window earlier: Oct Rs 12,553,477 · Sep Rs 14,895,172 · Aug Rs 16,637,786 · Jul Rs 18,569,731 · Jun Rs 16,054,382

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 209 enrollments / 333 revenue rows = 63% — pass
- 2. Enrollments vs revenue direction: revenue x0.84, enrollments x0.82 — pass
- 3. Realisation per enrollment: Rs 50,438 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: company revenue +Rs 0.70 (rounding); caller moves inside Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 10,210 revenue rows · Rs 56,294,077 · 1584 enrollments (1584 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 80 IDs / 161 rows / Rs 6,858,191 (1 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 12 / Rs 13,230 — included
- Text-formatted fees: 3 (Rs 44,427) — parsed and included
- Lead Details not Available → Direct: 0 row(s) / Rs 0
- Workbook last date: 2026-11-30 · history rows now 6,296

## NEW anomalies — questions for you
- Month close restatement **inside Team Uzair** (team total unchanged): Rs 74,663 and 1 enrollment on 4, 10 and 14 Nov moved from **Anas Tamim** to **Rashi Bindal** (both Corporate law - Anas) — Rashi Bindal finishes at 124% of target.
- 27 Nov Rahul Kumar (SA - Aditya): +Rs 0.70 rounding correction.

## Still open (raised before, defaults applied)
- 3 fee value(s) stored as text (Rs 44,427) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- 1 duplicate Transaction ID(s) carry the SAME amount on both rows — genuine two-course bookings or double entry? (counted per split-transaction rule)
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-11/MTD Report Nov 1-30 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
