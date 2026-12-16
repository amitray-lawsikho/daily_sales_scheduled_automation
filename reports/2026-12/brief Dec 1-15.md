# MTD Report Dec 1-15, 2026 — brief

Window: 1-15 Dec 2026 (last complete day; D = 31) · generated 16 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 5,475,469 (+42.7% vs Nov 1-15) · achievement 56% of pro-rated · enrollments 122 vs 82 · pending Rs 2,210,640  
  Same window earlier: Nov Rs 3,838,288 · Oct Rs 5,429,207 · Sep Rs 5,438,773 · Aug Rs 7,441,268 · Jul Rs 7,078,096 · Jun Rs 6,600,624

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 122 enrollments / 202 revenue rows = 60% — pass
- 2. Enrollments vs revenue direction: revenue x1.43, enrollments x1.49 — pass
- 3. Realisation per enrollment: Rs 44,881 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: totals match to the rupee; rows re-attributed incl. Rs 42,780 out of Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 5,385 revenue rows · Rs 29,753,793 · 826 enrollments (824 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 40 IDs / 80 rows / Rs 3,300,289 (2 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 10 / Rs 11,180 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 3 row(s) / Rs 93,292
- Workbook last date: 2026-12-15 · history rows now 6,759

## NEW anomalies — questions for you
- **Two likely double entries in Team Uzair (Elite)**, both counted per the standing rule: SBIN326342337304 (8 Dec, Pratishta Yadav, Rs 60,300 ×2) and **new** pay_UCFyTeQX5e3Zsi (15 Dec, Piyush Singh, Rs 1,500 ×2), both *New enrollment*. Team Uzair may be overstated by **Rs 61,800 and 2 enrollments**. Ask ops to delete the duplicate rows?
- Restatement **out of Team Uzair**: Shubham's 8 Dec Rs 42,780 / 1 enrollment moved from *US ACC-Counsellors* (Team Uzair) to **US accounting - Closures OJT** (Central team). Team Uzair Dec 1-14 is now Rs 48,94,351.
- Vertical **Siddhant renamed "Gurgaon sales team"** (team *Academic writing*: Abhishek Sarangi, Jyoti Kumari; 3-13 Dec moves, totals unchanged). Outside all segments.
- 3 *Lead Details not Available* rows (Rs 93,292) counted as Direct.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **ID - Community - Sales** (Sreya) has Rs 5,000 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-15 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
