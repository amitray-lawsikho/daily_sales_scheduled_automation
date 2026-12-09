# MTD Report Dec 1-8, 2026 — brief

Window: 1-8 Dec 2026 (last complete day; D = 31) · generated 09 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 2,558,957 (+15.7% vs Nov 1-8) · achievement 50% of pro-rated · enrollments 67 vs 48 · pending Rs 2,046,700  
  Same window earlier: Nov Rs 2,211,321 · Oct Rs 2,493,426 · Sep Rs 2,502,374 · Aug Rs 3,346,646 · Jul Rs 3,100,443 · Jun Rs 2,184,927

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 67 enrollments / 101 revenue rows = 66% — pass
- 2. Enrollments vs revenue direction: revenue x1.16, enrollments x1.40 — pass
- 3. Realisation per enrollment: Rs 38,193 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: none — days already in history match the workbook to the rupee
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 2,893 revenue rows · Rs 15,459,590 · 463 enrollments (462 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 27 IDs / 54 rows / Rs 2,326,972 (1 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 5 / Rs 9,060 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 1 row(s) / Rs 40,637
- Workbook last date: 2026-12-08 · history rows now 6,530

## NEW anomalies — questions for you
- **Likely double entry in Team Uzair:** Transaction ID **SBIN326342337304** appears twice on 8 Dec — Pratishta Yadav (Elite), Rs 60,300 each, same course (Independent Director bootcamp, 5-7 Dec), both *New enrollment*. Counted twice per the standing rule, so Team Uzair may be overstated by **Rs 60,300 and 1 enrollment**. Ask ops to delete the duplicate row? (the next run will restate automatically).
- Roster: Team Deepanshi targets now Rs 21,50,000 / 5 (was Rs 10,00,000 / 1); company targets Rs 3,84,00,000 / 82. Team Uzair unchanged.
- 1 *Lead Details not Available* row (Rs 40,637) counted as Direct.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-8 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
