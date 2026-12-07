# MTD Report Dec 1-6, 2026 — brief

Window: 1-6 Dec 2026 (last complete day; D = 31) · generated 07 Dec 2026 · playbook v6 / policy v9 (Team Uzair default)

## Headline
- **Team Uzair**: Rs 1,609,783 (-18.2% vs Nov 1-6) · achievement 42% of pro-rated · enrollments 42 vs 44 · pending Rs 1,697,400  
  Same window earlier: Nov Rs 1,968,397 · Oct Rs 1,478,628 · Sep Rs 1,505,458 · Aug Rs 2,285,869 · Jul Rs 2,061,410 · Jun Rs 1,743,555

## Sanity checks
**Team Uzair**
- 1. Enrollment plausibility: 42 enrollments / 66 revenue rows = 64% — pass
- 2. Enrollments vs revenue direction: revenue x0.82, enrollments x0.95 — pass
- 3. Realisation per enrollment: Rs 38,328 in band — pass
- 5. Roll-up (teams = verticals = segment, revenue and enrollments): exact
**All segments**
- 4. Restatement check: totals match to the rupee; 2-3 Dec rows moved between teams outside Team Uzair (see below)
- 6. Formula errors: n/a (no xlsx in default policy)

## Data quality (whole workbook window)
- 2,081 revenue rows · Rs 8,795,299 · 317 enrollments (317 unique txn IDs) · negatives: 0
- Duplicate Transaction IDs: 14 IDs / 28 rows / Rs 1,192,057 (0 same-amount) — counted per split-transaction rule
- Convenience/Hardcopy rows: 3 / Rs 5,900 — included
- Text-formatted fees: 1 (Rs 22,420) — parsed and included
- Lead Details not Available → Direct: 1 row(s) / Rs 20,300
- Workbook last date: 2026-12-06 · history rows now 6,449

## NEW anomalies — questions for you
- **New vertical "Central team"** on the December roster: teams *US accounting - Central team* (3 callers) and *Indore office sales team* (4), Rs 23,00,000 of target / 7 holders. Callers moved in from Team Deepanshi (Aishwarya Popli, Mukund Khandelwal) and Sreya (Atharv Rathore). It is outside all three segments today — should Central team count in **Sales Teams** (with Uzair/Deepanshi/Darshan)? Team Uzair not affected.
- Restatement of 2-3 Dec (totals unchanged; Team Uzair unchanged): the moves above, plus *Arbitration - Community Manager* → *Arbitration - Community* (Disha Mittal) and *Academic Writing* → *Academic writing* (case only, vertical Siddhant).
- Removed team *ID - Community - Sales* (Sreya) — Rs 5,000 of history can't be re-homed; not reported. Sreya no longer carries a target.
- Targets now Rs 3,72,50,000 / 78: Uzair Rs 1,99,50,000 / 35 (unchanged), Anmol Rs 94,00,000 / 22, Darshan Rs 46,00,000 / 13 (was Rs 52,00,000 / 14), Central team Rs 23,00,000 / 7, Deepanshi Rs 10,00,000 / 1. Team Mayur still has no December target.
- 1 *Lead Details not Available* row (Rs 20,300) counted as Direct.

## Still open (raised before, defaults applied)
- 1 fee value(s) stored as text (Rs 22,420) — parsed and INCLUDED per the Oct rule; ops may want to fix at source.
- Removed team **Team Karman Kaur** (Team Karman Kaur) has Rs 52,135 in history that cannot be re-homed (no live roster team for its callers) — it is not reported.

## Files
- `reports/2026-12/MTD Report Dec 1-6 - Team Uzair.pdf`
- `data/revenue_history.csv` (updated)
