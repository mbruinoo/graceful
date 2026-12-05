# Lab notebook: stems ending in hubs

Goal (set by the author, 5 Dec 2026): a build a person can follow for the family that broke every earlier rule,
`S(K,A,M)` = a centre with `K` stems, each a path of `A` vertices whose last vertex (the hub) carries `M` leaves;
`n = 1 + K(A+M)`. Labels here are `0..m`, `m = n-1` (add 1 for README labels).

Nothing here is refereed. Status words as in CLAUDE.md; "Proved" in this file means "argument written, awaiting referees".

What is already known in the repo:
* `A = 1` is diameter 4: the first panel's equal-hub theorem gives a growth placement of `S(K,1,M)` when `M >= K-2`
  (see `../comb/REPORT.txt`, section "Many small equal hubs"). Conjecture F33 is a separate question there.
* `A >= 2`: no construction. Twenty trees of this kind (66-99 vertices) are undecided for F33 (README section 19).

## Budget (the author's readings; the session cannot see the meter)
* 2026-12-05 18:30 UTC: 3% of the weekly limit used, 4% of the Fable allowance (Fable is capped at half the weekly
  limit). Resets Thursday 2:00 AM (author's local time). Target: 70-80% of the weekly limit by reset, not more.
* RUN CAP (author's instruction, 5 Dec: "cap the runs so it can't overshoot 75%"): **20 runs** per week.
  **Runs used this week: 3** (unit 1; unit 2 = four Opus helpers launched by hand on 5 Dec, counted as two runs). At 20 the unit disables the scheduled task and does nothing else.
  Why 20: the cost of a unit is not measured yet. Everything done on 5 Dec up to the reading (about two units'
  worth) cost 3%, so a unit with three Opus helpers is assumed to cost at most 3.5%: 3% + 20 x 3.5% = 73%.
  This is an estimate, not a measurement; a second reading replaces it.
* Pace: every 5 hours, so the 20 runs spread over the days to the reset.
* When the author gives a new reading: record it here, work out the measured cost per run, and reset the cap so the
  projection stays under 75%. If a reading shows 75% or more overall, or 45% or more of Fable, disable the task.
* The author's page for this work: web/coordination.html (published; update its data block every unit).

## 2026-12-05, unit 1: A = 2, a forced opening and what is left

Tree `S(K,2,M)`: centre, K mids, K hubs, KM leaves; `m = K(M+2)`.

Opening (longest first, one fresh vertex per bracket, every step forced once hub0 is at 0 with all leaves on top):
hub0 at 0; its leaves at `m, m-1, .., m-M+1`; its mid at `m-M`; the centre at 1; the next mid at `m-M-1`.

Two searches from there (complete depth-first, so "none" means none with that opening):

`stem2.py K M` — the other mids as a solid block `m-M-1, .., m-M-K+1`, then a comb-like puzzle on cells
`2..N+1` and lengths `1..N`, `N = (K-1)(M+1)`: hub j at cell `h_j` hangs from mid `y_j`, leaves at `h_j ± u`.

    K=2: found for M=1..6 (hub at 2, leaves 3..M+2: trivial)
    K=3: found only for M=3 (M=1,2,4,5,6: none)
    K=4: found for M=1,3,5; none for M=2,4,6
    K=5: found for M=1..6

`stem2b.py K M` — mids interleaved freely with the other brackets (same forced opening):

    K=3: none for M=1,2,4,5,6,7,8
    K=4: found for M=2,4,6, and the three solutions look like one pattern:
         M=2: (mid 13, hub 3, leaves 8 11) (12, 5, 6 9) (10, 4, 2 7)
         M=4: (19, 3, 10 12 14 17) (18, 5, 6 11 13 15) (16, 4, 2 7 8 9)
         M=6: (25, 3, 12 14 16 18 20 23) (24, 5, 6 13 15 17 19 21) (22, 4, 2 7 8 9 10 11)
    K=6: found for M=1..4;  K=7: M=3 found, M=2 hit the 3,000,000-node cap (undecided)

Parity remark (derived by hand, agrees with every line above; not refereed). In the block puzzle, count lengths
mod 2: `sum of lengths = sum y_j + (M+1) sum h_j + sum leaf cells (mod 2)`, and cells `2..N+1` are hubs plus leaves, so
`sum y_j + M * sum h_j + N` must be even. For even `M` this is a condition on the opening alone
(`sum y_j + N` even); it fails for K=3 and K=4 with M even, which is why the block opening finds nothing there.

Dead end recorded: with hub0 at 0 and all its leaves on top, K=3 has no build for M <= 8 except M=3. K=3 needs a
different opening (this matches README section 11: three arms of length 2 need three runs when M is odd).

## Next
1. K=4, even M: write the pattern above as a closed form in M, check it by program for M up to 60, then write the
   argument. Same for K=4 odd M and K=5 from `stem2.py` output (print more solutions, look for the regular one).
2. K=3: find which openings work. Run a full growth search on S(3,2,M), M=1..6, list the solutions by where the
   centre, mids and hubs sit, and pick the most regular.
3. General K: is there one opening that works for all K >= 4, with a rule depending on parities of K and M?
   Use the parity remark to predict which openings can work before searching.
4. Check whether the builds found obey rule 33 (`../folds/verify_rule.py`); if not, which step type breaks it.
5. Only after 1-3: A = 3 and beyond.
