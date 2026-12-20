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
* 2026-12-05 19:50 UTC: 4% of the weekly limit, 5% of the Fable allowance. Between the two readings (80 minutes:
  unit 2 with four Opus helpers, three pages, many replies; counted as about 3 runs) the meter moved 1 point.
  Measured cost: about 0.3-0.5% of the weekly limit per run; taken as at most 0.7% to allow for rounding.
  (The author's screen also shows a separate weekly promotional credit, partly used. Whether these sessions draw on
  it is not known here; if they do, the plan meter understates the work done. Ask the author if it matters.)
* 2026-12-06 about 19:20 UTC (author's screenshot): 27% of the weekly limit, 19% on the Fable bar, after 35 runs.
  Since the 19:50 reading on 5 Dec: 23 points over about 32 runs = about 0.72% per run (Fable bar about 0.44 per run).
  Projection at the cap of 90 runs: about 67% weekly, about 43% on the Fable bar. Cap left at 90 unless the author raises it.
* RUN CAP (author, 5 Dec: "cap the runs so it can't overshoot 75%"): **90 runs** per week.
  (Superseded 17 Dec, see the next bullet.)
* NEW WEEK, author's direction 17 Dec 2026 (screenshot: fresh week, 4% of the weekly limit used, 7% of the Fable limit; resets Dec 24, 2:00 AM):
  keep 20% of the weekly limit free for the author's other work (soft ceiling: 80% used), harder ceiling 85%, hard ceiling 90%. Going into extra
  usage credits is tolerable but not wanted. No fixed run count was given; the run cap below is this notebook's proxy for the soft ceiling.
  Proxy: about 0.7% per run (measured 5-7 Dec), so 4% + 100 x 0.7% = 74%, leaving margin for chat turns outside scheduled runs. **RUN CAP: 100.**
  At the cap: disable the task, ask the author for a meter reading, and continue only if the reading is under 80%.
  Any reading at 85% or more: stop helpers and the task at once.
  **Runs used this week: 4** (units 1-2 = 3; unit 3 = six helpers launched by hand at 19:50 on 5 Dec, counted as 4; +1 for the tutor session started 20:03 on 5 Dec).
  At 90 the unit disables the scheduled task and does nothing else. 4% + 90 x 0.7% = 67%.
* Pace: every hour (the shortest interval allowed), about 100 hours to the reset.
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

## 2026-12-05, unit 2: closed forms for four and five stems of length 2

**Theorem K4 (argument written, awaiting referees).** For every `M >= 1` the tree `S(4,2,M)` (`m = 4M+8`) has the
growth placement: hub0 = 0, its leaves `3M+9..4M+8`, its mid `3M+8`, centre 1, and the other stems (mid, hub, leaves)

    (3M+7, 3, {8, 11, .., 3M+5})    (3M+6, 5, {6, 9, .., 3M+3})    (3M+4, 4, {2} and {7, 10, .., 3M+1}).

**Theorem K5 (argument written, awaiting referees).** For every `M >= 1` the tree `S(5,2,M)` (`m = 5M+10`) has the
growth placement: hub0 = 0, its leaves `4M+11..5M+10`, its mid `4M+10`, centre 1, and

    (4M+9, 8, {9, 13, .., 4M+5})  (4M+8, 4, {6, 10, .., 4M+2})  (4M+7, 5, {2} and {12, 16, .., 4M+4})  (4M+6, 3, {7, 11, .., 4M+3}).

Picture: the hubs sit side by side near the bottom and deal the middle cells round-robin (every third cell for four
stems, every fourth for five); one short bracket and one mid fill the holes the deal leaves.

Argument (helper's, using README Theorem 7: rooted at label 0, lengths strictly decrease away from the root):
labels are a permutation by residues mod 3 (resp. 4); lengths are 1..m once by the same residues; the decrease is a
list of inequalities. Full text is in the helper's hand-back (session transcript, 5 Dec); to be copied into
`../explore/k45/REPORT.md` and given to two referees.

Checks: helper's checker `../explore/k45/check.py`, M = 1..200; the coordinator's own separate checker (definition
only, no shared code), M = 1..500, both formulas pass. Each formula's labelling appears in the exhaustive lists for
small M. Not found in this repo; not yet checked against the literature.

Also found: a second K=4 family for even M (the stem2b pattern) and a second K=5 family with the mids reassigned.
Lead for general K: at K=6 the search shows step-5 round-robin builds with the mids as a solid block, e.g. M=4:
(31,6,{3,16,21,26}) (30,8,{9,14,19,24}) (29,5,{10,12,17,22}) (28,7,{11,15,20,25}) (27,4,{2,13,18,23}).

Helpers still running at the time of writing: the build game, three stems, longer stems.

## 2026-12-05, unit 2 (continued): three stems, and the build game over all trees

Helper reports saved verbatim: `../explore/k45/REPORT.md`, `../explore/k3/REPORT.md`, `../explore/game/REPORT.md`.

**Theorem K3 (argument written, awaiting referees).** Every `S(3,2,M)`, `M >= 2`, has a growth placement (`m = 3M+6`):
centre 0; (mid m, hub 2, leaves {6, 8, .., 2M+2} and m-4); (mid m-1, hub 3, leaves 1, {2M+4, .., 3M+1} and m-2);
(mid m-3, hub 4, leaves {5, 7, .., 2M+3}). Hubs side by side on 2, 3, 4; hubs 4 and 2 deal the cells alternately.
(M = 1 has 8 growth placements by search.) Coordinator's own checker: passes M = 2..500, never more than 3 runs.

**Rule E (argument written, awaiting referees).** For even M, a one-run build: the natural opening with one leaf of
the hub at 0 moved to the middle cell `x = M/2 + 2`. Coordinator's checker: passes even M = 2..500, one run throughout.

**Why the natural opening fails for three stems (argument written):** it forces a divisibility `(k+2) | (2M+3)` and a
leaf count that together allow only M = 3. Details in the k3 report, section 5.

**The build game over all trees (helper "game"; coordinator recounted G(n) and dead ends for n <= 16, same numbers):**
* G(n), the number of growth placements over all trees, exactly to n = 28 (305,997,973,759,312,461,024).
* Observation (n <= 28; argument for the first half of the game): a used set is reachable iff for every t it has at
  least t cells within distance t of an end. Reachable positions per layer are Catalan / ballot numbers; only about
  2^n positions in all (21,091,711 at n = 28).
* Dead ends exist, first at n = 10 (`##.##.##.#`), and are exactly the positions whose unused cells are whole residue
  classes mod k (argument written).
* Observation (n <= 28): no traps. Every reachable position with a legal move can be completed.
* Random play gives trees like random recursive trees (hubs at the two ends of the row), not like uniform trees.

## 2026-12-05, unit 2 (end): longer stems, and a reduction that ties the day's results together

Helper report saved verbatim: `../explore/longstems/REPORT.md`.

**Reduction (argument written, awaiting referees).** The opening "a hub at 0, its leaves on top, then walk down its
stem" works for `S(K,A,M)` if and only if `S(K-1,A,M)` has a growth placement with its centre at label 0. (The walk is
forced; what is left is one interval of cells with the centre just outside it, which is the smaller tree.)

So the whole family comes down to one question: **does `S(J,A,M)` have a growth placement with the centre at 0?**
* Theorem K3 (Rule U) is exactly such a placement for J=3, A=2; Theorems K4 and K5 are the opening applied to
  centre-at-0 placements of J=3 and J=4.
* A=3, A=4: the opening works for every K=2..6, M=1..6 except `S(3,3,2)` (none; hand case analysis written) and two
  undecided cells `S(6,3,6)`, `S(6,4,6)`.
* Closed forms with the centre at 0, checked by the helper to M=100: `S(2,4,M)` all M; `S(2,3,M)`, `S(3,3,M)`,
  `S(3,4,M)` for M >= 3. Coordinator's own checker: `S(2,4,M)` M=1..300 and `S(3,3,M)` M=3..300 pass.
  Shape: walks first, then two hubs two cells apart "zip" alternate cells, and one hub fills a solid block.
* Two stems with the centre at 0 fail for A=2 (all M except 3) and for A >= 5 below a threshold in M (Observation, M <= 12).

## 2026-12-05, unit 3 (launched 19:50 UTC): six helpers

Launched: centre-at-0 builds for any number of stems (Opus); referees A (Opus) and B (Sonnet) on Theorems K4, K5, the
reduction and the S(2,3,2) case analysis; referee C (Opus) on Theorem K3, Rule E, the parity lemma and the natural-
opening failure; literature check with web search (Opus); induction on the game board (Opus). Their reports arrive as
hand-back messages; the next unit must save each verbatim under `../explore/<name>/REPORT.md` or
`../referee_stems_<X>/REPORT.md`, check key claims with its own code, and record verdicts here. Theorem K3 still needs
a second referee.

**Referee B (Sonnet), returned 5 Dec:** NO GAP FOUND on (1) Theorems K4 and K5, (2) the reduction for general A,
(3) the S(2,3,2) case analysis. Own checker to M=300; own search confirms the reduction as an equality of solution
counts on 34 small cases. Asks for: the walk's inequalities written out in the reduction; the word "Proved" removed
from the helper reports until both referees are in. Report: `../referee_stems_B/REPORT.md`. Save later hand-backs with
`python3 ../save_handback.py "<first line>" <path>`.

**Referee A (Opus), returned 5 Dec:** NO GAP FOUND on Theorems K4, K5, the reduction (all A >= 2; walk positions and
free interval written out for general A; brute-force counts of "opening on S(K,A,M)" and "centre at 0 on S(K-1,A,M)"
equal in every case run), and the S(2,3,2) case analysis. Same wording requests as referee B. `../referee_stems_A/REPORT.md`.
**Referee C (Opus), returned 5 Dec:** NO GAP FOUND on Theorem K3 (Rule U), Rule E (one run), the parity lemma, and the
natural-opening argument (own exhaustive search: completions only at M=3 for M <= 40). `../referee_stems_C/REPORT.md`.

**Status after unit 3 referees.** Two independent referees, no gap: Theorem K4, Theorem K5, the Reduction, and
"S(2,3,2) has no growth placement with the centre at 0". These become **Proved** once the write-up is in the README
(or a file it cites) with the referees' requested wording fixes (walk inequalities, WLOG remark). One referee so far:
Theorem K3, Rule E, natural-opening failure; they need a second referee.

**Rule viewer.** `web/rules.html` (published) animates any rule: add an entry to its RULES block
({id, title, status, blurb, params, build -> {centre, stems:[{path, leaves}]}}) and republish; the page verifies each
instance against the definition. Every new formula found goes in there.

### Literature check (helper, 5 Dec; report in `src/attack2/explore/literature/REPORT.md`)

* The trees S(K,A,M) are **Classical** as graceful trees: "banana trees" (A=2; Sethuraman & Jesintha 2009),
  generalized banana trees (A>=3; Jesintha & Sethuraman 2011, Hrnciar & Monoszova 2007), symmetrical trees
  (Bermond & Sotteau 1976; Stanton & Zarnke 1973 with root at 0), Rosa's class F. Centre-at-0 graceful
  labellings are also in print (Rofa 2023). They are NOT lobsters for K>=3 (fix the wording wherever we said so).
* **Growth placements (Horton's edge-search property) for these trees: not found in print.** Horton 2003 and
  Brankovic-Reynolds 2022 prove it only for caterpillars. The helper re-implemented two published labellings
  (Rofa's root-0 labelling, Cavalier's) and neither is a growth placement outside caterpillar cases.
  Unopened: Sethuraman-Jesintha papers, Hrnciar-Monoszova preprint, MathSciNet. So K3/K4/K5/Rule E, the
  reduction (as an iff, growth version), the centre-at-0 closed forms and the obstructions are
  "from this notebook; not found in the sources listed in the report".
* Game: G(n) not in OEIS (13 windows searched). Total reachable positions = OEIS A036256(n-2)
  = sum_{i<=n-2} C(i, floor(i/2)): Observation, n <= 28 (coordinator recomputed n=3..8 and n=28).

### Game-board induction (helper, 5 Dec; report in `src/attack2/explore/board/REPORT.md`)

* **Observation, all trees on n <= 13:** starting from one edge, the step "clean gap insertion (Lemma 8), then
  exchange two labels" reaches every tree, keeping only placements made by earlier steps. Gap insertion alone
  misses S(2,2,2) at n=7; gap + swap-with-the-new-leaf first misses S(4,3,3) at n=11. Share of all growth
  placements reached falls (65% at n=13), and the exchanged pairs show no pattern yet.
* **Sum game (argument + Observation):** before half-time the build game is: left vertices L_a, right vertices
  R_b, start L_0-R_0, move t joins L_a to R_b with a+b=t, one of them new. Builds every tree on <= 13 vertices.
  Much weaker than Conjecture B; a proof for all trees is a concrete target. Literature (k-graceful, alpha-type)
  not yet checked.
* **Observation, n <= 13:** every tree on j+2 vertices is the first-j-moves tree of some play, for every j.
* **Fails:** monotonicity of tree sets under moving a used cell outward (smallest n=10, j=4:
  `###..##..#` vs `###..#.#.#`); "every vertex can be L_0" in the sum game (9 vertices).
* Coordinator re-ran the helper's `ext 10 1` and `closure 10 5`: same numbers. Not independently recoded.

### Centre-at-0 for any number of stems (helper, 5 Dec; report in `src/attack2/explore/centre0/REPORT.md`)

* **Theorem S (argument written in the report; awaiting two referees).** An *oriented Skolem sequence of
  order J* = pairs (a_i,b_i), b_i-a_i=i, i=1..J, partitioning 1..2J, each marked L or U, with targets
  v_i = b_i (L) or b_i+i (U) equal to J+1..2J as a set. Given one, for every M>=1: centre 0; stem i has hub
  a_i (L) or b_i (U), first leaf the other end, further leaves v_i+Jt (t=1..M-1), mid JM+v_i. This is a growth
  placement of S(J,2,M). Counts (`oskolem J`): J=4:1, 5:1, 8:0, 9:3, 12:40, 13:96; found for 16, 17.
  Layered placements need J = 0,1 mod 4 (sum argument in the report).
* **Hooked families (argument written; awaiting referees):** J=3 (from K4), J=6, J=7, every M>=1. J=8: M>=2 by a
  two-low-level formula, M=1 by search.
* With the unit-2 reduction: growth placements of S(K,2,M), all M, for K in {4,5,6,7,8,10,13,14,17,18}; K=9 too.
* Coordinator's own check (`coord_check.py`, written without reading the helper's code): Skolem J=4,5,9 and
  hooked J=3,6,7 pass for M=1..300. Re-ran the helper's `oskolem`: counts 1,1,0,3,40 for J=4,5,8,9,12.
* Open: an infinite family of oriented Skolem sequences (standard Skolem constructions admit no orientation,
  n=8..49); the hooked shape as a general condition (hooked Skolem sequences?); J=10, 11 untested.
* Viewer: rules `sk`, `h6`, `h7` added to web/rules.html.
* Launched 20:20 on 5 Dec (counted as 2 runs): Referee D (Opus), Referee E (Sonnet) on Theorem S and the hooked
  families; helper "all J" on infinite families + J=10,11 + literature for Skolem-type graceful constructions.

### Referee E (Sonnet), 5 Dec; report in `src/attack2/referee_stems_E/REPORT.md`

* Theorem S: **no gap found** (line by line; own enumerator gives counts 1,1,3,40,96 for J=4,5,9,12,13 and 0 for
  J=2,3,6,7,8,10,11; construction applied to all those sequences, M=1..12 and 40, no failures).
* Hooked J=3, 6, 7, all M>=1: **no gap found**; the referee wrote out the full label and length tables
  (use those in the README; the helper's J=6 "same structure" and J=7 label sentence are not enough).
* J=8, M=1 solution: valid. J=8, M>=2: NOT refereed (formula not in the report text). Layered necessity: not refereed.
* Fixes for the README: state the empty-range convention; the t=0 leaf case in (L); vertex count; check the Skolem 1957 citation.

### Referee D (Opus), 5 Dec; README §20 written

* Referee D (`src/attack2/referee_stems_D/REPORT.md`): **no gap found** in Theorem S, the hooked J=3,6,7 families,
  the counts, and the layered mod-4 necessity (D rebuilt the full argument; exhaustive small-case search agrees).
* With referee E this makes two: README §20 now states Theorem 20.1 (S), 20.3 (hooked 3,6,7), Lemma 20.4 (one
  more stem; the A=2 "if" half of the reduction) and Corollary 20.5 (K = 3..10, 12, 13, 14, all M) as **Proved**.
  Proposition 20.2 (layered necessity): one referee; needs a second.
* Still to write into the README: the full reduction (iff, any stem length), S(2,3,2) lemma, Rule U / Rule E /
  natural-opening (second referee still owed), J=8 formula (no written argument).
* NOTE for later units: `src/attack2/` is gitignored; new reports and sources there need `git add -f`.

### Every J (helper "all J", 5 Dec; report in `src/attack2/explore/allJ/REPORT.md`)

* **Result (argument written; awaiting two referees): S(J,2,M) has a centre-0 growth placement for every J>=3 and
  every M>=2; also for M=1 when J = 0,1 mod 4 (and J=3,6,7).** Via the "hub-set rule": Theorem A (layered,
  J = 0,1 mod 4): hubs H in 1..2J, slot pairing e:H->[J+1,2J] with e-h = 1..J once, leaf pairing f:H->complement
  with |f-h| = 1..J once; Theorem B (hooked, J = 2,3 mod 4, M>=2). Explicit pairings for all four classes mod 4
  (block tables in the report). Theorem S (README 20.1) is the special case f = h +- (e-h).
* With Lemma 20.4: S(K,2,M) has a growth placement for every K>=4, M>=2.
* M=1 is the spider with J legs of length 3: explicit centre-0 deals for all J = 0,1 mod 4 (new for README §13);
  J = 2,3 mod 4, J>=10: Observation (search, J<=35), no formula.
* Coordinator's own implementation typed from the report's tables (`coord_allj.py`, without reading `allj.py`):
  passes the definition for J=4..200 (J!=6), M=1..40 and 97 (M>=2 for hooked). Helper's own: J<=2000 pairings.
* Literature (helper): not found; closest unopened source is Morgan's MSc thesis (Memorial, 2001), "Gracefully
  labelled trees from Skolem and related sequences". Stanton-Zarnke labelling re-implemented: not a growth placement.
* Viewer: rule `all` (J = 4..14 slider). Launched referees F (Opus) and G (Sonnet) at 21:15 (counted as 1 run).

### Unit 4 (scheduled, 5 Dec 20:51 UTC)

* Count 11 -> 12. Referees F (Opus) and G (Sonnet) on the every-J rule are still running; not restarted.
* Launched three Opus helpers: (1) `explore/m1hook/`: formula for the legs-of-3 spider with centre at 0, J = 2,3 mod 4;
  (2) `explore/stems3/`: hub-set rule for stems of length 3 (then 4, any A); (3) Referee H: second read of
  Proposition 20.2, Rule U, Rule E, natural-opening argument.
* Nothing returned yet at the time of writing; results get their own entries.

### Referee G (Sonnet), 5 Dec; report in `src/attack2/referee_stems_G/REPORT.md`

* Theorems A and B and all four pairing families: **no gap found**. Wrote the general-parameter arguments with full
  hub/leaf/length ranges per block and the empty-block cases (use these in the README). Own code: families to J=602,
  M=1..10 and 37; Theorems A/B tested on ALL pairings for J<=9 (layered, 1,076,416 trees) and J=7,10 (hooked sample).
* Fixes: "necessary for the rule" (not for the tree); say where the d-bijection and M>=2 are used; Theorem 7 label shift.
* One of two; Referee F still running.

### Referee F (Opus), 5 Dec; README §20 extended

* Referee F (`src/attack2/referee_stems_F/REPORT.md`): **no gap found** in Theorems A, B, the four families (general
  s / r arguments written out, smallest cases included), and the coverage. Own code: pairings J=4..3000.
* With referee G that makes two. README §20 now has Theorem 20.6 (A), 20.7 (B), 20.8 (families, referee F's tables),
  Corollary 20.9: **Proved**: centre-0 growth placement of S(J,2,M) for every J>=3, M>=2 (and M=1 for J = 0,1 mod 4,
  J in {3,6,7}); hub-at-0 placement for every K>=4, M>=2; legs-of-3 spiders for all K except K = 3 mod 4, K>=11.
* "Next" item 0 is done.

### Referee H (Opus), 5 Dec; report in `src/attack2/referee_stems_H/REPORT.md`

* **No gap found** in Proposition 20.2, Rule U, Rule E, and the natural-opening argument (own code; M up to 400 for
  the rules, own enumerator M <= 12, direct search M <= 40). Each now has two referees: README marks Proposition 20.2
  Proved (wording fixes applied) and adds a subsection citing `explore/k3/REPORT.md` for Rule U, Rule E and the
  natural opening as Proved. "Next" item 1 is done.

### Unit 5 (scheduled, 5 Dec 21:51 UTC)

* Count 12 -> 13. Still running from unit 4: `explore/m1hook/` (legs-of-3 spiders, J = 2,3 mod 4) and
  `explore/stems3/` (longer stems). Not restarted.
* Launched three Opus helpers: (1) `explore/sumgame/`: prove every tree has a sum-game labelling, or find the
  smallest without; literature on consecutive-edge-sum labellings. (2) `explore/unequal/`: unequal hubs
  B(M_1..M_J), then hubs carrying hubs (J,B,M). (3) `explore/rule33/`: do the §20 builds obey rule 33; try to settle
  the undecided F33 trees with §20-guided builds, or find why not.
* Nothing returned yet at the time of writing.

### Legs-of-3 spiders, J = 2,3 mod 4 (helper m1hook, 5 Dec; report in `src/attack2/explore/m1hook/REPORT.md`)

* **Result (argument written; awaiting two referees):** explicit centre-0 growth placements of S(J,2,1) for every
  J = 3 mod 4, J>=7 and every J = 2 mod 4, J>=10 (two sub-cases mod 8), via an "M=1 hooked rule" (mids = hooked top
  {3J..2J+2} and 2J; slot and leaf pairings on L = [1,2J-1] + {2J+1}). With Theorem 20.6 at M=1 and Theorem 20.3
  this would give every J>=3, i.e. every spider with equal legs of length 3 has a centre-0 deal.
* Coordinator's own implementation typed from the tables (`coord_m1.py`): passes the definition for every J = 2,3
  mod 4 from 7 to 3000 (1497 values). Viewer rule `sp3` added.
* Literature note from the helper: the leaf pairing is a hooked Skolem sequence (O'Keefe 1961); compare before any
  novelty claim.
* Launched referees I (Opus) and J (Sonnet), 23:10 (counted as 1 run).

### Referee J (Sonnet), 5 Dec; report in `src/attack2/referee_stems_J/REPORT.md`

* Legs-of-3 rules (M=1 hooked Lemma, J=4s+3 family, J=4r+2 family both parities): **no gap found**; general-parameter
  arguments written out (use for the README); own code passes J up to ~6000. One of two; Referee I still running.

### Referee I (Opus), 5 Dec; README §20 extended again

* Referee I (`src/attack2/referee_stems_I/REPORT.md`): **no gap found** in the Lemma, both families (general
  arguments written out), bounds, and the combined claim. Extra: the M=1 hooked rule has solutions at J=6 (25 hub
  sets) and none at J=3.
* With referee J that makes two. README now has Lemma 20.10, Theorem 20.11, Corollary 20.12 as **Proved**:
  S(J,2,M) has a centre-0 growth placement for EVERY J>=3 and EVERY M>=1; hub-at-0 for every K>=4, M>=1.
  §13 gets a dated note. Remaining for stems of length 2: nothing. Literature comparison with O'Keefe / Shalaby
  hooked Skolem sequences still to do.

### Sum game (helper, 5 Dec; report in `src/attack2/explore/sumgame/REPORT.md`)

* **Finding:** "every tree has a sum-game labelling", without the growth order, is exactly three conjectures that are
  open in print: every tree is odd harmonious (Liang-Bai 2009), bigraceful (Ringel-Llado-Serra 1996), k-graceful for
  large k (Yao et al.). Equivalences argued in the report (not refereed); status of the conjectures taken from
  Gallian's survey, originals not opened. So the sum game sits between those and Horton's conjecture: no cheap proof.
* **Observation:** every tree on n <= 23 has a sum-game labelling; "every leaf can be added last" for n <= 19.
* Argument written (not refereed): heap form (labels increase past the grandparent); the game never gets stuck;
  caterpillars; padding with leaves at the root edge always works.
* **Fails:** a pendant path of 2 as the last two vertices (S(2,2,2), n=7); three leaves in prescribed order (n=6);
  every edge as the sum-0 edge (middle edge of P6); greedy rules (best one first misses at n=15).
* Coordinator re-ran the helper's `sumfast 15` (7741 trees, none without) and `brute.py 8`: same. Not recoded.
* "Next" item 5: mark as examined; the route is not a shortcut. Keep "leaf can be last" as a possible induction
  hypothesis for later.

### Unequal hubs and (J,B,M) (helper, 5 Dec; report in `src/attack2/explore/unequal/REPORT.md`)

* **Block insertion (Lemma U1; argument written, not refereed):** at a "seam" of a centre-0 placement, a row of new
  leaves (one or more per chosen hub) can be inserted and the result is again a growth placement. With the §20
  bases this gives **Theorem A (argument written, not refereed):** banana trees B(M_1..M_J) with unequal hubs have a
  centre-0 growth placement when J is odd and at most one hub size occurs an odd number of times (so every
  two-size vector for odd J), or J = 0 mod 4 / J = 6 with every size occurring an even number of times.
  Not covered: J = 2 mod 4, J>=10; most patterns with three or more sizes.
* **Observation:** every hub-size vector has a centre-0 growth placement for J=3 (sizes<=12), 4 (<=7), 5 (<=6),
  6 (<=5), 7 (<=4). J=2: 71 of 136 pairs with sizes<=16 have none (smallest (1,1)).
* (J,B,M), hubs carrying hubs: two impossibility arguments (no layered top; no "cells 1..2K" bottom); Lemma U1 plus
  computer-found bases gives every M>=1 for ten pairs (J,B) up to (4,3),(3,4). No general formula.
* Dead ends kept in the report: mids dropped early (parity obstruction), pumping single hubs, two-offset bases.
* Coordinator re-ran the helper's `theorem_a.py`: 878 exhaustive + 1840 random cases pass. Not recoded.
* TO DO next unit: two referees for Lemmas U0-U3 + Theorem A (+ Props A0, N2, B1, B2); own-code check.

### Unit 6 (scheduled, 5 Dec 22:51 UTC)

* Count 14 -> 15. Still running from earlier units: `explore/stems3/` (longer stems), `explore/rule33/` (F33 trees).
* Launched: Referee K (Opus) and Referee L (Sonnet) on the row-insertion lemmas and Theorem A (unequal hubs);
  literature helper (Opus, `explore/literature2/`) on the Skolem connection: Morgan's thesis and Morgan-Rees,
  spiders with equal legs, O'Keefe/Shalaby hooked Skolem sequences vs ours, edge search since 2003.
* Nothing returned yet at the time of writing.

### Referee L (Sonnet), 5 Dec; report in `src/attack2/referee_stems_L/REPORT.md`

* Lemmas U0-U3 and Theorem A (unequal hubs): **no gap found**; wrote out U0 and the full "Seams" part of U1; own
  implementation built and verified 712 size vectors (J=3..13) and agreed exactly with the eligibility rule.
* Fixes: seam is (5,2) for J=3 and (10,4) for J=6 (offset J in all cases); "exactly one n_j odd" for odd J; the
  two-sizes claim needs min size >= 2 when J = 3 mod 4, J>=7. One of two; Referee K still running.

### Literature check 2 (helper, 5 Dec; report in `src/attack2/explore/literature2/REPORT.md`)

* **No §20 result found in print as a growth placement.** Morgan's thesis and Morgan-Rees were OPENED and
  re-implemented: same basic move (Skolem pairs = shortest edges) but they build lobsters with (near-)perfect
  matchings, never S(J,2,M) for J>=3. Bahls-Lake-Wertheim's centre-0 spider labelling re-implemented: not growth.
  Our pairings differ from Skolem 1957 / O'Keefe 1961 (except orders 4, 5 of Thm 20.1 = Skolem's, reversed).
* Observation (J=4..18): classical sequences fit Thm 20.6 / Lemma 20.10 with a searched hub choice; no rule.
* Side notes: Morgan's perfect-matching trees satisfy Horton's condition (not noted by Morgan); Skolem triples give a
  growth placement of S(n,1,2), n = 0,1 mod 4: compare with our A=1 theorem before claiming anything there.
* Still unopened: Sethuraman-Jesintha papers (author may get PDFs), Hajnal-Nagy 2010, Nowakowski-Whitehead 2001.
* README §20 literature paragraph rewritten accordingly. "Next" item 4: Morgan done.

### Referee K (Opus), 5 Dec; README §21 written

* Referee K (`src/attack2/referee_stems_K/REPORT.md`): **no gap found** in U0-U3, Theorem A, A0, B1; N2 needs its
  hypotheses stated; **B2 wrong as worded** (counterexample (2,2,2); holds only with sum of hubs = K^2). Wrote out
  the full seam cases of U1. Own code: 37,799 insertions; Theorem A to J=201 random.
* With referee L that makes two for U0-U3 + Theorem A: README §21 (Lemmas 21.1-21.4, Theorem 21.5) **Proved**.
  B1 has one referee; B2 recorded as Fails; N2 not written into the README.

### Helper stems3 (Opus), 5 Dec: longer stems via a finite core

* Report: `src/attack2/explore/stems3/REPORT.md`. **Core Lemma** (argument written, not yet refereed): path vertices
  zigzag top/bottom, a finite core at each end, each hub deals one residue class mod J; core data for (J,A,q) give a
  centre-0 growth placement of S(J,A,M) for every M >= q. A=2, q=1 is the hub-set rule.
* Certificates (CP-SAT): A=3, q=2: J=4..37. A=4, q=1: J=3..22, 24, 26 (the report says "3..24"; J=23 is "not found"
  in certs_A4.log and absent from the file). A=3, q=1: J=8, 9, 16, 17; Prop. 2 (argument written): needs J = 0,1 mod 8.
* Coordinator check (`explore/stems3/coord_core.py`, own builder + tree-definition checker): all stored certificates,
  M = q..q+59, 3600 placements, no failure.
* No all-J family yet. Dead ends kept in the report (exact layering, A -> A+2 lift, reuse of A=2 hub sets, templates).
* Sent to referees M (Opus) and N (Sonnet).

### Referee N (Sonnet), 5 Dec: Core Lemma

* `src/attack2/referee_stems_N/REPORT.md`: **no gap found** in the Core Lemma (labels, lengths, decrease; (O) sufficient and
  not redundant; k=1 and A=1 cases automatic) or in Prop. 2's sums. Wording: Prop. 2 is about this core form, not about
  S(J,3,1) itself; "leaves with u_f < u_h"; sigma need not be an integer. Confirms the A=4 range is J=3..22, 24, 26
  (so via Lemma 20.4: K = 4..23, 25, 27). Own code: 2460 certificate trees, 300 negative controls, small exhaustive enumeration.
* Waiting for referee M before anything is marked Proved.

### Referee M (Opus), 5 Dec; README §22 written

* `src/attack2/referee_stems_M/REPORT.md`: **no gap found** in the Core Lemma (all A >= 1, q >= 0, R = 0 included).
  Prop. 2 sums correct but it covers only all-leaves-on-top cores; **mixed cores exist for J = 4..11** (15 found,
  `certs_A3q1_mixed.jsonl`), so S(J,3,1) centre-0 for J = 4..11. Coordinator re-checked these with coord_core.py
  (480 placements) and the S(4,3,1) example by hand-script.
* Two referees (M, N): README §22: Lemma 22.1 and Prop. 22.3 **Proved**; Cor. 22.2 Proved given the stored cores.
  The lift to K = J+1 stems (general form of Lemma 20.4) is not yet in the README (Next item 6), so not stated there.

## 2026-12-05 23:51 UTC, unit 7: the reduction goes into the README; helpers for explicit cores

* Count 15 -> 16 of 90.
* Earlier in the hour (hand-backs): stems3 report, referees N and M, README §22 written (see entries above).
* README §22 extended: Lemma 22.4 (one more stem, any stem length), Prop. 22.5 (the opening is forced: iff),
  Lemma 22.6 (S(2,3,2), centre at 0: none), Cor. 22.7 (S(K,3,M) K=5..38 M>=2, M=1 for K=5..12,17,18; S(K,4,M)
  K=4..23,25,27 all M). All had referees A and B (unit 3); status **Proved** now that the write-up is in the README.
  Coordinator's own lift + tree check: `explore/stems3/coord_lift.py`, 2,720 placements, no failure.
* Launched (Opus): helper a4family (explicit all-J cores, A=4, `explore/a4family/`); helper a3family (explicit all-J
  cores, A=3, `explore/a3family/`). Still running from unit 5: helper rule33 (`explore/rule33/`).

### Helper rule33 (Opus), returned 6 Dec

* Report `src/attack2/explore/rule33/REPORT.md`. Seven of the 20 F33-undecided trees now have rule-33 builds
  (S(5,2,11), S(5,2,12), S(6,2,14), S(7,2,11), S(7,2,12), S(8,2,10), stems 8x1/11); certificates in
  `f33sat/found/stems_*.txt`. Coordinator ran `recheck.py` (folds checker, separately built tree): all seven pass.
  13 remain undecided. README §19 bullet updated.
* §20 builds vs rule 33: only J=3 builds (Thm 20.3 J=3, Rule U, Rule E; M <= 200) and their Lemma 20.4 lifts obey it;
  all other families break at the first mid-hub bracket (J <= 40, M <= 30). Within the "§20 class" (centre 0, mids in
  top 2K, hubs in 1..2K) rule-33 builds stop at small M for K >= 4 (Observation; table in report). Not a Fails for the
  trees: the builds that work put the centre at 2 with a hub at 0.
* Arguments written, not refereed: Lemma 20.4 preserves rule 33; Rule U obeys rule 33 for all M. Low priority.
* Dead ends: guided SAT NONE for several hub sets (listed in report); no "Rule E for more stems" formula yet.

## 2026-12-06 00:51 UTC, unit 8: cores in the rule viewer; literature for §21-§22

* Count 16 -> 17 of 90.
* Rule viewer (`web/rules.html`): two new rules, `core3` (A=3, J=4..8, M=1..4, mixed q=1 cores from referee M) and
  `core4` (A=4, J=3..7, M=1..4), built by one generic `coreBuild` from embedded cores. Page's own verifier: 20 + 20
  parameter settings, bad = 0; all older rules still bad = 0. Republished.
* Still running: helpers a3family, a4family (explicit all-J cores). No report yet.
* Launched (Opus): literature3: prior work for §21 (unequal hubs, row insertion) and §22 (core lemma, one more stem).

### Helper a4family (Opus), returned 6 Dec: explicit core, A=4, every odd J >= 5 (q=2)

* Report `src/attack2/explore/a4family/REPORT.md`. Explicit q=2 core (both leaves on the hub's side, four co-length
  layers; leaves split into an odd pairing and an even pairing = 2 x Family 1 of Thm 20.8, or 2 x a new
  "reverse-hooked" table R for J = 3 mod 4). Would give S(J,4,M) centre-0 for every odd J >= 5, M >= 2.
  Argument written, not refereed. No q=1 family (impossibility notes and partial structure kept in the report).
  Even J open.
* Coordinator: own implementation written from the report text (`explore/a4family/coord_a4.py`) + own tree
  checker: odd J = 5..601, M in {2,3,4,7,11}, 1495 placements, no failure.
* Sent to referees O (Opus) and P (Sonnet).

### Referee P (Sonnet), 6 Dec: A=4 odd-J family

* `src/attack2/referee_stems_P/REPORT.md`: **no gap found**; general-s argument for table R written per block; key
  identity b4 = 2h. Own code: hypotheses odd J <= 4001, 2,391 trees (J <= 801), 1,451 corrupted cores rejected.
  Wording fixes listed. Waiting for referee O.

### Referee O (Opus), 6 Dec; README Theorem 22.8 written

* `src/attack2/referee_stems_O/REPORT.md`: **no gap found** (all hypotheses, both sub-cases, general J; table R per
  block; J = 7 degenerate case fine; J = 3 not covered by the formulas). With referee P: README Theorem 22.8
  **Proved**: S(J,4,M) centre-0 for every odd J >= 5, M >= 2; hub-at-0 for every even K >= 4 via Lemma 22.4.
* Open for A=4: even J >= 28; M = 1 beyond the stored cores.

### Helper literature3 (Opus), returned 6 Dec

* `src/attack2/explore/literature3/REPORT.md`. Theorem 21.5, Lemma 22.1: not found in the sources opened. Banana
  trees graceful with apex 0 (odd degree) is in print (Hrnciar-Monoszova via Superdock); rebuilt, not decreasing from 0.
  Lemma 21.2: threshold shift is classical at an alpha-boundary (Maheo-Thuillier, Slater, Koh-Rogers-Tan, HKR); the
  seam version with new leaves not found. Lemma 22.4's labelling = Huang-Kotzig-Rosa amalgamation; growth claim and
  Prop. 22.5 not found. Horton 2003 is a Tasmania honours thesis (not Bergen). README §21/§22 literature notes updated.
* Still unopened: Sethuraman-Jesintha papers, Bhat-Nayak-Deshmukh, Chen-Lu-Yeh, HKR original.

## 2026-12-06 01:51 UTC, unit 9: Theorem 22.8 in the viewer; two helpers on generalising it

* Count 17 -> 18 of 90.
* Since unit 8 (hand-backs, see entries above): a4family report; referees P and O (no gap) -> README Theorem 22.8
  Proved; literature3 report -> README §21/§22 literature notes.
* Rule viewer: new rule `odd4` (Theorem 22.8, J = 5..15 odd, M = 2..4) written in JS from the README formulas; the
  page's verifier passes all 18 settings; older rules unchanged (bad = 0). Republished.
* Launched (Opus): helper anyA (`explore/anyA/`: generalise the layered core of Thm 22.8 to every stem length);
  helper a4even (`explore/a4even/`: A = 4, even J). Still running from unit 7: helper a3family.

### Helper anyA (Opus), returned 6 Dec: no general-A family; an identity that says why

* `src/attack2/explore/anyA/REPORT.md`. **Downward-length identity** (argument written, not refereed): in a core with
  every core leaf on the hub's side, the total length of leaves below their hub is A*J*(J-1)/8, for every q. So odd A
  needs J = 0,1 mod 8 and A = 2 mod 4 needs J = 0,1 mod 4 (contains Prop. 22.3 and the mod-4 condition of Thm 20.6).
  **Hole bound** (argument written, not refereed): such cores need ((12-A)J-8)(J-1) >= 0, so A <= 11.
  Full co-length layers: impossible for odd A (sum of hubs); the Thm 22.8 path pattern works only at A = 4.
* New individual cores (CP-SAT): A=6 q=2 J=5, 9; A=8 q=2 J=5, 7; A=3 q=2 with 22.8-style first layers J=5, 8, 9.
* Coordinator: identity re-checked on own Thm 22.8 implementation (odd J < 400); all cores in `found_cores.py`
  rebuilt with `coord_core.ok` for 30 values of M (result in commit message / below); helper's `verify_all.py` re-run.
* Next: referee the identity and hole bound (they are the map of what a general-A rule must look like: for A >= 12
  about one opposite leaf per stem).

## 2026-12-06 02:51 UTC, unit 10: map page brought up to date; referees for the identity

* Count 18 -> 19 of 90.
* `web/map.html`: the "Hubs, combs and stems" branch now lists the §20-§22 results with their status words and
  origin tags (HKR credited for the one-more-stem labelling); F33 line updated (13 undecided). Page loads, 33 items.
  Republished.
* Launched: referees Q (Opus) and R (Sonnet) on the anyA identity, hole bound and layer impossibility.
* Still running: helpers a3family (unit 7) and a4even (unit 9).

### Referee R (Sonnet), 6 Dec: identity and hole bound

* `src/attack2/referee_stems_R/REPORT.md`: **no gap found** in Dn = A*J*(J-1)/8 (both parities derived), the
  congruences, the hole bound (needs q >= 1, J >= 2; slack is /8), and "no full layers for odd A" (layers indexed
  from the centre). Did not referee the opposite-leaf correction formulas. Waiting for referee Q.

### Referee Q (Opus), 6 Dec; README Props 22.9-22.12 written

* `src/attack2/referee_stems_Q/REPORT.md`: **no gap found** in the identity (odd A derived in full), congruences,
  hole bound (needs J >= 2, q >= 1; J = 1 cores exist for all A), no full layers for odd A. Derived the opposite-leaf
  correction formulas (so not just fitted); fixed the justification of (c) (distinct co-lengths); supplied the missing
  argument that the 22.8 path pattern works only at A = 4 (opposite leaves included).
* With referee R: README Prop. 22.9, Cor. 22.10, Prop. 22.11, Prop. 22.12 **Proved**. The correction formulas, (c)
  and "only A = 4" have one referee (Q) and are listed in the README as not yet Proved.
* Referee R was stopped by the coordinator after its report (it kept re-sending while a background enumeration ran).

### Helper a4even (Opus), returned 6 Dec: A=4, even J: skeleton + one pairing problem P(k)

* `src/attack2/explore/a4even/REPORT.md`. Explicit layered q=2 skeleton for even J = 2k >= 8 (paths, offsets, hub set,
  J+2 leaves) reducing Lemma 22.1 to a halved pairing problem P(k) (hubs, leaves, lengths given in the report); P(k)
  solved by CP-SAT for each k, no formula; no solution for k = 3, 5, 6. Helper: cores for even J in [8,152] except
  10, 12, trees checked M = 2..20. Reduction: argument written, not refereed. Many dead ends recorded.
* Coordinator: regenerated cores for even J = 8, 14..80, stored them in `explore/a4even/certs_A4even.jsonl`, and
  checked each with `coord_core.ok` at M = 2, 3, 5, 9: all pass. Also the report's J = 8 example, M = 2..11.
  README §22 updated (S(J,4,M), M >= 2: every J in 3..81 and every odd J).
* Next: an explicit block table for P(k) (k even / k odd), Theorem 20.8 style; then referee skeleton + table.

### Helper a3family (Opus), returned 6 Dec: A=3, J = 0 mod 16: explicit except one Skolem sequence

* `src/attack2/explore/a3family/REPORT.md`. Reduction "Problem Q": a one-sided A=3 q=1 core = Skolem sequence +
  hubs + leaves (and the q=2 core by adding bottom leaf J+d). For J = 8k: hubs explicit; k even: leaves mostly
  explicit; remaining piece = Skolem sequence with prescribed left-end set, by CP-SAT only. Version B certificates
  J = 32, 64, ..., 224 (k = 4..28 step 4); version A J = 48, 64, 80, 96, 112, 144 (only Skolem data stored).
  Argument written, not refereed. Dead ends listed (interval hub sets, recursion J -> J+8, affine templates, ...).
* Coordinator: `certs_Py.jsonl` cores rebuilt with `coord_core.ok`: q=2 (M = 2, 3, 6) and q=1 (M = 1, 2, 5) pass for
  all seven J. Version A not re-checked by the coordinator. README §22 subsection added (Observation + Conjecture).
* Next: closed form for the Skolem completion; J = 8 mod 16, J = 1 mod 8; two-sided cores for other J.

### Relayed from the tutor session, 6 Dec 03:22 UTC: the author's "dog-ears" idea (not yet worked on)

Source: message from the tutor session (session_01MUVKBCRXm9C5oaaa1w2Kn9), which says the author asked for it to be
handed over "in the state that it's in" and that "already known or not worth doing" is a fine outcome. The author's
words below are as quoted by the tutor (second-hand; do not copy into INTUITION.md until the author confirms them).

* Condense a partial growth placement: delete unused labels, renumber used ones. Condensed length of a bracket =
  true length - (unused labels under it) = graceful length at that step + **debt**, debt = number of unused labels
  NOT under the bracket. Debt drops by one each time a missed label is filled; all debts are 0 at the end.
* Proposal: keep the condensed picture graceful at every step by letting a bracket with debt "hang" one row below the
  line (a second axis, "i") and rise when its missed labels are filled: "a fully graceful tree when condensed, and a
  'dogeared'/'bookmarked'/'annotated' view when building up to a larger, more graceful representation".
* Hope: rules on dog-ears (when they open, size, when they close, nesting) give an inductive step; "it would become a
  factoring problem ... But that's just an inkling."
* Worked case (tutor): spider with four arms of 2, n = 9, build (8,0),(1,8),(1,7),(1,6),(6,2),(1,4),(7,5),(4,3);
  at step 6 condensed lengths 6,5,4,3,2,2; bracket 1-4 has debt 1.
* Tutor's notes: same information as holes (Lemma 10 in other clothes); rule only defined for the newest bracket;
  "debt" may be the skip offset of README §14; checked on one tree; no literature search. Also: "one run throughout"
  does not imply caterpillar (3-armed spider n = 7 has a one-run build); caterpillar = one run AND every bracket spans it.
* Author's stated preferences (via tutor): short conversational replies; pictures before symbols; nothing on a page
  until he touches it.
* Plan: one helper in the next unit: (i) is debt already §14's offset / in print; (ii) statistics of debts over all
  growth placements, n <= 12 (max debt, how long debts stay open, nesting); (iii) does any dog-ear rule give an
  induction the run picture does not. Report "nothing new" plainly if so.

## 2026-12-06 03:51 UTC, unit 11: dog-ears; the pairing table for even J

* Count 19 -> 20 of 90.
* Since unit 10 (see entries above): referees R, Q -> README Props 22.9-22.12 Proved; a4even report (cores stored to
  J = 80); a3family report (J = 0 mod 16, cores stored); dog-ears idea relayed from the tutor session.
* Launched (Opus): helper dogears (`explore/dogears/`: the author's dog-ears idea: dictionary with §11/§14, data on
  debts for all growth placements of small trees, a precise 2-D rule, induction candidates, literature);
  helper pk (`explore/pk/`: explicit block table for the pairing problem P(k) behind A=4, even J).
* Not launched this unit (kept for later): closed form for the A=3 Skolem completion; second referee for the
  opposite-leaf formulas and "only A = 4"; referee for the a4even skeleton (wait for the P(k) table).

### Helper dogears (Opus), returned 6 Dec

* `src/attack2/explore/dogears/REPORT.md`. Debt = §11/§14 hole bookkeeping per bracket (same information; birth debt =
  Lemma 10's j+b). New quantity: max debt of a build. Observation: every tree n <= 18 has debt <= 2; debt <= 2 Fails at
  n = 19 (spider with 9 legs of 2 needs 3); spider with k legs of 2 needs floor(k/3) (k = 3..12, 14). Not equal to
  skips / runs / tidiness. Nesting Fails; heredity Fails. 2-D: literal hanging rule works only for staircases;
  branch-hanging works but is a restatement. No induction beyond Lemma 8 / §10. Literature: nothing related found.
* Coordinator: own search `explore/dogears/coord_debt.py` confirms the spider values for k = 3..7.
* README §23 written (Observations / Conjecture / Fails; nothing Proved). INTUITION.md not touched: the author's
  words are second-hand; ask before adding a row.
* Next for this line: prove floor(k/3) for spiders with legs of 2 (a small pictured theorem); draw its best builds.

### Helper pk (Opus), returned 6 Dec

* `src/attack2/explore/pk/REPORT.md`, tables in `pk.py` (`table(k)`, `pairs(k)`). Explicit block tables solving the
  pairing problem P(k) of the a4even skeleton for k = 0 mod 4 (k >= 8), k = 2,6 mod 12 (k >= 14), k = 1,9 mod 16
  (k >= 17); in J = 2k: J = 0 mod 8 (J >= 16), J = 4,12 mod 24 (J >= 28), J = 2,18 mod 32 (J >= 34).
  Helper's checks: pairings exact for class k <= 5000; full trees class k <= 400 and 1000..1040, M = 2..10.
* Coordinator: `pk.pairs` -> `construct.core` -> own `coord_core.ok` for every class k in 4..300 (158 values) at
  M = 2, 3, 6: 474 placements, no failure.
* Status: argument written, not refereed. Not covered: k = 10 mod 12, k = 5 mod 8, k = 3 mod 4.
* Referees S (Opus) and T (Sonnet) launched on skeleton + tables.

* Referee T (Sonnet), returned 6 Dec: no gap found in any layer (reduction and all three families, endpoint arithmetic
  written out; own tree check class k 4..120 at M = 2,3,5 plus samples to k = 1017). Presentation notes: Family III
  block K leaf is 4k-2 for k = 9 mod 16; Family II block D starts at 5k/2. `referee_stems_T/REPORT.md`. Waiting for S.

* Referee S (Opus), returned 6 Dec: no gap found in any layer; supplied the (B)/(S)/two-leaves bookkeeping the a4even
  report only asserted; Family I also works at k = 4; Family III prose has wrong sentences (table correct); P(6) has no
  solution, P(9) has one but the Family III formula fails there. 1358 trees with own code. `referee_stems_S/REPORT.md`.
  Two referees, no gap -> write as Proved.

### Literature: Jesintha-Sethuraman 2011 opened (PDF from the author, 6 Dec)

* Math. Comput. Sci. 5 (2011) 51-62 (not the 2009 AADM paper, but it contains banana trees as Cor. 2.5 and
  generalized banana trees as Cor. 2.7). Gracefulness of S(J,A,(M_i)) for all J, A, hub sizes is Classical.
  Labelling: root 0, path vertices 0,n,1,n-1,... level by level, then pendant-edge transfers; a root neighbour gets 1,
  so not a growth placement (r >= 3). README §20/§21/§22 literature lines updated. PDF not committed.
* The other two pasted texts (MathWorld page; a Spanish slide transcript) contain no labelling; Hrnciar-Monoszova is
  still known only through Superdock's restatement.

* README Theorem 22.13 written (Proved; referees S, T): skeleton lemma + three pairing families. README tables checked
  against pk.py for all 645 class k <= 1200. Next: viewer rule for even J; pairing for the remaining classes
  (k = 10 mod 12, 5 mod 8, 3 mod 4; first open J = 86).

### Unit 12 (run 21), 6 Dec 04:51 UTC

* Self: Theorem 22.13 in README (see above); Jesintha-Sethuraman 2011 recorded; viewer rule `even4` added to
  web/rules.html (J = 16, 24, 28, 34; M = 2, 3; all 8 instances pass the page's own check).
* Helpers launched (Opus): `pk2` (pairing tables for k = 3 mod 4, 5 mod 8, 10 mod 12; dir explore/pk2);
  `spiderdebt` (prove floor(k/3) for spiders with legs of 2; dir explore/spiderdebt). Not yet returned.

### Helper pk2 (Opus), returned 6 Dec

* `src/attack2/explore/pk2/REPORT.md`, tables `pk2.py`. P(k) tables for k = 3 mod 4 (k = 27, k >= 35; four subclasses
  mod 16) and k = 5, 13 mod 16 (k = 21 by computer only, 29, k >= 37). One common lower half ("one swap": hub
  (3k+5)/2 up, one copy of 2k+1 down to leaf 1), upper side a d = 4 chain with holes every 8 refilled by d = -12.
  Helper's checks: pairings class k <= 10000; 629 trees. With Families I-III: every odd k >= 33; 22 of 24 residues
  mod 24 (the helper's "23 of 24" is a miscount: k = 10 mod 12 is 2 of 24).
* Coordinator: pk2.pairs -> construct.core -> coord_core.ok, every class k < 260 (88 values), M = 2, 3, 5: 264 trees,
  no failure.
* Status: argument written, not refereed. Referee U (Opus) launched; second referee next unit.
* Not covered: k = 10 mod 12 (dead ends recorded in the report); odd k = 5, 7, 9, 11, 13, 15, 19, 23, 31
  (stored cores cover J <= 80, i.e. k <= 40, except P(3), P(5), P(6) unsolvable: J = 6, 10, 12 are in Cor. 22.2).
  So after refereeing the open J would be exactly J = 2k, k = 10 mod 12, k >= 46 (J = 92, 116, ...).

### Helper spiderdebt (Opus), returned 6 Dec

* `src/attack2/explore/spiderdebt/REPORT.md`. floor(k/3) for spiders with legs of 2 Fails at k = 18 (debt 5 build,
  centre 35; debt 4 impossible by two solvers). Holds k = 3..17. k = 19, 20: >= 6, upper search unfinished.
  Lower bound k <= 4D+3+sqrt(8k(D+2)) (argument written, not refereed; steps checked by program on all builds
  k = 3,4,5 and optimal builds k = 13..18). No formula for an upper bound; dead ends listed. Legs of 3: 0,2,1,2,2,2.
* Coordinator: k = 18 build re-checked from the definitions with own code (graceful, growth, spider shape, max debt 5).
* README §23 corrected: Conjecture -> Fails (k = 18); lower bound recorded as written, not refereed.
* Next for this line: referee the linear lower bound (it would be a small theorem: no fixed debt bound on spiders
  with legs of 2); exact values k = 19..21.

* Referee U (Opus), returned 6 Dec: no gap found in Table A (four subclasses) or Table B (two); bounds right and tight
  for these formulas; S = 0 and S = 1 cases checked; wording repairs listed (coverage is 22 of 24; step 2 hubs should
  read [2t+2, top] + {last}; Z's hub avoiding the chain needs t != 7). Own code: 3741 class k <= 10000, 397 trees.
  `referee_stems_U/REPORT.md`. NEXT UNIT: second referee (Sonnet) on pk2; then README Theorem 22.14.

### Unit 13 (run 22), 6 Dec 05:51 UTC

* Helpers launched: Referee V (Sonnet) on pk2 tables; Referee W (Opus) on the spider-debt lower bound; helper pk3
  (Opus) on k = 10 mod 12 (dir explore/pk3).
* Self: README text for the odd-k tables prepared (inserted only if V finds no gap).

* Referee W (Opus), returned 6 Dec: spider-debt lower bound, steps 1-7 hold, step 8 counting holds; the report's final
  inequality k <= 4D+3+sqrt(8k(D+2)) is valid but gives D >= k/16 only for k >= 306; the sharper
  k <= 4D+5+sqrt(4(D+1)(2k-1)+4) (proved by the same steps) gives k >= 226. Missing lines supplied (centre is parent of
  exactly k-1 brackets; mid is parent of its tip). Own enumerator: all builds k = 3..11, every step, no failure.
  `referee_debt_W/REPORT.md`. README §23 line updated. Needs a second referee -> then a small theorem in §23.

* Referee V (Sonnet), returned 6 Dec: no gap in Table A (four subclasses) or Table B (two); k = 21 also follows
  Table B with empty chain; wording repairs as U. 4490 class k <= 12000; 500 trees. `referee_stems_V/REPORT.md`.
* README Theorem 22.14 written (Proved; referees U, V). README tables checked against pk2.py for all 1115 class
  k < 3000. Summary: S(J,4,M), M >= 2, centre 0, for every J >= 3 except possibly J = 2k, k = 10 mod 12, k >= 46.
  Map, INTUITION row, viewer status line updated.

### Helper pk3 (Opus), returned 6 Dec: k = 10 mod 12 NOT solved

* `src/attack2/explore/pk3/REPORT.md`. Negative results: with the Family I/II lower half, the Family II template plus
  one extra removed hub forces m = 6x+3 (exactly Family II, k = 6 mod 12); with 2 or 3 extra removed pairs no
  affine-in-m exchange exists for m = 5 mod 6 (exact elimination, checked m = 11..53 / 11..47). Single-k optima need
  5 exceptions and do not line up. Moving the A/B split breaks the sum identity. Joint affine CP-SAT: unknown at 300 s.
* Ideas for next attempt: E = 4 removals; a second parameter with a leaf:sum slope other than 1:2 (the pk2 hole/refill
  chain); a different lower half with a compensating swap.
* Cheap step for next unit (self): the a4even helper solved P(k) by computer to J = 152; store cores for
  J = 92, 116, 140 (k = 46, 58, 70) and beyond so the open range starts later.

### Unit 14 (run 23), 6 Dec 06:51 UTC

* Helpers launched: Referee X (Sonnet) on the spider-debt bound with the sharpened final inequality; helper pk4 (Opus)
  on k = 10 mod 12 with the hole/refill chain (dir explore/pk4); helper a3rule (Opus) on a formula for A = 3
  (dir explore/a3rule).
* Self: `explore/a4even/store_k10.py` solves P(k) by CP-SAT for k = 10 mod 12 and stores cores that pass
  coord_core.ok at M = 2, 3, 4, 7 in `certs_k10.jsonl`.

* Referee X (Sonnet), returned 6 Dec: spider-debt bound, no gap in steps 1-8 with the sharpened final inequality;
  threshold 226 sharp for this inequality; own enumerator k = 3..9, no failure. `referee_debt_X/REPORT.md`.
* README Theorem 23.1 written (Proved; referees W, X). Map updated (dog-ears items under "Runs, holes and one spare
  label"). INTUITION.md still untouched for dog-ears (author's words second-hand).

### Helper a3rule (Opus), returned 6 Dec: no A = 3 formula

* `src/attack2/explore/a3rule/REPORT.md`. Only route (1) tried (a3family version A, J = 8k, k even). Open piece stated
  exactly: Skolem sequence of order 8k with left-end set P(k) (formula in the report). Compatible blocks at
  k = 8, 10, 12: alpha = (14k-2-i, 14k-1+i), B1 = (8k-2-i, 10k+i). Several natural blocks infeasible. Remainder
  fragmented (16-17 runs), not stable in k. Route (2) (q = 2 / two-sided skeleton, any J) NOT attempted: next try.

### Helper pk4 (Opus), returned 6 Dec: table for k = 2 mod 4 (covers k = 10 mod 12, k >= 46)

* `src/attack2/explore/pk4/REPORT.md`, tables `pk4.py`. "Three crossings": every lower hub k+a -> leaf k-a except
  a = k/2+3; hub 2k+1 down twice (leaves 1, k/2-3); lower hub 3k/2+3 up. Upper half: forced top block, remainder
  R(u), u = (k+2)/4, solved by one table per parity of u with windows at multiples of v = u/2 (20 and 24 rows).
  Classes: k = 6 mod 8, k >= 38; k = 2 mod 8, k >= 58. Helper: pairings class k <= 12000 (2989 values), 578 trees.
* Coordinator: pk4.pairs -> construct.core -> coord_core.ok for every class k < 420 (94 values), M = 2, 3, 5:
  282 trees, no failure; every k = 10 mod 12, 46 <= k < 5000, is in the class.
* Status: argument written, not refereed. NEXT UNIT: two referees (Opus + Sonnet). If no gap: Theorem 22.15 and
  "S(J,4,M), M >= 2, centre 0, for every J >= 3".
* Stored cores (self): `explore/a4even/certs_k10.jsonl`, k = 46, 58, 70, 82, 94, 106 (J = 92..212), each passing
  coord_core.ok at M = 2, 3, 4, 7. Solver for k = 118, 130 still running at the end of the unit (timeout 50 min).

### Unit 15 (run 24), 6 Dec 07:51 UTC

* Helpers launched: Referee Y (Opus) and Referee Z (Sonnet) on pk4 tables; helper a3two (Opus) on A = 3 with q = 2 /
  two-sided cores (dir explore/a3two).
* store_k10 solver from unit 14: finished/stopped; certs_k10.jsonl holds what passed (see file).

* Referee Y (Opus), returned 6 Dec: pk4 tables, no gap found; supplied the full end-point listing for u odd and the
  interval-length conditions (u even needs v >= 4, table also solves k = 30; u odd needs v >= 7, tight); "forced"
  wording should be "chosen". Own code: class k <= 12000 (2989), 210 trees. `referee_stems_Y/REPORT.md`. Waiting for Z.

* Referee Z (Sonnet), returned 6 Dec: pk4 tables, no gap found; symbolic certificate of the tilings (u even v >= 4,
  u odd v >= 7 sharp); top block shown forced; 4989 class k <= 20000; 300 trees. `referee_stems_Z/REPORT.md`.
* README Theorem 22.15 (Proved; referees Y, Z) and Theorem 22.16: S(J,4,M), M >= 2, centre 0, EVERY J >= 3
  (J <= 81 given stored cores). Coverage of all J checked by program to 100000. Map, INTUITION row, viewer status
  updated. Line 3 of "Next" for A = 4 is DONE; remaining: A = 3 formula, A >= 5, M = 1.

### Helper a3two (Opus), returned 6 Dec: A = 3 two-sided route, nothing solved

* `src/attack2/explore/a3two/REPORT.md`. Bound (argument written, not refereed): an A = 3, q = 2 core has at least
  (J-1)/2 same-side leaves. Feasible leaf-side mixes tabulated J = 5..9. Layering edges 1 and 2 feasible at J = 8, 9.
  Dead ends: hubs an interval (impossible by hand); two hub classes (infeasible J = 8..20); edge-3 co-lengths as two
  intervals. Generic CP-SAT model does not get past J ~ 10: next attempt needs a Boolean cell-assignment model.
* A = 3 status: two routes tried this morning (a3rule one-sided; a3two two-sided), neither gave a formula.
  Stored cores J = 4..37 and J = 32k (k <= 7) stand. Consider instead: A = 5, 6 (even A = 6 may layer like A = 4),
  or M = 1, before returning to A = 3.

### Unit 16 (run 25), 6 Dec 08:51 UTC

* Helpers launched: a6 (Opus; layered skeleton for A = 6, dir explore/a6); m1a4 (Opus; q = 1 cores by formula for
  A = 4, i.e. spiders with legs of 5, dir explore/m1a4); audit_22 (Sonnet; rebuild Theorems 22.8, 22.13-22.16 from
  the README text alone, dir src/attack2/audit_22).
* Self: README Theorem 22.16 gets the Lemma 22.4 consequence (hub at 0, every K >= 4).

### Audit of README §22 (Sonnet), returned 6 Dec: constructions work as printed; wording fixed
Report: src/attack2/audit_22/REPORT.md (scripts alongside). The auditor rebuilt Theorems 22.8, 22.13-22.16 from the
README text alone: no mathematical error, no formula it had to look up elsewhere. Wording findings, all applied to
README §22: stale "no formula yet" / "timed out" / "Open" lines now point to Theorem 22.16; "J <= 81" -> "J <= 80";
Open paragraph says M = 1 for J = 23, 25 and J >= 27; "without the centre at 0" -> "with a hub at 0"; odd-J result
line names the new pairing R; Table A hole/refill wording spelled out (first hole -11, later holes -12, S = 0 case);
"Why the chain works" marked as Table A with the Table B difference; lower-half leaf (7k-3)/2 listed; "doubled" ->
b -> 2b-1; the coordinator count 264 = 87 values k < 260 in the classes plus k = 21, times M = 2, 3, 5; small-even-J
cores now cite the audit's independent re-check (M = 2, 3, 4).

### Helper a6 (Opus), returned 6 Dec: the length-4 skeleton does not carry over to length 6 (negative)
Report: src/attack2/explore/a6/REPORT.md. The layered skeleton (tops in blocks u1 = c, u3 = J+c, u5 = 2J+c; six full
co-length layers) reduces Lemma 22.1 to a partition + pairing puzzle, and CP-SAT proves that puzzle infeasible for
J = 3..8 (q = 2, any number of opposite leaves for J = 5..8), q = 1 for J = 3..12, q = 3 for J = 3..6; same model at
A = 8: infeasible J = 3..7. Timeouts (undecided): q = 2 at J = 9, 13. Status: Observation by computer for the listed J
only; the helper's counting arguments (one-sided q = 1 impossible for J >= 6; upward-budget slack ~J^2/2 at A = 4,
~J^2/4 at A = 6, ~0 at A = 8, none for A >= 10) are written, not refereed. No cores found, no certificates.
Coordinator: reran lay6.py (q = 2, J = 3..7 INFEASIBLE), layA.py at A = 4 (J = 6..8 solved, so the encoding finds
the known skeleton) and at A = 8 (J = 3..6 INFEASIBLE). This is a rerun of the helper's model, not an independent
encoding. Consequence: a rule in A needs a different layout (staggered co-lengths or low opposite leaves).

### Helper m1a4 (Opus), returned 6 Dec: no formula for M = 1; range extended to J <= 47
Report: src/attack2/explore/m1a4/REPORT.md. At M = 1 condition (P) is not needed; without it CP-SAT finds one-sided
q = 1 cores for J = 23..47 (7-43 s each; J = 48 timed out). Stored: certs_m1.jsonl. So S(J,4,1) (spider, J legs of
length 5) has a centre-0 growth placement for 3 <= J <= 47. No formula for an infinite class. Counting identities
(a)-(f) (written, not refereed) rule out the layered skeletons: four exact layers force upward leaf length J;
all-leaves-below needs 3 | J; Theorem 22.8's skeleton cannot give M = 1. Residual puzzle for u1 = i, u3 = 2J-1-i
stated, unsolved. Coordinator: own checker from the tree definition (labels 0..5J once, lengths 1..5J once,
strictly decreasing along each leg) passes all 25 stored J. README: paragraph added after Theorem 22.16.

### Unit 17 (run 26), 6 Dec 09:51 UTC

* Helpers launched: unequal4 (Opus; seam insertion / rows on a subset of hubs for the A = 4 placements, i.e. unequal
  hub sizes at stem length 4, dir explore/unequal4); a3bool (Opus; third attempt at A = 3 with a Boolean
  cell-assignment model, skeleton + residual puzzle, dir explore/a3bool); referee_count_A (Opus; referee of the
  counting arguments in m1a4 §2, a6 §1 and §3, and the a3two same-side-leaf bound, dir src/attack2/referee_count_A).
* Self: bookkeeping only (unit 16 hand-backs were processed just before this unit fired).

### Helper unequal4 (Opus), returned 6 Dec: unequal hubs at stem length 4, a Deal Lemma and three theorems (awaiting referees)
Report: src/attack2/explore/unequal4/REPORT.md. Claims (arguments written, NOT refereed):
* Lemma U.1 (row insertion at a seam, any stem length; generalises 21.2), U.2 (seams of Lemma 22.1 placements; every
  hub eligible for A >= 3), U.3 (Deal Lemma: extra leaves d_i on hub i work iff-direction "if": the hub shifts taken
  d_i times are the displacement multiset of one permutation of [1, D]).
* Odd J (Theorem 22.8 core, shifts 2[-k, k]): U.4 parity split; U.4a one-leaf rows = centred windows of odd size;
  Theorem U.5 (largest size has odd multiplicity, all others even, sizes >= 2); Theorem U.6 (exactly one odd
  multiplicity plus a balancing condition; includes U.5); Prop U.8 (what this core cannot do).
* Even J = 8 or >= 14 (skeleton core): Theorem U.7 (every partial sum of multiplicities is 1 or an even number >= 4).
* Observation: every size vector has a centre-0 growth placement for J = 3 (sizes <= 10), 4 (<= 7), 5 (<= 5), 6 (<= 4),
  7 (<= 3) by CP-SAT; the theorems cover only part. Consecutive-shift cores found for J = 4..7 only (no formula).
Coordinator (coord_check.py in that directory, own checker from the tree definition: labels, lengths, shape with
sizes, growth order): 300 random U.6 window builds (odd J <= 151), 257 full-rule builds, 150 U.7 builds (even J <= 200),
all pass. Next: two referees (U.1-U.7), then README §22 subsection.

### Unit 18 (run 27), 6 Dec 10:51 UTC

* Still running from unit 17: a3bool (waiting on its own solver runs), referee_count_A.
* Launched: referees AA (Opus) and BB (Sonnet) on unequal4 U.1-U.8 (dirs src/attack2/referee_unequal4_AA, _BB), own
  code, not told the expected verdict. No third helper: two from unit 17 are still out.
* Self: bookkeeping only.

### Referee count_A (Opus), returned 6 Dec: counting arguments of m1a4, a6, a3two
Report: src/attack2/referee_count_A/REPORT.md (own code; 120 stored cores revalidated).
* m1a4 §2: Up = J and (a)-(d): no gap. (e): formula wrong, correct is Up = J + 5s/2 (counterexample to the printed
  one: J = 5, s = 2, U = 10); conclusion (s even) unchanged. (f) first sentence no gap (odd J >= 5); second sentence
  ("b2 = all odd numbers below 2J fails at cell 4") FAILS: placements exist for J = 3..15, smallest J = 5 (given in
  the report). "Never needs an opposite leaf" should read "no counting obstruction".
* a6 §1: no gap after adding the top-leaf placement u_f = (3+t)J + c. §3 bullets 1-3: no gap. Bullet 4 (upward
  budget) and "impossible for A >= 10": only for the u-block skeleton with q = 2 and no top leaves.
* a3two bound s >= (J-1)/2: no gap; holds for every q; attained at J = 4. The listed minima at J = 6, 7, 8 are not
  established (upper bounds only).
One referee only; none of these is called Proved. README m1a4 paragraph updated with the corrections.

### Referee AA (Opus), returned 6 Dec: unequal4 U.1-U.8
Report: src/attack2/referee_unequal4_AA/REPORT.md (own code, not the helper's). No gap found in U.1, U.2, U.3, U.4,
U.4a, U.5, U.6, U.7a, U.8. Theorem U.7: statement lacks "all sizes >= 2" (proof starts from a q = 2 core); repaired
statement given; for J <= 80 it rests on the stored cores like Theorem 22.16. Machine: 310 U.5, 1,606 + 688 U.6,
551 U.7, 414 non-block deals (A = 3 and 4), 706 U.1 insertions, all pass; helper's coverage counts reproduced.
Awaiting Referee BB.

### Referee BB (Sonnet), returned 6 Dec: unequal4 U.1-U.8; results now in README
Report: src/attack2/referee_unequal4_BB/REPORT.md (own code). No gap in nine statements; U.7 needs "all sizes >= 2"
(same finding as AA); slip in U.6 wording ("parity forces equality" should be ">="). About 4,100 placements, 0
failures; exact subset tests for U.4a (43,681 subsets) and U.7a (1,398,009). Both referees agree, so written into
README §22 as Lemma 22.17 (deal), Lemma 22.18 (rows), Theorem 22.19 (odd J), Theorem 22.20 (even J = 8 or >= 14,
sizes >= 2; J <= 80 given stored cores), with the limits (U.8, Observations) and the Open list. INTUITION row
extended. Not in README as theorems: U.1/U.2 (row insertion for every stem length; cited in the report),
consecutive-shift cores J = 4..7 (not refereed), Conjecture U.9.

### Unit 19 (run 28), 6 Dec 11:51 UTC

* Still running from unit 17: a3bool (about two hours in, waiting on its own solver runs; no report yet).
* Launched: deal23 (Opus; deal lemma applied to the A = 2 bases of §20 and the stored A = 3 cores, to extend Theorem
  21.5: J = 2 mod 4, non-nesting multiplicities; which multisets are jump multisets; dir explore/deal23);
  unequal4b (Opus; prove Conjecture U.9 via explicit cycle pieces, several odd multiplicities, the excluded cases
  (alpha), (beta) and size-1 hubs from other cores; dir explore/unequal4b).
* Self: bookkeeping only.

### Helper a3bool (Opus), returned 6 Dec: no A = 3 formula; top half reduced to the A = 2 rule; cores at J = 38, 40
Report: src/attack2/explore/a3bool/REPORT.md. (1) Top-layer lemma (written, not refereed): an A = 3, q = 2, s = J
core with {u_1} = [0, J-1] is the same as a generalised A = 2 hub-set top (0, 1 or 2 first leaves per hub) plus a
bottom puzzle. (2) Hook skeleton: for J = 3 mod 4 (J >= 7) and J = 2 mod 4 (J >= 10) put Theorem 20.8 Family 3 / 4
on top; a core exists iff the bottom puzzle BP_J (stated exactly in the report §4) has a solution. BP_J solved by
SAT (kissat, ~10x faster than CP-SAT here) at J = 10, 14, 15, 18, 19, 22, 23, 26, 27, 30, 35, 38; INF at 7;
timeouts 31, 34, 39, 42. (3) J = 0, 1 mod 4: same split with several hooks; cores at J = 8..36 (15 values) and 40;
timeouts 28, 37, 41. (4) Dead ends on BP_J: gaps <= 2 infeasible; a formula needs gaps >= 3 and long pairs.
New: cores at J = 38 and J = 40 (README listed 38 as a timeout). Coordinator: coord_core.ok passes all 27 stored
cores (M = 2, 3, 7) and J = 38, 40 for M = 2..100. README Corollary 22.2 paragraph extended (not referee-checked).
Next for A = 3: a formula for BP_J on one residue class (b ~ 2w + 1 pattern), or a double-hooked A = 2 family for
J = 0, 1 mod 4.

### Helper deal23 (Opus), returned 6 Dec: general deals on stems of length 2 and 3 (awaiting referees)
Report: src/attack2/explore/deal23/REPORT.md. All arguments written, NOT refereed.
* A = 2: Lemma 21.2 with repeated hubs already is the deal; every hub eligible at the offset-J seam of the §20 bases.
  Shift sets: Families 1, 3: [-k, k]; Family 2: punctured; Family 4 (J = 2 mod 4): F = [-(k+1), k] minus {-k, -1};
  Theorem 20.11 base (M = 1) has a seam for J = 3 mod 4 (shifts S'), none for J = 2 mod 4 (Observation J <= 402).
* Sum condition (Prop. 3): deals need sum of shift x increment = 0. Observation: in the ranges of its Table 1
  (J = 3..15) a vector is deal-reachable iff the sum condition holds, except two vectors proved unreachable.
  E.g. J = 10, sizes 2..6: Theorem 21.5 reaches 0 vectors, the deal 996 of 1001.
* New rules claimed: Theorem F (J = 2 mod 4, J >= 10, sizes >= 2: three chain conditions on partial sums; first
  unequal-hub rule for this class); Theorem G (J = 3 mod 4, smallest size 1); Theorem M (a big middle hub absorbs
  any sum-zero deal; minimal-atom Lemma Z); Theorem A3 (A = 3, J = 4..7, given stored cores).
* Jump multisets: {a^e, (-a)^e} iff a | e; comb/sandwich lemma; Lemma Z; Conjecture IS (sum 0 and support with 0 an
  interval => jump multiset; no failure D <= 9 exhaustive, 3000 random). No integer analogue of Hall 1952 found in
  two searches; novelty not established.
* Dead ends: J = 3 with three distinct sizes is NOT reachable by deals from the Theorem 20.3 base (Proved claim,
  Prop. 5); needs new bases, no rule from 174 stored bases. Proof of Conjecture IS by peeling fails.
Coordinator (coord_check.py there; own checker via Theorem 7: labels, lengths, sizes, lengths decreasing from 0):
190 Theorem F builds (J <= 158) and 195 Theorem G builds, all pass. Next: two referees for F, G, M, Z, Props 1-5.

### Helper unequal4b (Opus), returned 6 Dec: Conjecture U.9 reduced to three gadget families; holds for odd J <= 33
Report: src/attack2/explore/unequal4b/REPORT.md. Arguments written, NOT refereed.
* Theorem B: for J = 2k+1 >= 5, every size vector (sizes >= 2) with exactly one odd multiplicity is reached by the
  Theorem 22.8 core, except (alpha), (beta), PROVIDED the gadgets T(a,b), W(a,b,c), L(b,c) (2 Q(O) is a jump
  multiset) exist for entries <= k. Proof is short: pairs by interleaved shuffles, odd leftovers in 2- and 3-blocks,
  one reversal window, fixed points.
* Corollary B': all 935 gadgets with entries <= 16 found by search (gadgets_16.jsonl.gz), so the statement holds for
  odd 5 <= J <= 33 (computer-assisted). Conjecture G: gadgets exist for all parameters; halving lemma reduces
  all-even gadgets. No uniform formula (dead ends listed).
* Several odd multiplicities: Observation, reached iff some arrangement has zero moment, with 5 + 4 + 3 listed
  exceptions at J = 5, 7, 9; Theorem C sufficient rule, small coverage.
* Other cores: q = 1 cores reach most of (alpha), (beta) for J = 5..13 (Observation).
Coordinator (coord_check.py there): all 935 certificates are permutations with exactly the jumps 2 Q(O), and the
list is complete for entries <= 16. Next: referees for Theorem B.

### Unit 20 (run 29), 6 Dec 12:51 UTC

* Launched three referees, own code, not told the expected verdict: CC (Opus) and DD (Sonnet) on deal23 (Props 1-5,
  jump-multiset lemmas, Theorems F, G, M, A3; dirs src/attack2/referee_deal23_CC, _DD); EE (Opus) on unequal4b
  (Lemma A, Theorem B, halving lemma, Corollary B', Theorem C, the 935 certificates) and on a3bool (top-layer lemma,
  hook skeleton, sum identities, re-check of the stored cores incl. J = 38, 40; dir src/attack2/referee_gadget_EE).
* Self: bookkeeping only. unequal4b / a3bool still need a second referee after EE.

### Referee EE (Opus), returned 6 Dec: unequal4b and a3bool
Report: src/attack2/referee_gadget_EE/REPORT.md (own code; certificates read as data only).
* unequal4b: Lemma A, Theorem B, halving lemma, Corollary B' (odd 5 <= J <= 33): no gap; all 935 certificates valid
  and complete (T 120, W 560, L 255); 7,863 Theorem B trees built and checked; exact decision J = 5, 7, 9, 11:
  not reached = (alpha) + (beta). Short proofs that (alpha), (beta) are never reached, for every J.
  Theorem C FAILS as written (condition 3 lets the excluded vectors through; smallest counterexample J = 5,
  (3,3,2,2,2)); corrected statement given (it is what goal2.py implements).
* a3bool: §3.1-§3.3 no gap ("core exists iff BP_J" read as: core with {u_1} = [0, J-1] and this top). §3.4 bullet 2
  needs Prop 22.3 for the mod 8 step; bullet 3 has no written argument (Observation only).
* Stored A = 3 cores (27, incl. J = 38, 40): hypotheses hold; S(J,3,M), M = 2..60: 1,593 trees, 0 failures.
Still needed: a second referee for Theorem B / Corollary B' and for the a3bool top-layer lemma.

### Referee CC (Opus), returned 6 Dec: deal23
Report: src/attack2/referee_deal23_CC/REPORT.md (own code). No gap found in the shift table, Props 1-5, the
jump-multiset lemmas (criterion, comb/sandwich, rotation, Lemma Z), Theorems F, G, M, A3. Wording repairs: finding 2
"(3,3,2..2) when J = 2 mod 4" needs J >= 10; Theorem G must state J = 3 mod 4 in the statement; Theorem M must
state M_t >= b0 and which b0; Theorem A3 proof should mention the v_r - 2 full rows. 2,449 placements, 0 failures;
Table 1 reproduced in all 13 rows; exhaustive F (341) and G (721) counts reproduced. Awaiting Referee DD.

### Referee DD (Sonnet), returned 6 Dec: deal23; results now in README §21
Report: src/attack2/referee_deal23_DD/REPORT_full.md (own code, own C++ jump-multiset enumerator to D = 12). No wrong
statement, no failing construction. Repairs: (2,2,2,1..1) exception only for J >= 6; the sentence "q = 2 cores:
reach = sum condition except one vector at J = 6" is false at J = 7 (three more vectors; core has no shifts +-1);
Theorem A3 at J = 7 must exhibit the full shift set as a jump multiset (it is: rho = (1,5,7,6,2,4,3)). Reach table
reproduced in all 13 rows. Conjecture IS: no counterexample to D = 12.
Both referees agree, so written into README §21 as "Deals that use a hub more than once": Lemma 21.6, Proposition
21.7, Theorems 21.8 (J = 2 mod 4), 21.9 (smallest size 1, J = 3 mod 4), 21.10 (large middle hub), the Observation
(reach = sum condition in the table's ranges), the interval-support Conjecture. Not written as theorems: Theorem A3
(stems of length 3, J = 4..7, given stored cores) and Table 3.

### Unit 21 (run 30), 6 Dec 13:51 UTC

* Launched: referee FF (Sonnet; second referee for unequal4b Theorem B / Corollary B' and a3bool §3.1-3.3; dir
  src/attack2/referee_gadget_FF); jumps (Opus; literature on displacement multisets incl. juggling sequences, prove
  the interval-support conjecture, decide Conjecture G; dir explore/jumps); bp3 (Opus; a formula for the A = 3
  bottom puzzle BP_J on a residue class, by imposing structure in the SAT model; dir explore/bp3).
* Self: bookkeeping only.

### Referee FF (Sonnet), returned 6 Dec: gadget reduction and a3bool lemma

No gap in Lemma A, Theorem B, Corollary B' (unequal4b) or in the a3bool
top-layer lemma, parity, sum identities. Repairs: halving needs
(b,c) != (1,1) with {2,2,2}... as base case; say "if O' is empty" (already
in the README proof); Sigma b = J^2 + Delta in general. Report:
`src/attack2/referee_gadget_FF/REPORT.md`. With EE this makes two referees:
README now has Theorem 22.21 (odd J, one odd multiplicity, unconditional
for 5 <= J <= 33) and Lemma 22.22 (A = 3 top layer, puzzle BP_J).

### Helper jumps (Opus), returned 6 Dec

Literature: jump multisets = diagonal (Toeplitz) X-rays / displacement
patterns of permutations (Bebeacua-Mansour-Postnikov-Severini 2005; Nordh
2008, 2017; Li-Liu-Yao 2026). NP-complete in general; majorisation is the
known necessary condition; nothing found on interval supports. New, not
refereed: Lemma S (skew shape -> jump multiset), Theorem A (interval
support with one side <= 2). Interval-support Conjecture now checked for
all zero-free multisets of size <= 24. Lemma S alone Fails at 15 elements.
Conjecture G: T(a,b) never splits into two interval-support halves.
Coordinator: brute_check 7 (0 mismatches), sizes 10, 14, 16 all YES,
theoremA.py 16 verified. README s21 literature and evidence updated.
Next: two referees for Lemma S + Theorem A, then write as README lemmas.

### Unit 22 (run 31), 6 Dec 14:51 UTC

Launched referees GG (Opus) and HH (Sonnet) on jumps/REPORT.md: Lemma S,
Theorem A, Lemma R, no interval-support split of Q(a,b); neutral briefs,
own code required. Helper bp3 (BP_J formula, from unit 21) still running:
state recorded, nothing new started for it. Coordinator: own
implementation of Lemma S on 20,000 random (b, c): jumps as claimed.

### Referee HH (Sonnet), returned 6 Dec: jumps

No gap found in Lemma S, Ferrers, rotations, unimodal-cycle criterion,
Theorem A, Lemma R, the Q(a,b) no-split lemma. Wording points only
(statement of Theorem A to be written out; mirror via inverse; "h_1 = o_1"
needs alpha >= 2; sharpness count 47 is for zero-free). Own code: 20,004
Theorem A outputs on all 3,334 zero-free multisets with |X| <= 24, 6,000
random large, 26,089 Lemma S shapes. Report:
`src/attack2/referee_jumps_HH/REPORT.md`. Awaiting referee GG.

### Referee GG (Opus), returned 6 Dec: jumps; results now in README s21

No gap in Lemma S, Theorem A, Lemma R, Q(a,b) lemma; sharpness 47
reproduced. Repairs: unimodal-cycle criterion needs "sum 0" and a proof
(GG supplies one; not put in README); "skew shapes = order-preserving
realisations" holds for derangements only (321). With HH: two referees.
README: Lemma 21.11 (skew shapes), Theorem 21.12 (one side within {1,2}).
Report: `src/attack2/referee_jumps_GG/REPORT.md`.

### Unit 23 (run 32), 6 Dec 15:51 UTC

Launched two Opus helpers: jumps2 (interval-support conjecture beyond
min(M,m) <= 2: wider skew shapes, nested constructions, stronger
induction, one more literature pass) and gadget2 (uniform construction
for the gadgets {a,b}, {a,b,c}, {b,c,c} with the new tools). Helper bp3
(from unit 21) still running: files written at 15:51, state recorded.

### Helper jumps2 (Opus), returned 6 Dec

No proof of m = 3 or the full conjecture. Found: Conjecture H (positives
an interval, negative sizes with gaps <= 2): Observation, all 255,378
zero-free cases <= 18 elements; gap 3 Fails ({2,2,2,2,1,-3,-3,-3}).
Lemma I (skew shapes = non-nesting interval families), glue lemma,
Proposition L3 (width <= 3 as a level walk), Corollary U (small new class
by union of two Theorem 21.12 cases): written, not refereed. m = 3 by
skew shapes: Observation <= 20 elements. Dead ends in report s5.
Coordinator: H at sizes 8, 12, 14 all YES; the gap-3 example NO; corU.py
14 50 verified. README s21: conjecture paragraph added. Next: the m = 3
level walk (L3) is the concrete open step.

### Helper gadget2 (Opus), returned 6 Dec

Theorem 1: {a, a+1} is a gadget for every a (two Ferrers staircases with
one cell moved; argument written, not refereed). Lemma 3: same-parity
pairs split into two F(p,q) = 2P_p + R_2q; Conjecture F (F(p,q) is a jump
multiset): written proofs for q in {p, p+1}, p in {2q-2, 2q-1, 2q}, q = 1,
p = 0; Observation for all p, q <= 30 via symmetric designs. Not reached:
opposite-parity pairs with b >= a+3, triples W, L. Gadget Conjecture stays
a Conjecture. Dead ends in report s5. Coordinator: own code for Theorem 1,
a <= 79, jumps exactly 2Q(a,a+1); x -> 3x mod N permutations; gadget2.py 40
0 failures. Next: two referees for Theorem 1, Lemma 3, Lemma 4, s3 cases.

### Unit 24 (run 33), 6 Dec 16:51 UTC

Launched referees JJ (Opus) and KK (Sonnet) on gadget2 (Theorem 1,
Lemma 3, Lemma 4, s3 cases) and jumps2 (Lemma I, glue, L3, Corollary U);
and Opus helper confF (uniform construction for Conjecture F; opposite-
parity pairs if time). Helper bp3 (unit 21) still waiting on its own
background computation: state recorded.

### Referee JJ (Opus), returned 6 Dec: gadget2 and jumps2

No gap in Theorem 1, halving corollary, Lemma 3, Lemma 4, all s3 cases
(no missing small-parameter exceptions), {1,b} odd b, Lemma I (forward),
glue lemma. Repairs: Picture remark (every row length 1 <= r <= a works,
not only r = 1); Lemma I converse needs "no empty row"; Proposition L3
needs "sum X = 0"; Corollary U proof fails at M = 1 (statement true there
by mirror of Theorem 21.12; add M >= 2 or that sentence). Own code:
a <= 120, 113,828 interval families, 54,010 L3 data. Report:
`src/attack2/referee_gadget2_JJ/REPORT.md`. Awaiting referee KK.

### Referee KK (Sonnet), returned 6 Dec: gadget2 and jumps2; now in README

No gap in gadget2 (Theorem 1, halving, Lemma 3, Lemma 4, all s3 cases);
same repairs as JJ plus: say which modulus goes with which t; L3 needs
the constraint for i = 0..alpha and the sum condition. Corollary U proof
at M = 1 as JJ. Two referees: README Proposition 22.23 (gadgets {a,a+1},
F-split, proved F cases), Conjecture F; s21 paragraph (interval families,
Corollary U with M >= 2) marked Proved. L3 not put in README (needs
restating). Report: `src/attack2/referee_gadget2_KK/REPORT.md`.

### Helper bp3 (Opus), returned 6 Dec (launched unit 21, about 3.2 h)

No formula for BP_J. Found: displacement form (Lemma A), explicit zigzag
matching for the w part (Lemma B, B0 = {1,3,6} + odd >= 7), DCC pairing of
bottom cells by a period-6 formula; residual puzzle R_J = rainbow
translation tiling of J-2 fixed pairs. R_J solved (CP-SAT) for every
hooked J = 14..63 and 67, 71: 28 cores in bp3/certs_dcc.jsonl; INF at
J = 10, 11; timeouts 66, 70, 74, 75. Shifts look irregular. Dead ends:
riffle/halving/quarter skeletons (parity-flow obstruction sketched).
Coordinator: own checker from the tree definition, all 28 cores,
M = 2..40 and 100: pass. README Corollary 22.2 paragraph and Lemma 22.22
block updated (new J: 39, 42, 43, 46, 47, 50, 51, 54, 55, 58, 59, 62, 63,
67, 71; no referee re-check yet). Next: referee re-check of the cores and
of Lemmas A, B; a shift rule for R_J.

### Unit 25 (run 34), 6 Dec 17:51 UTC

Launched referee LL (Opus: re-check of the 28 bp3 cores from the tree
definition, Lemmas A, B, DCC pairing) and Opus helper bp4 (an explicit
shift rule for R_J, free to change the pairing). Helper confF (unit 24)
still running: state recorded.

### Referee LL (Opus), returned 6 Dec: bp3

All 28 cores pass (hypotheses literally; trees M = 2..60; hooked top;
1,114 negative controls rejected). No gap in Lemma A, Lemma B (J <= 400),
item 3, DCC pairing -> BP_J. Repairs: state the end pair (2J-3, 2J) for
J = 2, 5 mod 6; cite Lemma 22.22. R_J also has no solution at J = 7.
README updated. Report: `src/attack2/referee_bp3_LL/REPORT.md`. A second
referee for Lemmas A, B is still owed before they are written as Proved.

### Helper confF (Opus), returned 6 Dec (launched unit 24)

Conjecture F not settled in full. Written, not refereed: Folding Lemma
(a marked permutation of [1,n] folds to a centrally symmetric one of
[1,2n]), Block Lemma; Theorem 1: F(p,q) for every odd p >= 2q-1 (families
A, B); Theorem 2: even p >= 6q-2 and even 2q <= p <= (8q-8)/3 (families
C, D, E). Open: p < 2q-1 off the known lines (all of q > p+1), even p in
((8q-8)/3, 6q-2). Computer catalogue of 67 block families covers more of
the grid (p, q <= 150: 5,009 written, 11,892 catalogue, 5,749 open).
Literature: by Nordh Thm 15, F is a case of his open Conjectures 8, 10
(perfect extremal Skolem sets). Dead ends in the report. Coordinator: own
folding code, families A and B from the tables, odd p < 200, q <= 60:
4,330 builds, jumps exactly F(p,q), every odd p >= 2q-1 covered.
Large enumeration outputs (d7_*.txt, types_K*.txt, > 300 KB) not
committed. Next: two referees for Folding/Block Lemma and Theorems 1, 2.

### Unit 26 (run 35), 6 Dec 18:51 UTC

Launched referees MM (Opus) and NN (Sonnet) on confF (Folding Lemma,
Block Lemma, Theorems 1, 2 with families A-E, two dead-end arguments).
Helper bp4 (unit 25, shift rule for R_J) still running: state recorded.

### Referee NN (Sonnet), returned 6 Dec: confF

No gap in Folding Lemma, Block Lemma, Theorem 1 (A, B), Theorem 2
(C, D, E); own code p, q <= 200, 8,059 builds, sympy identities. GAP in
the dead-end claim "inserting a block at one cut cannot raise q": only a
necessary condition is shown, cut.py tests a stronger one, and the claim
is false in the folded model (F(2,2) -> F(2,3)) and at p = 0; not used
anywhere. "Identity is the only all-A design": fine for p = 0, wording
repair. Report: `src/attack2/referee_confF_NN/REPORT.md`. Awaiting MM.

### Referee MM (Opus), returned 6 Dec: confF; now in README

No gap in Folding Lemma, Block Lemma, Theorems 1, 2. D and E valid on
wider ranges with empty blocks (6q-4 <= p <= 8q-6; 2q <= p <= (8q-6)/3).
Dead-end "cut" claim: gap, false at p = 0; MM supplies an argument for
p >= 1 in the unfolded model (one referee's argument, not used). All-A
claim: add the step forcing p = 0. With NN: two referees. README Lemma
22.24 (folding), Theorem 22.25 (F(p,q) in three ranges). Note: gadgets
{a,b}, b >= a+4, need F with q >= p+2, still open. NN's remark: in the
folded model an inserted A block can raise q (F(2,2) -> F(2,3)) - a lead
for the open region. Report: `src/attack2/referee_confF_MM/REPORT.md`.

### Author back, 6 Dec about 19:20 UTC; literature helpers (three, Opus)

Author's reading: 27% weekly after 35 runs (Budget section). Author asked
what is new and for the literature check to be done here; he has
MathSciNet access and will run queries himself (the session cannot log
in; his Mac's folders are not offered to cloud sessions). Author's steer
(6 Dec): do the work here, aim at a notable result and help him speak to
it; do not frame next steps as "ask someone else".
Helper lit-jumps returned: Lemma 21.11 - two-path coding of 321-avoiding
permutations Classical (BJS; Claesson-Kitaev), Reifegerste has positive
jumps as non-nesting intervals; full multiset statement not found.
Interval support: only distinct-value cases known ({-k..k}, +-[1,a],
signed Langford +-[d,d+t-1] by Brown-Jordon / Jordon-Mitchell). F(2,q)
Classical (Linek via Nordh) - README "Open" corrected. Nordh's
conjecture still open in 2026. Report: `src/attack2/lit/REPORT_jumps.md`.
Helpers lit-growth and lit-families still running.

### MathSciNet, batch 1 (author's searches, 6 Dec): growth placements

Queries (Anywhere): graceful+tree+("longest edge"|"decreasing order"|
"edge by edge"): 0 results. graceful+tree+(greedy|ordered|"inductive
construction"): 48 (page 1 seen: nothing on length-ordered building).
"graceful tree conjecture"+(computer|verification|algorithm): 12.
"strongly graceful"|"alpha-valuation"|"α-labeling": 14. No title matches
our statement. To read (reviews requested from the author): MR3751840
Bell-Cummins-Horton-Pulleyblank "Oriented graceful labelings of trees"
(2017); MR3082442 Arumugam-Bagga "Graceful labeling algorithms and
complexity - a survey" (2011); MR2537369 Mavronicolas-Michael
"A substitution theorem for graceful trees" (2009); MR3363189
Haviar-Ivaska book (2015).

### MathSciNet, batch 2 (author's searches, 6 Dec): stem families

"symmetrical trees" AND graceful: 2 (MR0683976 Poljak-Sura 1982 "An
algorithm for graceful labelling of a class of symmetrical trees";
MR2532572 Yao-Cheng-Yao-Zhao 2009 "A note on strongly graceful trees").
"banana tree" AND graceful: 29 (page 1; relevant: MR2864053
Jesintha-Sethuraman 2011). (firecracker|olive|bamboo|lobster) AND
graceful: 60 (page 1; relevant: MR4007238 Luiz-Campos-Richter 2019,
MR3752589 Ghosh 2018). spider AND graceful AND legs: 12 (Panpa et al.
2025 at most five legs; Bahls-Lake-Wertheim 2010; Jampachon et al.
2014). Reviews to read first: MR0683976, MR2532572, MR2864053.
No title names stems with hubs of different sizes.

### MathSciNet, batch 3 (author's searches, 6 Dec): jump multisets

"X-rays of permutations": 3 (MR3191873 Brualdi-Fritscher 2014, 1
citation; MR2301096 Bebeacua-Mansour-Postnikov-Severini 2005, 7
citations). Review of MR2392605 Nordh "Perfect Skolem sets" read in
full: confirms parity+density conditions are NOT sufficient for
multisets, the conjecture is for sets only, extremal multi Skolem =
the X-ray problem; only 2 citing papers on MathSciNet. Linek/Langford
query: 5 (MR1808086 Linek 2001; Linek-Mor 2004; Linek-Jiang 1998;
Mor-Linek 2014). "321-avoiding" + skew shape + displacement: 0.
Nothing here states an existence theorem for multisets with interval
support. Still to see: the citing lists cp:2392605, cp:2301096,
cp:3191873 and the reviews of MR3191873, MR1808086.

### Unit 27 (6 Dec, 19:52 UTC): bp4 returned; first infinite A = 3 family, sent to referees

Helper bp4 (opus) returned `explore/bp4/REPORT.md`: for every
J = 7 (mod 16), J >= 55, an explicit BP_J solution = frame of three
long pairs (6,8), (7,k+7), (k+6,3k+5), Q = 3k+4, plus 32 reversal
blocks of dominoes with end points linear in i (J = 55+16i). Status:
argument written, not refereed. Dead ends kept in the report (DCC
shifts irregular; domino-only pictures killed by a flow count; other
residue classes open; J = 30 has a two-long-pair frame, not
generalised).
Coordinator's own check (`explore/bp4/coordinator_check.py`, written
from the report text only): for i = 0..399 (J = 55..6439) the cells
partition [1,2J], the images are {0} u [2,2J], the pair shifts are
[-k,k] minus {0,1} once each, and the minima are B0. Re-ran
`prove.py fam_K1mod4.json`: [True]*5.
Launched referees PP (opus) and QQ (sonnet) on bp4 Lemmas F, C, the
theorem, and bp3 Lemmas A, B (second referee owed). Literature helpers
lit-growth and lit-families still running. MathSciNet batches 1-3
from the author logged above.

Referee QQ (sonnet) returned (`referee_bp4_QQ/REPORT.md`): no gap in
bp3 Lemmas A, B, bp4 Lemma F, index reduction, Lemma C, Theorem
(J = 7 mod 16, J >= 55); own code i = 0..300; prove.py's walk judged a
valid all-i argument, its silent assumptions checked. Not refereed by
QQ: the Lemma 22.1 / Theorem 20.8 step. Waiting for PP.

### MathSciNet, batch 4 (author, 6 Dec): citing lists and eleven reviews

Jump multisets. cp:2392605 (Nordh 2008) = Brualdi-Fritscher 2014 and
Nordh 2010 (hardness). cp:2301096 (Bebeacua et al.) = 7: Amdeberhan-
Andrews-Ballantine 2023 (hook lengths), Rubey 2021 (ASM X-rays), Dahl
2015 (L-rays, a different projection), Brualdi-Fritscher, Blackburn et
al. 2010 (honeycomb arrays), Cavenagh-Wanless 2010 (transversals),
Nordh. None is about existence for repeated jumps on an interval.
Brualdi-Fritscher review: "construction methods, computer-generated
data, and a number of unsolved problems" - the one paper that must be
read in full (publisher PDF not fetchable from here; asked the author).
Linek 2001 review: odd differences 1,3,..,2m-1 on {1..2m+1} minus a
point (distinct values).

Trees. Poljak-Sura 1982 (review): "c-symmetrical equidescendent"
rooted trees are graceful, generalising caterpillars and symmetrical
trees; method = re-forming a graceful tree by changing edges.
Definitions not in the review. CONSEQUENCE: equal-hub S(J,A,M) is a
symmetrical tree (same number of children at each level from the
centre), so its gracefulness is Classical (Bermond-Sotteau 1976);
whether UNEQUAL hubs fall in the c-symmetrical equidescendent class is
open until the paper is read. Paper requested from the author
(Ars Combin. 14 (1982) 57-66). Growth-placement property unaffected.
Yao et al. 2009: strongly graceful, perfect matching, diameter <= 5.
Jesintha-Sethuraman 2011: caterpillars of equal fixed diameter merged
at an end vertex - different trees. Bell et al. 2017: oriented
graceful (each vertex a local max or min), spiders with 3-4 legs,
2-spiders, lobsters to 100 vertices: not a building-order property.
Mavronicolas-Michael 2009: substitution for trees of EQUAL size, so
not stems with hubs of different sizes. Arumugam-Bagga: algorithms
survey, nothing on order of edges.

Referee PP (opus) returned (`referee_bp4_PP/REPORT.md`): no gap in bp3
Lemmas A, B, bp4 Lemmas F, C, and the chain through Lemma 22.22 and
Lemma 22.1; trees built from definitions for J up to 4103; one prose
slip (8 growing blocks, not 10) fixed. Two referees + coordinator check
=> README **Theorem 22.26 (Proved)**: S(J,3,M), J = 7 mod 16, J >= 55,
M >= 2, centre-0 growth placement. bp3 Lemmas A, B now have two
referees (LL, PP; QQ a third).

Helper lit-growth returned (`lit/REPORT_growth.md`): the growth
property is Horton 2003 (already credited). New credits added to the
README: Van Bussel 2000 MSc thesis ("path-decreasing"; 4 trees on
n <= 17 have no zigzag growth labelling); Cahit 1975 for caterpillars
(by Horton's account, unopened); Kotzig 1984 possible prior conjecture
for Observation D (unopened). Equal-hub S(J,A,M) = symmetrical trees,
gracefulness Classical (Bermond-Sotteau 1976): credit note added at the
head of section 22. CORRECTION of my own wording to the author today:
in S(J,A,M), J is the NUMBER of stems and A their length; I had said
"stem length J" in chat and on the coordination page (page fixed).
What is ours, stated plainly: proofs that named infinite families have
growth placements with the centre at 0 (Horton and Fang only computed);
the jump-multiset results of section 21-22.
To read: Poljak-Sura 1982 (unequal hubs inside their class?),
Brualdi-Fritscher 2014, Kotzig 1984, Nowakowski-Whitehead 2001,
Guyer 2016.

### Two papers from the author (6 Dec, uploaded, not committed)

Edwards-Howard survey (2006), read pp. on Poljak-Sura: equidescendent =
any two non-leaf siblings have equally many descendants; c-symmetrical
= caterpillar with two isomorphic copies of a rooted tree glued at each
spine vertex. Coordinator's reading: unequal-hub stem trees with two
different hub sizes away from the root are NOT equidescendent, so
Theorems 22.19-22.21 are not inside Poljak-Sura (at most "all hubs
equal but one" is). README credit note updated; original still
unopened.
Brualdi-Fritscher 2014, full text read (headings, all theorems,
problems 3, 5, 6, 14, 18, 38, conjectures 2, 11): about counting
binary Hankel X-rays (tournament score vectors), palindromic and
binary X-rays, and permutations whose Hankel and Toeplitz X-rays are
both binary or equal. No existence theorem or conjecture for Toeplitz
X-rays (jump multisets) with repeated values on an interval. The
interval-support results and conjectures of section 21 are not in it.

Helper lit-families returned (`lit/REPORT_families.md`): gracefulness
of all three families is Classical. Equal hubs = symmetrical trees
(Stanton-Zarnke 1973, Poljak-Sura 1982, Rofa 2021; the Bermond-Sotteau
1976 scan contains nothing on trees - attribution warning). Unequal
hubs = generalized banana trees (Hrnciar-Monoszova 2007; Jesintha-
Sethuraman 2011 - already recorded in README section 21 from the PDF
the author supplied earlier). Equal-leg spiders: Bahls-Lake-Wertheim
2010. COORDINATOR ERROR, corrected: after the context break I told the
author that nothing covered unequal hubs and that Jesintha-Sethuraman
was "different trees"; the README already said otherwise. README head
note of section 22 rewritten. What is ours in sections 20-22 is ONLY
the centre-0 growth placement (edge-search property) for these
families, proved rather than computed.

### Kotzig 1984 (6 Dec): credit settled second-hand

Author supplied Gallian's survey (2001 ed.), Burgess-Danziger-Traetta
arXiv:2010.07231 and OEIS A033472; none mentions the T_m connectivity
question (they cite Kotzig 1984 for rC_s, a bound on 2-regular graphs,
and counts). Coordinator read Van Bussel's thesis section 1.2.3
directly: T_m = gracefully labelled trees, adjacent by moving one edge;
connectedness "remained a conjecture"; value-1 edge always
exchangeable. README Observation D now credited to Kotzig via
Van Bussel. Original still unopened (wanted, not blocking).

### Five more papers from the author (6 Dec, not committed)

Nowakowski-Whitehead 2001, Linek 2001, Billey-Jockusch-Stanley 1993,
Guyer 2016, Cahit-Cahit 1975: all read in the relevant parts; each
confirms a credit already given, none states a result of ours. Summary
in README section 19. Lead for sections 12-13: Nowakowski-Whitehead /
Cahit 1994 study zigzag labellings of 2-stars with the centre lowest,
via Skolem sequences - compare with the zigzag deals for legs of
length 2 before claiming anything there.

### Kotzig's 1984 abstract (programme booklet from the author, 6 Dec)

Abstract of the talk "Recent results and open problems in graceful
graphs": "New results on graceful labellings and their transformations
will be presented for ... 1. Trees ... For 1, transformation will be
described creating any graceful tree on n vertices from one such tree."
This conflicts with Van Bussel's "whether T_m is connected remained a
conjecture" unless Kotzig's transformations are richer than single edge
moves. README caution added under Observation D. The paper itself
(Congr. Numer. 44, 197-219) is now needed, not optional.

### MathSciNet, batch 5 (author, 6 Dec)

Kotzig 1984 = MR0777542, summary only: "(I) Constructions and
transformations are described which yield graceful numberings of trees
in a very effective way" - silent on connectedness. Its 4 citing
papers are all on unions of cycles; no follow-up on tree
transformations indexed. Brankovic-Reynolds 2022: 0 citations.
Van Bussel 2002 (12 citing) and Anick 2016 (3 citing): reviews read,
lists not seen. Cahit 1994 (MR1301398): 5 citing + 2 in reviews;
relevant ones are Nowakowski-Whitehead and Bell et al., both read.
Sheppard 1976 review: counts balanced graceful graphs by labelling
sequences. Stanton-Zarnke = MR0366712 (review exists, not read).
"signed Langford": 3 results incl. NEW Zhang-Cao, "Generalized signed
Langford sequences", J. Combin. Des. 34 (2026) MR5079467 - must be
checked against Theorem 21.12 / interval-support results.

Zhang-Cao 2026 (MR5079467), review read: signed / disjoint / absolutely
symmetric Langford sequences with differences [d, d+t-1], three
"generalized" types, existence for t >= 4d-4 or 8d-4 by d mod 3. The
only parameters are d and t, i.e. one consecutive block of DISTINCT
differences; nothing about repeated jumps. Definitions of the three
types not in the review, so "no overlap with Theorem 21.12 / 22.25"
is the coordinator's reading of the review, not of the paper.

### Unit 28 (6 Dec, 20:51 UTC): after Theorem 22.26 and the literature day

State: README Theorem 22.26 Proved (unit 27, referees PP, QQ). Credits
corrected through the day from seven literature rounds with the author
(MathSciNet batches 1-5, ten PDFs): growth property = Horton 2003 /
Van Bussel 2000; equal and unequal stem trees graceful = Classical
(symmetrical / generalized banana trees); Observation D = Kotzig 1984
(scan requested by the author from NYPL; abstract vs Van Bussel conflict
unresolved); jump-multiset results not found in print.
Launched (opus): bp5 (other residues of J for stems of length 3; frame
for J = 2 mod 4), bp4pic (a human picture / fewer blocks for the
32-block table), lit-2star (compare sections 12, 13, 20 with
Nowakowski-Whitehead 2001 on zigzag labellings of 2-stars). No own
computation this unit beyond bookkeeping.

Zhang-Cao 2026, PDF from the author, read (Def. 2.1, the three types,
Problems 5.1-5.5): every k in +-[d, d+t-1] occurs as a difference
exactly once; the types differ only in whether the two positions have
the same sign. No repeated values anywhere; open problems concern
tightness of t >= 4d-4 / 8d-4, disjoint and absolutely symmetric
sequences. Confirms: no overlap with Theorems 21.12, 22.25.

## Gallian 1989 survey read (PDF from the author, 6 Dec)

J. Graph Theory 13 (1989) 491-504, scanned, all 14 pages read. Kotzig 1984 is its reference [51] and is cited
once, in Section 6 (disconnected graphs): "In 1984 Kotzig [51] once again investigated the gracefulness of rC_s
as well as graphs that are the disjoint union of odd cycles ... concludes with an elaborate table". Nothing about
trees in [51], nothing about transformations between graceful trees, and the survey has no tree section beyond
caterpillars and lobsters. So it neither confirms nor contradicts Van Bussel's account of T_m. Observation D
wording stays as is until the Congressus Numerantium 44 scan arrives.

## lit-2star returned; author's steer (6 Dec)

Helper compared README 12/13/20 with Nowakowski-Whitehead 2001: for legs of length 2, zigzag deal = ordered
graceful labelling with centre lowest; Lemma 11 = NW Lemma 1; zigzag deal for k = 0,1 mod 3 = NW Theorem 6.
Not in NW: k = 2 mod 3 centre-0 deal, recursive rule, longer legs, section 20. One credit note added in README
section 12; report in lit/REPORT_2star.md, scripts in lit/2star/. (Helper's count 1168 vs NW's printed 1044 at
m = 9 is unexplained; not pursued.)

AUTHOR'S STEER: stop spending effort on who-did-what; attribution in one line and move on. Conjectures A and B
are jumping-off points; put the units into work that could help solve the problem. Added to CLAUDE.md.
No further literature units unless a claim is about to be called new.

## Unit 29 (6 Dec, evening): the spider theorem (author: "Start with the spider theorem")

Target: Conjecture S (README 13) as a theorem: every spider has a valid deal. Three opus helpers launched:
spiderEq (equal legs, every K and L, window deals) -> explore/spiderEq/; spiderOffset (offset-c deals: longest
legs zigzag on the top numbers first; find a statement closed under induction) -> explore/spiderOffset/;
spiderMix (composition rules beyond Theorem 13; two leg lengths) -> explore/spiderMix/. bp5 and bp4pic from
unit 28 still running. Hand-backs to be saved with save_handback.py into each directory as REPORT.md.

## spiderMix returned (6 Dec, unit 29)

Report: explore/spiderMix/REPORT.md. (1) Theorem A, split fattening: Theorem 13 with the window [-m,m] split into
symmetric self-similar blocks, each block carrying a different spider of the same size; smallest case
S + T0 + 2m*T1. Helper's proof + my own check from the statement (coordinator_check.py: 6000 glued deals,
m = 3..6, n = 2..6, 0 failures). (2) Prime obstruction: every window gluing gives 2M+1 = (2m+1)(2n+1), so
window rules can never give a full two-length family; smallest leaf-free spider out of reach (2,2,2).
(3) Conjecture TB (top blocks): every multiset of >= 2m+2 legs of length >= 2 is a deal using only labels and
numbers m+1..m+N; checked m <= 6, N <= 26..32; implies Conjecture S for spiders with >= 2L+3 legs
(L = shortest leg). This is the same object as spiderOffset's offset deals. Referees RR (opus), SS (sonnet)
launched on Theorem A, B1-B3, prime obstruction, TB implication. Not in README yet.

## Referees RR, SS on split fattening (6 Dec): no gap; README Theorem 13A

Both rebuilt the construction with their own code (RR 5,400 random + 2,030 exhaustive; SS 11,014 + 396; negative
control fails as it should). Corrections accepted: TB implication only for leaf-free spiders; prime obstruction
excludes prime 2M+1 only (top-block form of 13A reaches 3*prime, e.g. {2^14}); m >= 1. README section 15 now has
Theorem 13A (Proved), the obstruction (Proved), Conjecture TB with its checked ranges.

## bp5 returned (6 Dec): A = 3 for every J = 2, 3 mod 4 (J >= 14, 19), not yet refereed

Report explore/bp5/REPORT.md. Four linear families with period 2 in K (J mod 8) + 11 single solutions; new frame E
for J = 2 mod 4. Coordinator re-ran prove.py and cert5.py on A-D (all pass), check5.py at J = 38, 46, 54, 502,
lemmaF.py to K = 120. Referees TT (opus), UU (sonnet) launched. Still open: J = 0, 1 mod 4 (even Delta, needs a
different top), J = 10, 15 solver only.

## Unit 30 (6 Dec 21:52 UTC, scheduled)

State: running from earlier units: spiderEq, spiderOffset, bp4pic, referees TT and UU (bp5). Done since unit 29:
spiderMix -> README Theorem 13A (Proved, referees RR, SS), gluing obstruction, Conjecture TB; bp5 report.
This unit: one new opus helper, topblock2 (explicit top block at offset m for k legs of length 2, every
k >= 2m+1; the smallest case of Conjecture TB and the missing non-window ingredient) -> explore/topblock2/.
Own note: for legs of length 2 a top block is a pairing (u, v) of [m+1, m+2k] with the differences equal to the
outer labels; if every leg goes down (v < u) then Sum O = Sum I - Sum O, so 3 | k(2m+2k+1): Lemma 11 with an
offset, matching the helper's zigzag-only observation.
Spider search beyond 37 vertices (FREE=1 spiderzig): n = 38 did not finish within its 25-minute limit, so the
bound stays n <= 37; not pursued (a faster search would be needed).

## Referees TT, UU on bp5 (6 Dec): no gap; README Theorem 22.27 (Proved)

S(J,3,M), M >= 2, centre-0 growth placement for every J = 3 mod 4 >= 19 and J = 2 mod 4 >= 14. TT: hand
derivation of frame E and index sets, own symbolic certificate, 796 trees, 1144 + 1742 negative controls. UU:
every J 14..1100 built end to end, samples to 12007; found cert5.py's finite bound too small (I0+2), repaired to
i <= 17, checked to 150. Wording notes applied in README (T = H - J for even J; uncovered small J listed).
Open for A = 3: J = 0, 1 mod 4; J = 10, 15; a picture.

## spiderOffset returned (6 Dec): CONJECTURE S FAILS

S(44,2,1) (legs 44, 2, 1; 48 vertices) has no valid deal. Confirmed by my own DFS from the definition
(explore/spiderOffset/coordinator_check.cpp: L = 43 exists, 44 none in 13,492 nodes, 45 exists; also (99,2,2)
none). More failures: (L,2,1) for 20 values of L <= 490, all = 5 or 14 mod 15; (L,2,2) for L = 99, 159, 324.
Helper also: Spiral Lemma, explicit deals for (L,2,1) with L != 5, 14 mod 15, Pumping Lemma (argument written,
not refereed); offset deals and peeling are dead ends (data in report). Bug: src/spiderzig.cpp had used[256];
fixed to used[4096] (n <= 37 results unaffected). The helper's pkill killed my n = 38 run of spiderzig; my new
exhaustive search coordinator_all.cpp is much faster: no failure for n <= 41 so far, 42..47 running.
README 13 now says Conjecture S Fails; replacement Conjecture S' (at least four legs). Conjecture TB unaffected.
Consequence for the plan: the target is no longer "every spider"; it is spiders with many legs (TB) and an
exact description of which three-leg spiders fail.

## Unit 31 (6 Dec 22:51 UTC, scheduled)

After Conjecture S failed (entry above). Running from earlier units: spiderEq, topblock2, bp4pic.
Own work: exhaustive search of all spiders (coordinator_all.cpp): no failure for n <= 43; m = 43..47
(n = 44..48) running as background jobs (results to be recorded next unit). Scan of four-leg and three-leg spiders
with one long leg (L <= 400, 22 short-leg patterns, scratch scan4.sh) running, to test Conjecture S' (>= 4 legs).
Launched: referees VV (opus) and WW (sonnet) on the non-existence claims, the Spiral Lemma, Theorems A and B of
spiderOffset, and the Pumping Lemma.

## topblock2 returned (6 Dec, unit 31)

Report explore/topblock2/REPORT.md; verify.py re-run by coordinator (822 blocks valid). Top blocks of k legs of
length 2 at offset m: (1) necessary k >= 2m+1 (short sum argument); (2) five explicit families k = 2m+1, 2m+2,
3m+2 (m odd), 4m+1, 4m+2; (3) hole insertion at a split, ladder cap, ladder wrapper => all k >= 2m+1 follows
from the window 2m+3 <= k <= 6m+4; (4) negative: no recursion can reach 2m+3 <= k <= 4m+2, needs a direct
two-parameter family (not found); (5) Observation: window exists for all m <= 8 (solver). Not refereed.
Exhaustive spider search: n = 44 run hit one UNRESOLVED (6,5,3^4,2^10) at the 50M node cap (many legs; DFS
order is poor there); n = 45..48 still running; (44,2,1) reported NONE by the n = 48 run as expected.

## bp4pic returned (6 Dec): a picture for the block tables

Report explore/bp4pic/REPORT.md, walk in walk_oddK18.txt, drawing fam_oddK18_K21.svg. The line 0..4K+2 splits
into four quarters; each half of each quarter is mirrored across the quarter's centre (8 nested-arc blocks);
18 constant repair arcs near multiples of K/2 fix the frame's holes. One table (fam_oddK18.json) for every odd
K >= 13 (J = 7 mod 8, J >= 55). All earlier tables (bp4, bp5 A-D) have the same 8 mirrors, only repairs differ.
Coordinator re-ran cert.py (symbolic True on all five sets; brute force i <= 200). Not refereed; no new coverage
(22.27 covers these J); value is the human-readable certificate. Open: derive the repairs by hand (solver lower
bound 14 repairs).

## Referees VV, WW on spiderOffset (6 Dec): no gap; README Spiral Lemma and Theorem 13.1 (Proved)

VV: counterexamples by two methods, scan to L = 490 reproduces the lists; Spiral Lemma exhaustive m <= 18, holds
without the no-core hypothesis (core holes face max Lo) - README states that form; complete proofs of all eight
families; Pumping Lemma needs a definition of the next gap set and the Lo/Hi split step (supplied) - recorded as
a method. WW: exhaustive (L,2,1) L <= 200, (L,2,2) L <= 170, same failure lists; lemma exhaustive m <= 13;
families to L = 3000. Four-leg scan so far: (L,2,1,1), (L,2,2,1), (L,2,2,2) have deals for all 6 <= L <= 400.
Exhaustive all-spider search: n <= 43 clean; (6,5,3^4,2^10) at n = 44 resolved by spiderzig (deal exists);
n = 44..48 runs continuing.

## Search results (6 Dec, late)

All spiders n <= 44: every one has a deal (coordinator_all.cpp; the single node-cap case (6,5,3^4,2^10) has a
deal by spiderzig). n = 45..47 still running; n = 48 run: (44,2,1) NONE, (25,3,3,2^8) unresolved at the cap so
far. Four-leg scan, 6 <= L <= 400: no failure for short legs (2,1,1), (2,2,1), (2,2,2), (3,1,1), (3,2,1),
(3,2,2), (3,3,1), (3,3,2), (3,3,3), (4,1,1), (4,2,1); remaining patterns running. README 13 updated.

Four-leg scan finished (6 Dec): all 22 short-leg patterns (19 with three short legs, 3 with four) have a deal for every 6 <= L <= 400, no timeouts. README 13 updated.

## Unit 32 (6 Dec 23:45 UTC, started by hand; author: "Don't wait on me to start")

Plan agreed with the author: (1) direct rule for top blocks of legs of length 2 in the window, (2) why L = 44
fails, (3) top blocks beyond length 2 after (1), (4) referee topblock2 and bp4pic, settle smallest counterexample.
Launched three opus helpers: topblock3 (two-parameter family in the window, structured-solver stretch) ->
explore/topblock3/; topblock4 (fixed m, every k, by a cap surgery that keeps m) -> explore/topblock4/; why44
(classify all deals of (L,2,1), exact failing set, hand proof for 44) -> explore/why44/. spiderEq still running.
Referees for topblock2 and bp4pic go out next unit. Exhaustive search: n <= 45 clean; 46, 47 running.

## Unit 33 (6 Dec 23:51 UTC, scheduled)

Running: spiderEq, topblock3, topblock4, why44 (unit 32). This unit: the referees held over from unit 32:
XX (opus) and YY (sonnet) on topblock2 (Lemma N, families B1-B5, C1-C4, hole obstruction D); ZZ (opus) on the
bp4pic mirror picture and walk certificate. Exhaustive search state: m=45:  m=46:  m=47: NONE: 44 2 1;UNRESOLVED: 25 3 3 2 2 2 2 2 2 2 2;UNRESOLVED: 21 2 2 2 2 2 2 2 2 2 2 2 2 2; 

## Referee ZZ on bp4pic (7 Dec 00:10 UTC): no gap; picture paragraph in README after 22.27

Walk certificate read line by line (all abutments identities in K; tightest piece C has length 1 at K = 13);
exact check i <= 500; trees to J = 4007; 240 perturbations rejected. All ten known tables have exactly 8 growing
blocks = half-quarter mirrors. New: after the 8 mirrors are fixed, the 18 repairs of fam_oddK18 are the unique
completion and can be derived by hand in seven forced steps. Corrections to the helper's prose about where the
repairs sit (short ones near 0, 3K/2, 2K, 5K/2; long ones include four between quarter boundaries).
Open: derive the mirrors' end constants.

### Between units, 7 Dec: top blocks refereed; topblock4 back

* Referees XX (opus) and YY (sonnet) on `explore/topblock2`: no gap found. README §15 now records Lemma N, the zigzag condition, five families, hole insertion, reduction to the window, hole obstruction as Proved. Wording fixes taken: "shape is forced" (not the block); obstruction covers contiguous sub-blocks only. Observation from both: smallest block containing a hole has k = 6m+5 (m ≤ 5).
* `explore/topblock4` returned: merge lemma, families H_2, H_5, H_8, recursion T → 3T+s+e; claims every k ≥ 3 at m = 1 and every k ≥ 5 at m = 2. Own check: families T ≤ 60, m = 1 k ≤ 300 pass. Referees AA (opus), BB (sonnet) started.
* 48-vertex spiders: the two node-cap cases (25,3,3,2^8), (21,2^13) have deals (CP-SAT, re-checked from the definition). (44,2,1) remains the only 48-vertex spider found without a deal; n = 46, 47, 48 runs still going.

### Between units, 7 Dec (2): returns and referees

* topblock4 referees AA (opus), BB (sonnet): no gap. Offset 1, every k ≥ 3: Proved (README §15). Offset 2: verified with a written argument, depends on len2 caps. Fixes: 19 stored blocks; closure argument and explicit H_5 are in AA's report.
* spiderEq returned: K legs of length 4, closed formulas for every K (own check K ≤ 803). Referee DD (sonnet): no gap, exposition incomplete, full bookkeeping supplied. Referee CC (opus) out.
* why44 returned: Theorem W (exact failing set of (L,2,1), period 45045), tent-map picture, alternation theorem (hand for L ≥ 517). New counterexamples (727,3,1), (L,2,2) at 549, 744, 879, 1074, 1269. Own check: rule reproduces my 20 failures L ≤ 490; (727,3,1) NONE (404,541,331 nodes), (726,3,1) EXISTS, (549,2,2) NONE. Referees EE (opus, proof), FF (sonnet, computations) out.
* To do after: promote len2 caps (needs referee pass) to make offset 2 Proved; README §13 update for Theorem W and (L,3,1) once EE/FF report.

### Unit 34, 7 Dec 00:51 UTC

* Booked the returns since unit 33 (see the two "between units" entries): top blocks for length 2 Proved (XX, YY); offset 1 every k ≥ 3 Proved (AA, BB); Theorem 13.2 (K legs of length 4, every K) Proved (CC, DD) and written into README §13; why44 report (Theorem W, tent-map picture, (727,3,1)) with referees EE, FF still out; topblock3 helper still running; topblock4 helper stopped after it looped resending its report.
* Exhaustive spiders: n = 46 clean (89,111 spiders, none, unresolved 0). README §13 now says n ≤ 46. n = 47, 48 still running.
* Launched: helper topblock5 (opus): base blocks and closure for offset 3 (then 5). Referees GG (opus), HH (sonnet) on the length-2 caps of src/rules/len2, to promote them and with them "offset 2, every k ≥ 5".

### Between units, 7 Dec (3)

* Referees GG (opus), HH (sonnet) on src/rules/len2: no gap; GG wrote the hand bookkeeping for all six caps and an n-free symbolic check. README: "all legs of length 2, every k" promoted to Proved; with it "offset 2, every k ≥ 5" Proved. Exposition fixes for REPORT.txt noted in GG/HH reports (side conditions, thresholds can be lowered, "a-b" notation).
* Referee FF (sonnet) on why44 computations: all reproduce (L ≤ 1266 exact match, 55 failures; twelve rows to L = 5000; (727,3,1) smallest of its shape; non-alternating deals end at L = 32, enumerated to 1081). README §13 "Which L fail" added as Observation; EE (proof) still out.
* topblock3 returned (duality frame: CP(m,s) gives blocks with 2m+1+s and 4m+2−s legs; explicit s = 0,1,2,m−1,m,m+1; Observation whole band m ≤ 60). Own check m ≤ 8, 88 blocks. Referees JJ (opus), KK (sonnet) out.

### Between units, 7 Dec (4)

* Referees JJ (opus), KK (sonnet) on topblock3: no gap. README §15: band 2m+2..4m+2 = CP(m,s) (duality, Proved), explicit lines, Observation m ≤ 60, split bound T ≥ m + k/2 (JJ only). Open: explicit CP for 3 ≤ s ≤ m−2; window 4m+3..6m+4.

### Unit 35, 7 Dec 01:51 UTC

* Booked since unit 34: len2 rule and offset 2 Proved (GG, HH); band 2m+2..4m+2 = CP(m,s) Proved (JJ, KK); Theorem W computations reproduced (FF), proof referee EE: no mathematical gap but write-up incomplete (constants inconsistent, mstar.py unsound, own certificate threshold 288) -> helper writing why44/PROOF.md, then two fresh referees.
* Exhaustive spiders: n = 47 clean (105,534 spiders). So (44,2,1) is the smallest counterexample to Conjecture S unless another 48-vertex spider fails; n = 48 run still going, third node-cap case (8,5,3^4,2^11) sent to CP-SAT.
* Told the Visual proof session that Conjecture S fails (message, information only).
* Launched (opus): cpsum (explicit CP(h,s) for general s); spiderEq5 (K legs of length 5, 6). Still running: topblock5 (offset 3), Theorem W write-up.

### Between units, 7 Dec (5)

* cpsum returned: explicit CP(h,s) for every (h,s) (identity, R7, slide). Own check via own frame: every k in the band, m ≤ 120, 14,640 blocks. Referees NN (opus), OO (sonnet): no gap; NN supplied the missing patch tables. README §15: whole band 2m+2..4m+2 explicit for every m, Proved. Remaining for length-2 top blocks at general m: the window 4m+3..6m+4 (then every k follows by the reduction).
* why44/PROOF.md written (hand threshold L ≥ 476; two source steps replaced; two certificates). Referees LL (opus), MM (sonnet) out.

### Unit 36, 7 Dec 02:51 UTC

* Booked since unit 35: whole band 2m+2..4m+2 explicit for every m, Proved (cpsum; NN, OO). why44/PROOF.md refereed by LL (opus): no gap, six minor points; MM (sonnet) still out.
* Exhaustive n = 48 run finished: 124,730 spiders, NONE = 1 ((44,2,1)), node-cap UNRESOLVED = 5. Three of the five have deals (CP-SAT, re-checked from the definition): (25,3,3,2^8), (21,2^13), (8,5,3^4,2^11). The last two, (6,5,5,3,3,3,2^11) and (6,4,4,3,3,3,2^12), also have deals (CP-SAT, verified). So (44,2,1) is the smallest counterexample to Conjecture S and the only one on 48 vertices; README §13 says so; solver and verifier saved as spiderOffset/coordinator_sat.py, coordinator_vfy.py.
* Launched (opus): window (direct construction for 4m+3 ≤ k ≤ 6m+4). Still running: topblock5 (offset 3), spiderEq5 (legs of length 5, 6), referee MM.

### Between units, 7 Dec (6)

* Referee MM (sonnet) on why44/PROOF.md: no gap; own exhaustive enumeration L ≤ 362, window lemma tested at 189,460 prefixes, brute-force spiral classification m ≤ 478, candidates and alive classes reproduced. With LL: Theorem W recorded in README §13 as Proved (computer-assisted), with the hand/computer split stated. Referee notes appended to PROOF.md.

### Unit 37, 7 Dec 03:51 UTC

* State of long work: helpers window (4m+3..6m+4), topblock5 (offset 3), spiderEq5 (legs of length 5, 6) all still running; nothing new started for those questions.
* Own work: end-to-end check of the stacking consequence, from the definition of a graceful labelling. Tree = one leg of length m plus k legs of length 2; labels: centre 0, long leg zigzag 0,m,1,m-1,..., short legs from the explicit top block (cpsum.solve + topblock3/frame.frame), k = 2m+1+t, 1 ≤ t ≤ m+1. `python3 src/attack2/explore/newshape/endtoend.py 200`: vertex labels 0..N once and edge labels 1..N once for all m ≤ 200, 2m+2 ≤ k ≤ 3m+2: 20,300 trees, 0 failures. (The upper half 3m+3..4m+2 uses the second frame; rebuilt earlier by referee OO for m ≤ 150, not re-run here.)
* README §15: Corollary added (one leg of length m plus k legs of length 2 is graceful for 2m+1 ≤ k ≤ 4m+2; every k at m = 1, 2). Not searched for in the literature; a search was offered to the author, not yet approved.
* Launched (sonnet): referee PP on the split bound T ≥ m + k/2 (second check; JJ was the first). Result pending.

### Between units, 7 Dec (7)

* Helper window returned (`src/attack2/explore/window/REPORT.md`): the window is half closed. Family E(m,u): explicit block for every even k = 4m+2+2u, 0 ≤ u ≤ m+1 (two mirror combs + a CP(m,u) core); family R3: k = 6m+3. Open: odd k = 4m+3, 4m+5, …, 6m+1 (m values per m); solver blocks exist at m = 3, 6, 7 for k = 4m+3, period-3 comb structure. Dead ends recorded in the report.
* Own check (`explore/newshape/own_window.py 150`, independent checker): 11,775 blocks, 0 failures.
* Launched referees QQ (opus), RR (sonnet) on families E and R3. Status until they report: awaiting referees.

### Between units, 7 Dec (8)

* Referees QQ (opus) and RR (sonnet) on window families E and R3: both no gap; QQ also ran E with every CP solution for m ≤ 4 (358 blocks). Five wording corrections (d < inner; G ⊂ [u+1, t] is where u ≤ m+1 is used; R3 wording). README §15: "Half of the window (Proved)"; corollary extended to even k ≤ 6m+4 and k = 6m+3. Open: odd k in [4m+3, 6m+1].

### Between units, 7 Dec (9)

* Referee PP (sonnet) on the split bound: no gap; wording fix ("at least one summand ≤ T", not "exactly one"); own enumeration m ≤ 3, k ≤ 9, 0 violations; bound tight at (1,4),(1,6),(1,8),(2,6),(2,8),(3,8); k = 2m+1 blocks have no split in range. README split bound now Proved (JJ, PP).

### Unit 38, 7 Dec 04:51 UTC

* State of long work: topblock5 (offset 3; round-robin solver on the missing base cases, 17 missing after round 0) and spiderEq5 (legs of length 5, 6) still running.
* Own work: end-to-end graceful check for the window families: `python3 src/attack2/explore/newshape/endtoend2.py 200`: one leg of length m + k legs of length 2 with k = 4m+2+2u (0 ≤ u ≤ m+1) and k = 6m+3, all m ≤ 200: 20,700 trees, labelling checked from the definition, 0 failures. README corollary observation line updated.
* Launched (opus): windowodd — explicit family for odd k in [4m+3, 6m+1] (routes: E-like frame with an outlier, R3 deformed, m mod 3 templates, odd-from-even surgery, merge lemma at offset m). Result pending.

### Unit 39, 7 Dec 05:51 UTC

* State of long work: windowodd, topblock5, spiderEq5 all still running; nothing new launched this unit.
* Own work: stacking on any base. `python3 src/attack2/explore/newshape/anybase.py 12`: every spider with m ≤ 12 edges that has a deal (267; none for the two-leg spiders (4,2), (3,3), (7,5), (6,6)) under every explicit block at offset m (band lower half, family E, R3): 6,288 trees, all graceful from the definition. README corollary now states the general form (any base with a deal + k legs of length 2).

### Between units, 7 Dec (10)

* Helper windowodd returned (`src/attack2/explore/windowodd/REPORT.md`): new frame W3 (family E's mirror frame plus a 3-cycle gadget). Family G(m,v), m ≥ 3, 0 ≤ v ≤ m−3: k = 4m+3+2v, i.e. every odd k from 4m+3 to 6m−3 (core = CP(m−1, v+3)). Family T1(m), m even: k = 6m−1. Open after this: k = 6m+1 (m ≥ 3) and k = 6m−1 (m odd ≥ 3); solver blocks for both, 3 ≤ m ≤ 24 (Observation). Twelve dead ends in the report.
* Own check (`explore/newshape/own_odd.py 200`, own checker): 19,701 G blocks and 100 T1 blocks valid; each also gives a graceful spider with a zigzag long leg, checked from the definition.
* Launched referees SS (opus), TT (sonnet). Status: awaiting referees.

### Between units, 7 Dec (11)

* Helper spiderEq5 returned (`src/attack2/explore/spiderEq5/REPORT.md`): K legs of length 5 have a deal for every K ≥ 1 — three families K = 3a+3, 3a+4, 3a+5, each three fat groups A, B, C plus three single legs; complete written argument (moves, number tiling, label tiling, decrease). Method: infinite-width limit (6 three-group shapes), then exact search for the single legs. Length 6: no rule; K = 2 impossible ((6,6) has no deal; also (3,3), (7,7)..(10,10)); no 2- or 3-group limit shape. Earlier fatk.py symmetry-breaking flaw noted (conclusion stands for large widths).
* Own check (`explore/newshape/own_len5.py 3000`): every K ≤ 3000 graceful with decreasing legs, from the definition.
* Launched referees UU (opus), VV (sonnet) on the length-5 theorem. Awaiting referees.
* Referee TT (sonnet) on windowodd families G, T1 and the W3 frame lemma: no gap; five wording corrections; rebuilt 19,701 + 150 blocks, identical to the code. SS (opus) still out.

### Between units, 7 Dec (12)

* Referee VV (sonnet) on the length-5 theorem: no gap; symbolic check of moves, decreases, both tilings (every (family, level) and patch entry once), deals rebuilt from the report's tables for K ≤ 3000, identical to rule5.py. UU (opus) still out.

### Between units, 7 Dec (13)

* Referee SS (opus) on windowodd: no gap (frame lemma, G, T1); G works with any CP solution (29,379 blocks, m ≤ 9); G rebuilt to m = 300 (44,551). With TT: Proved. README §15: odd sizes block; "what is left of the window": k = 6m+1 (m ≥ 3) and k = 6m−1 (odd m ≥ 3). Corollary range updated.

### Between units, 7 Dec (14)

* Helper topblock5 returned (`src/attack2/explore/topblock5/REPORT.md`): the merge recursion closes at offsets 3 and 5. Claim: a top block of k legs of length 2 exists at offset 3 for every k ≥ 7 and at offset 5 for every k ≥ 11 (finite base: 44 blocks at m = 3, 75 at m = 5, in `bases5.json`; classes e ∈ {1, −1, 3}; source lemma + strong induction). Side observations: class starts L_e are exact minima (CP-SAT UNSAT, LP relaxation infeasible) and grow about 5.4m; no hidden structure in the base blocks. Lessons on solver workers recorded.
* Own check (`explore/newshape/own_off35.py 1500`, own checker): every k from 2m+1 to 1500 at m = 3, 5 valid, and each gives a graceful spider with a zigzag long leg.
* Launched referees WW (opus), XX2 (sonnet). Awaiting referees. If confirmed, offsets 3 and 5 close the two open window lines (6m+1; 6m−1 for odd m) at m = 3, 5 only; the lines stay open for m = 4 and m ≥ 6.

### Between units, 7 Dec (15)

* Referee XX2 (sonnet) on topblock5: no gap; closure arithmetic to T = 300,000 by own program, all 119 stored blocks valid with split and top, every k ≤ 3000 rebuilt, 4,000 random merges with own merge. Rests on the cited family proofs H_2, H_5, H_8 for every T (tested T ≤ 120). WW (opus) still out.

### Between units, 7 Dec (16)

* Referee UU (opus) on the length-5 theorem: no gap; hand check of all 18 leg types, both tilings, decreases, u-ranges; deals rebuilt from the tables for K ≤ 3100. With VV: Proved. README Theorem 13.3 added, with the length-6 findings ((6,6) fails; no 1-3 group limit shape).

### Between units, 7 Dec (17)

* Referee WW (opus) on topblock5: no gap; re-derived L1, L2 and the families H_2, H_5, H_8 for general offset; stored ranges match; every k ≤ 3000 rebuilt with own families and merge. Corrections: "stored range cannot be avoided" holds only for single merges in this recursion (reworded in README as an observation about this recursion); "L_e minimal" is Observation. With XX2: offsets 3 and 5 Proved. README §15 block added; corollary now every k ≥ 2m+1 at m = 1, 2, 3, 5.

### Unit 40, 7 Dec 06:51 UTC

* Since unit 39 (entries 10-17 above): odd window sizes Proved (SS, TT); legs of length 5 Proved (Theorem 13.3; UU, VV); offsets 3 and 5 Proved (WW, XX2). No helper was running at the start of this unit.
* Launched (opus): windowlast — explicit families for the two remaining lines k = 6m+1 and k = 6m−1 (m odd). Launched (opus): top3 — start the theory of top blocks of k legs of length 3 (lower bound, existence table, first explicit family, frame).
* Own work: map page brought up to date (window, offsets 3 and 5, the graceful family, legs of length 5).

### Unit 41, 7 Dec 07:51 UTC

* Helper top3 returned at about 07:20 (`src/attack2/explore/top3/REPORT.md`; saving was delayed about half an hour by a tool outage). Claims, unrefereed: Lemma N3 — a top block of k legs of length 3 at offset m needs k ≥ 2m+1 (sum argument: Σ(x2+x3−L2−L3) = 0 and each leg contributes ≥ 3·min − max); at k = 2m+1 all legs zigzag, three forced bands, blocks = ordered pairs of CP(m,0) solutions (counts 4, 36, 784, 59536 for m = 1..4). Existence table m ≤ 6, k ≤ 3m+12: exactly k ≥ 2m+1. Family F2: explicit k = 2m+2 for every m (two doubling pieces + three tight legs). Hole insertion for any leg length; split bound 2k ≤ 3(T−m); perfect ladders (Observation, m ≤ 3). No CP-type frame for a range of k. Dead ends in the report.
* Own check (`explore/newshape/own_top3.py 500`): F2 valid and gives a graceful spider on a zigzag long leg for every m ≤ 500; own brute force: no block for k ≤ 2m, blocks at 2m+1 and 2m+2, m = 1, 2, 3.
* Launched referees YY2 (opus), ZZ2 (sonnet) on N3, F2, hole insertion and the split bound. Awaiting referees.
* Helper windowlast (last two window lines) still running.

### Between units, 7 Dec (18)

* Helper windowlast returned (`src/attack2/explore/windowlast/REPORT.md`): two explicit families close both remaining lines. Q(m): k = 6m+1, every m ≥ 1 (9 groups: two-piece rotations b1 → Y, b2 → b1, Y → b2 plus 3 single difference legs). P(m): k = 6m−1, every m ≥ 3, odd and even (12 groups, 6 difference legs). Same picture as R3 reversed; a "ladder" R3-type → Q → P. Merge route shown impossible (k ≥ 6m+3). Useful filter: Σ inners = 2Σ outers − 2Σ(d of difference legs). Dead ends in the report.
* Own check (`explore/newshape/own_last.py 1000`): both families typed from the written tables, valid for every m ≤ 1000, and graceful on a zigzag long leg.
* If the referees agree, the window is complete, and with the Proved reduction: a top block of k legs of length 2 at every offset m ≥ 1 for every k ≥ 2m+1. Launched referees AB (opus; Q, P and the whole assembly: reduction re-derived, coverage table, rebuild) and AC (sonnet; Q, P symbolic, coverage map by program). Awaiting referees.

### Between units, 7 Dec (19)

* Referee AC (sonnet) on windowlast: Part A (Q, P) no gap, rebuilt from the tables for m ≤ 1000, identical to the code, every named set checked m ≤ 400. Part B: coverage map by program, every (m, k) with 3 ≤ m ≤ 80, 2m+1 ≤ k ≤ 6m+4 built from repo code and valid (13,260 cases, none missing). AB (opus; assembly) still out.

### Between units, 7 Dec (20)

* Referee AB (opus) on windowlast: Part A (Q, P) no gap; Part B (assembly) no gap: re-derived the ladder split, hole insertion and the strong induction on k; coverage table with no uncovered (m, k) (only (2, 11) is a stored block); rebuilt every m ≤ 60 in the window (7,560 blocks) and through the reduction every m ≤ 8, k ≤ 400 (3,128 blocks). With AC: Q and P Proved.
* **Theorem 15.1 (Proved)** written into README §15: for every m ≥ 1 and k ≥ 2m+1 a top block of k legs of length 2 exists at offset m (none below 2m+1). Consequence: a spider with a deal on m edges plus any k ≥ 2m+1 legs of length 2 has a deal, so is graceful. Obsolete "open" lines in §15 updated; INTUITION table row added; map updated. Not searched for in the literature (search offered to the author, not yet approved).

### Between units, 7 Dec (21)

* Referee ZZ2 (sonnet) on top3: no gap in N3, F2, hole insertion and the split bound. Enumeration m ≤ 3 confirms the bound, the counts 4, 36, 784 and the forced form at k = 2m+1 (m = 4 only by the converse); per-leg inequality on 515,278 legs and general triples; F2 for m ≤ 1000; 24,882 insertions. Corrections: split-bound wording (a value is a summand at most twice as a label and once as a length); "perfect ladders" in the report means zigzag ones (non-zigzag ones exist at m = 1, h = 2 and m = 2, h = 3). YY2 (opus) still out.

### Between units, 7 Dec (22)

* Referee YY2 (opus) on top3: no gap in the bound, F2, hole insertion, split bound; the equality step ("other three types cannot be tight") was asserted and is now written out (slacks ≥ 3, 2, 1). Notes: the plain-stacking reduction is unconditional (window [2m+1, 16m+7]); a non-zigzag perfect ladder exists at m = 1, k = 6, T = 5. With ZZ2: Proved. README §15 block "Top blocks of k legs of length 3: the start" added.

### Unit 42, 7 Dec 08:51 UTC

* Since unit 41 (entries 18-22): families Q, P Proved (AB, AC); Theorem 15.1 Proved and in README §15; length-3 start Proved (YY2, ZZ2). No helper was running at the start of this unit.
* Launched (opus): top3b — explicit families of length-3 blocks for 2m+3 ≤ k ≤ 16m+7 (zigzag frame from CP; layering on a length-2 block; split blocks). topL — the lower bound for legs of any length L and mixed lengths, the equality case, sharpness, evidence tables for L = 4, 5. stackpage — a picture page for Theorem 15.1 (web/stacking.html: drawn example, interactive bench with verified blocks, Lemma N as a picture, how the builds are made, what it does and does not show, a say-it-aloud box); to be read and published by the coordinator when it returns.
* Own work this unit: the three briefs; no computation.

### Between units, 7 Dec (23): picture page published
* stackpage returned web/stacking.html. Read in full (text and drawing code). Changes by the coordinator: the lead now says legs "can be stacked on top exactly when k ≥ 2m+1" (the earlier wording read as if the bigger spider had no deal at all below the bound); the no-deal bullet now lists (4,2), (3,3), (7,5), (6,6) and says (44,2,1) is the smallest with three or more legs; source links made absolute.
* Published: https://claude.ai/artifact/8VMqDAD8G21qnPAtqVKDck ; linked from the map and the coordination page. Embedded: 108 blocks (m ≤ 6, 2m+1 ≤ k ≤ 6m+4), each re-checked in the browser.

### Between units, 7 Dec (24): topL returned (coin bound), referees out
* Container restart stopped top3b and topL; both resumed from their transcripts. topL returned: explore/topL/REPORT.md.
* Claim (awaiting referees AD opus, AE sonnet): the coin bound 2m(N-k) <= (k-1)(N-k) + E*O for any top block (E, O = legs of even, odd length); so same-parity legs of length >= 2 need k >= 2m+1 (every equal length L; sharp), while mixed parity can go lower: m=3, legs (16,5,10) (14,4,11) (17,8) (15,7) (13,9) (12,6), k = 6 < 7. Named "Theorem W" in the report; README already has a Theorem W, so it will be entered as "the coin bound".
* Own check: the m=3 and m=10 blocks and the L=4 example verified from the definition; both mixed blocks meet the bound with equality (48=48, 540=540).

### Between units, 7 Dec (25): the coin bound is Proved
* Referees AD (opus; own brute.cpp, ~2.3M blocks, m ≤ 5) and AE (sonnet; own ref.cpp, ~530k blocks, m ≤ 3): no gap in the coin bound, corollaries, equality structure, counterexample. AD: one unjustified step in the band-block count, with a fix; that count entered as Observation.
* README §15: "The coin bound" block added before "Explicit rules for two more spider families". Corrections appended to explore/topL/REPORT.md. Map: one proved entry, one fails entry. Picture page scope bullet updated.
* Still running: top3b.

### Unit 43, 7 Dec 09:55 UTC
* Budget 52 of 90.
* State: top3b (length-3 frames for a range of k) still running after the restart; not duplicated.
* Own computation (explore/newshape/own_coin.py, exhaustive via topL/tbl.cpp, 20 s cap, no timeouts): every multiset of k legs (each >= 2) at offset m, coin bound against existence. (m,k,N<=) = (3,6,20), (3,7,19), (4,8,22), (2,5,16): 142 multisets; the 82 excluded by the bound have no block (as proved); all 60 allowed ones have a block (6 at k <= 2m; 17 tight, 43 with slack). So in this range the coin bound is exactly the criterion. Known exceptions elsewhere are tight cases with one long leg: (10,2,2) at m=1, (10..12,2^4) at m=2 (topL §4).
* Launched (opus): mix23 — an explicit infinite family of blocks of 2s and 3s below 2m+1 (aim: the integer coin bound, or k = 2m for every m >= 3). AF — referee of the band-block count (#CP)^(L-1) with AD's repair, told to hunt for gaps (in particular the uniqueness of the band order).

### Between units, 7 Dec (26): AF on the band count
* AF (opus): combined argument complete; writes the band-order step and path uniqueness in full (uniqueness comes from 0 being at the end of the path, not from decreasing lengths). Own enumerator: band counts match (#CP)^(L-1) for m=1 L<=14, m=2 L<=7, m=3 L<=5, m=4 L<=3, m=5,6 L=2. New block totals m=1, L=8..14: 617, 1915, 6032, 19122, 61400, 198144, 644810.
* The repaired step was written by AD and read by AF only, so one more independent reader (AG, sonnet) is on that step before the count is called Proved.

### Between units, 7 Dec (27): band-block count Proved
* AG (sonnet): no gap in the band-order step and the uniqueness of the path; three wording corrections (appended to referee_band_AF/REPORT.md). README §15 bullet rewritten: count (#CP(m,0))^(L-1) Proved (AF, AG); totals for L >= 4 Observation.

### Between units, 7 Dec (28): mix23 returned, referees out
* mix23 (opus): explore/mix23/REPORT.md. Claims (awaiting referees AH opus, AI sonnet): M1 family Rot3 — n legs of length 2 and n of length 3 stack at offset m exactly when 7n >= 6m+3 (for n <= m), explicit, two doubling rotations plus one sum permutation; so mixed stacks below 2m+1 exist for every m >= 3 (k = 2*ceil((6m+3)/7), ratio 6/7 against the bound 0.854). M2 a lift (m -> about 5.83 m) on blocks in "frame Phi". M3 the lift keeps k = c(m), giving blocks exactly at the coin bound on four infinite sequences (m = 3, 20, 119, ...; 8, 49, ...; 13, 78, ...; 18, 107, ...). Observation: frame-Phi blocks at c(m) for every 3 <= m <= 40 (CP-SAT). Open: c(m) for every m. Dead ends listed in its §5.
* Own check (explore/newshape/own_rot3.py, written from the formulas, with a different sum permutation for even n found by CP-SAT): 474 Rot3 blocks, all admissible (m,n) with m <= 80, valid from the definition and graceful on the base leg 0,m,1,...

### Between units, 7 Dec (29): AH on mix23
* AH (opus): no gap in M1 (Rot3) or M2 (lift); M3 needs the hypothesis m >= 1 (the equivalence k = c(m) <=> D < 8X-16 fails only at (m,k) = (0,1)); orbits unaffected. Own program: 6,493 Rot3 blocks (m <= 300), four orbits to m ~ 8e5. Waiting for AI before the README entry.

### Unit 44, 7 Dec 10:55 UTC
* Budget 53 of 90.
* State: top3b still running (long solver batches); AI (second referee on mix23) still running; AH returned (no gap in Rot3, lift; m >= 1 needed in the c(m) rule).
* Own computation (explore/newshape/own_exceptions.py, .out; exhaustive via topL/tbl.cpp): the coin bound is not the only obstruction. Allowed by the bound but no block: m=1, k=3, N <= 24: 68 of 274 multisets — every multiset with a leg of length 2 once N >= 18, plus (2,2,10..14), (2,4,9), (2,3,13), (2,5,11), ..., (3,3,b) for b >= 15, (3,5,14). m=2, k=5, N <= 20: 3 of 113: (2,2,2,2,10..12). None at m=1,k=4 (241, N <= 22), m=3,k=7 (45, N <= 21), and unit 43's cases. All failures have k = 2m+1, a short leg beside long ones, slack 0, 2 or 4. So unit 43's "exact criterion" Observation holds only away from that corner.
* Launched (opus): shortleg — find and prove the second necessary condition behind these failures; extend the tables; what it means for Conjecture TB at k = 2m+2.

### Between units, 7 Dec (30): mix23 Proved
* AI (sonnet): no gap in M1, M2; M3 algebra correct, same m >= 1 repair as AH. Own builder: 6,493 Rot3 blocks (m <= 300), four orbits to m ~ 1.5e6, 89 stored frame blocks lifted twice.
* README §15: block "Mixed legs below 2m+1: an explicit family" (Rot3, corollary, lift, c(m) on four sequences; Observation m <= 40; the exceptions Observation from unit 44). Corrections appended to mix23/REPORT.md. Map: one proved, one obs entry. Picture page line.
* Still running: top3b, shortleg.

### Between units, 7 Dec (31): shortleg returned — Conjecture TB Fails
* shortleg (opus): explore/shortleg/REPORT.md. (1) Conjecture TB Fails: m=1, legs (2,2,2,30) have no top block; smallest by (m, N). (2) Theorem S2 (m=1, k=3, a leg of length 2 forces N <= 17; one step a finite check by corner.py) and Theorem F ((2^{2m}, b), b even, no block for b >= 4m+4, m >= 2; b >= 10 at m=1) — awaiting referees AJ (opus), AK (sonnet). (3) Observations: exact criterion at m=1,k=3 for N <= 40; 7-rule; run rule; long-leg failures at k >= 2m+2. Dead ends in its §5.
* Own check (explore/newshape/own_tb.cpp, written independently): (2,2,2,30) at m=1 UNSAT (2,187 nodes); (2,2,2,29), (2,2,2,31) SAT; (2^5,26) at m=2 UNSAT, (2^5,25) SAT; (2,2,10), (2,8,8) UNSAT, (2,7,8) SAT at m=1. The spiders (30,2,2,2,1) and (26,2^6) have valid deals (offset 0), so only the stacking route is lost.
* README §15: "Conjecture TB fails" paragraph added after the conjecture (conjecture text kept). Map: fails entry.

### Between units, 7 Dec (32): AK on shortleg
* AK (sonnet): no gap in Theorem F (three unstated justifications to add: tip depth >= H+3 after g_1 = 0; g_1 <= m; definition of "hole"; ladder order) or in S2 (Lemma NL, X, two hand cases; the other seven rows of Lemma B rest on corner.py, re-derived by AK's own program with the same numbers; "Suppose lambda >= 9" should be restated as lambda <= longest run + 1). Own search ex.cpp: (2^{2m}, b) blocks exactly for b <= 8, 8, 10 at m = 1, 2, 3 (b <= 30); m=1,k=3 with a 2: blocks only for N <= 17 (N <= 28); (2,2,2,b), b <= 45: no block exactly at b = 30, 38, 39, 42, 43. Waiting for AJ.

### Unit 45, 7 Dec 11:55 UTC
* Budget 54 of 90.
* State: top3b still running (solver batches); AJ (first referee on shortleg) still running; AK returned (no gap in Theorem F or S2).
* Own computation (explore/newshape/own_longleg.sh, .out; own_tb.cpp, 60 s cap, no timeouts): legs (2^j, b) at offset m, the b with no top block. j = 2m: b >= 10, 10, 12 for m = 1, 2, 3. j = 2m+1 (the TB case): m=1: 30, 38, 39, 42, 43, 48-51, then every b >= 54 (to 110); m=2: every b >= 26 (to 70); m=3: every b >= 24 (to 60); m=4: every b >= 22 (to 36). j = 2m+2: m=3: every b >= 44 (to 64) (m=2: >= 66, m=1: sporadic from 129, helper's runs). So TB fails at every offset tried (N = 36, 36, 38, 40 for m = 1..4), odd b included, and the threshold in b falls as m grows.
* Launched (opus): longleg — a proof that (2^j, b) has no block for all b >= B(m,j), explicit B, by extending Theorem F's hole argument beyond the exact ladder.

### Between units, 7 Dec (33): Theorem F and S2 Proved
* AJ (opus): no gap in F (full write-up in its report) or S2 (Lemma B reworded); own blk.cpp, CP-SAT, corner2.cpp. TB counterexample confirmed and smallest: m=1, all k >= 4, N <= 40, 35,476 multisets, only (2,2,2,30) fails.
* README §15: "Two proved obstructions beyond the coin bound" (F, S2, two Observations). Corrections appended to shortleg/REPORT.md. Map entry replaced (obs -> proved).
* Still running: top3b, longleg.

### Between units, 7 Dec (34): top3b returned, referees out
* top3b (opus, about three hours with the restart): explore/top3b/REPORT.md. Claims (awaiting referees AL opus, AM sonnet): family O — an explicit top block of k = 2m+1+2t legs of length 3 for every m >= 0, t >= 1 (three translation pieces and two single legs), so with F1 every odd k >= 2m+1 at every offset; every even k >= 16m+8 by stacking F1 with O; even lines L4, L6, L8 (k = 2m+4, 2m+6, 2m+8); fattening for top blocks (k = (2m+1)G). Open: even k in [2m+10, 16m+6] apart from sparse lines. Dead ends: layering on (x1,x2) impossible (argument), on (x2,x3) UNSAT in range, CP-core frame infeasible, no two-parameter even family found.
* Own check (explore/newshape/own_famO.py, typed from the report's table): O for all 0 <= m <= 120, 1 <= t <= 120 (14,520 blocks) and L4 for m <= 120: valid from the definition and graceful on the base leg.

### Between units, 7 Dec (35): AM on top3b
* AM (sonnet): no gap in family O (write-up error: L2−L3 for T1 is 2m+2t+1, not 2m+1), in the even k >= 16m+8 stacking (k = 16m+8 is F1(m) under F1(7m+3), not O), or in L4. L6, L8 have no written bookkeeping: checked for m <= 500 only. Spider consequence: k = 2m+2 needs m >= 1 (F2). Own program: O for m, t <= 150 (22,650), lines m <= 500, stacked m <= 20. Waiting for AL.

### Between units, 7 Dec (36): Theorem 15.2 (length-3 legs, every odd k) Proved
* AL (opus): no gap in O, even stacking, L4, fattening, reduction; wrote the L6, L8 tables; found (m,k) = (0,2) has no block; bookkeep.py is not a proof. Own ref.py: O m,t <= 150 and whole odd window m <= 60; lines m <= 1500; stacked m <= 30; fattening 506 blocks.
* README: Theorem 15.2 inserted before "The coin bound". L6, L8 and fattening marked as awaiting a second referee. Corrections appended to top3b/REPORT.md. Map entry, picture page line.
* Still running: longleg.

## Unit 46 (7 Dec 12:51 UTC, scheduled)
* Budget 54 -> 55.
* Own computation (`explore/newshape/own_even3.out`, program `own_tb.cpp`, plain DFS, 20 s per case): legs of length 3, even k.
  Block found for m=1, k=4..20; m=2, k=6..26; m=3, k=8..24. Larger k in the window timed out (undecided); no case came back
  UNSAT. Agrees with top3b's CP-SAT store; adds nothing beyond it except independence. Observation only.
* Referee AN (sonnet) on L6, L8 and fattening for top blocks: no gap in any of the three (report
  `explore/referee_top3b_AN/REPORT.md`; symbolic check of the run lists for every m >= 0, 1,401 fattened blocks). With AL this
  is two referees: README Theorem 15.2 block now lists k = 2m+6, 2m+8 and fattening for top blocks as Proved. AN did not check
  "splits carry over" (unused) and did not re-prove Corollary 20.12 (already Proved in README 20).
* Helper top3c (opus) launched: even k in [2m+10, 16m+6] for length 3, by stacking on other bottoms, an even analogue of
  family O with new tail legs, or structured solver data at m = 3..5. Running.
* Helper longleg (opus, from unit 45): still running (sweeps at m = 5).

### Between units, 7 Dec (37): longleg returned
* Report `explore/longleg/REPORT.md`. Claim: Long-Leg Theorem (one leg of length b beside any legs of total length S at offset
  m >= 1 forces b < B(m,S), explicit, about 3*2^(S/m)*(S+m)); window lemma + exhaustive search giving exact failure sets for 17
  families (e.g. m=1, (2,2,2,b): no block for 30, 38-39, 42-43, 48-51 and every b >= 54; (3,3,3,b) first fails at 119).
  Status: argument written, awaiting referees.
* Own check (`own_tb`): m=1, (3,3,3,b): block at 118, 120, 123, none at 119, 121; (2,2,3,b): block at 67, 69, none at 68.
  Agrees with the table. `bound.py` reproduces the B table.
* Referees AO (opus) and AP (sonnet) launched, not told the expected verdict.

### Between units, 7 Dec (38): AP on longleg
* Referee AP (sonnet): no gap in Lemmas 1-5, the Long-Leg Theorem or Lemma W. Supplies the argument for the maximiser e*
  (the report had only a code check). Own programs: lemmas literal on all blocks of 18 families, 0 violations; own window game
  reproduces d_max on 9 rows; table rows confirmed where reachable (not re-run: m=5 rows, m=4 2^9, m=3 2^8, the length-3/4
  rows beyond N = 128). Minor corrections: state b >= 2; S >= m automatic; drop a vacuous case in Lemma 4.
  Report `explore/referee_longleg_AP/REPORT.md`. Waiting for AO before README.

### Between units, 7 Dec (39): top3c returned (even k, length 3): no family
* Report `explore/top3c/REPORT.md`. No explicit family for any part of the window for every m.
* Kept: (i) stacking interval blocks can never reach below 16m+8 (one line from Lemma N3); (ii) hole insertion can never
  reach below (20m+10)/3, so the band [2m+10, ~6.7m] needs a direct even construction; both unrefereed.
  (iii) Observation, m <= 12: a perfect ladder with h = m+2 (m odd) / m+3 (m even) exists (CP-SAT, `ladders.json`), which
  lowers the even threshold from 16m+8 to 2m+7h+1 at those m (re-ran `table.py 90 12`: agrees).
  (iv) Dead ends: family H, band layout, frame A=[1,h], joint affine ansatz.
* Next for this line: a perfect-ladder family at h = m+2 by fixing the layout by hand (one q-run, p in about three runs).

## Unit 47 (7 Dec 13:51 UTC, scheduled)
* Budget 55 -> 56.
* Referee AO (opus) on longleg returned: no gap for S >= m (statement needs that hypothesis; false as written for S < m),
  argument for e*, side conditions argued, bound size corrected to about 1.5*2^(S/m)*(S+2m); window lemma no gap; own window
  game and own search reproduce every table row except m=5 (2^11) below b = 22. Report `explore/referee_longleg_AO/REPORT.md`.
  With AP: two referees, no gap. README §15 now has the **Long-Leg Theorem (Proved)** with the window lemma and the exact
  lists; corrections appended to `explore/longleg/REPORT.md`; INTUITION stacking row, map entry updated.
  Conjecture TB now Fails at every m >= 1 and every k >= 2m+2 by argument.
* Own computation (`explore/newshape/own_window47.out`; the helper's `window.cpp`, three new rows, one program only, so
  Observation-grade until rerun by a second program): window closes at d_max = 159 for m=2 (2^7), 94 for m=3 (2^9), 55 for m=4
  (2^10), i.e. no block for b >= 307, 174, 95 respectively (exact thresholds below these not searched).
  Growth of the exact thresholds per extra leg of length 2: m=1: 10, 54, 246; m=2: 10, 26, 66; m=3: 12, 24, 44: ratios near
  4^(1/m), the rate the doubling lemma gives. So the theorem has the right growth rate; the constant is 10-20 times too big.
* Helper ladder3 (opus) launched: explicit perfect-ladder family for length-3 legs (would bring the even threshold from
  16m+8 to about 9m+15). Running.

### Between units, 7 Dec (40): author's steer — build on the grid, carry debt
* Author (7 Dec): use the two-coordinate grid picture to construct stacks, not only to rule them out; when a batch cannot be
  stacked, store what is missing in an extra coordinate and settle it with vertices added later ("collapse" by a
  factoring/distance rule). Goal restated: progress on the conjecture itself, a new always-graceful form or something more general.
* Coordinator's formalisation (mine, not the author's words): a piece = set of legs with label set L and length set D; debt =
  (L minus D, D minus L); a top block is a piece with zero debt on an interval; pieces whose debts cancel form a deal.
  Fattening (quotient, remainder) is the existing 'collapse' rule.
* Helper gridpieces (opus) launched: grid constructor, smallest debt for the failing long-leg batches, which later legs settle
  it, and a target family: one leg of any length plus a few legs of length 2.

## Unit 48 (7 Dec 14:51 UTC, scheduled)
* Budget 56 -> 57.
* Own computation on the author's debt idea (`explore/newshape/own_debt.py`, `.out`): in the first deal `own_tb` finds for the
  spider (b,2,2,2,1), b = 30, 38, 39, 42, 54, 60, 70 (batches that do NOT stack on one edge), the long leg starts
  N-4, 1, N-5, 2, ... (it takes label 1 itself; the leg of length 1 is label N), and its debt is exactly three labels and three
  lengths: it produces as lengths the three tip labels y_i of the short legs, and it lacks the three lengths N-i-y_i that the
  short legs (N-i, y_i), i = 1..3, make. E.g. b = 30: short legs (36,7), (35,16), (34,31); long leg lacks lengths 29, 19, 3.
  Observation (7 values of b, one deal each). Reading: each leg of length 2 hung from the top settles one pair
  (hole label y, missing length d) with y + d = its first label. So 'one long leg + k legs of length 2 + one edge' asks for a
  spiral with k holes whose hole labels and missing lengths pair up to sums N-1, ..., N-k. This is the debt picture in its
  simplest case and it is the same mechanism as Theorem W's spiral with shadows.
* No new helpers: gridpieces (author's steer) and ladder3 are running.

### Between units, 7 Dec (41): gridpieces returned — one long leg plus legs of length 2
* Report `explore/gridpieces/REPORT.md`. Claims (all unrefereed):
  (i) explicit deal of (L,2,2,2) for every L: m = L+6, short legs from m-2, m-1, m ending just below 2m/3 (table by m mod 3),
  long leg zigzags over the rest; (ii) Tops Lemma: with k legs of length 2 hung from the top k labels, the long leg's debt is
  (holes, shadows), shadow(c) = 2c - M + r(c), and the deal closes iff a finite L-free 'core puzzle' has a solution;
  (iii) explicit rule for odd k in the class L+k = 1 mod 3; (iv) mechanism: scaled by m, the hole paying for hole y is at
  F(y), F the tent map, so holes sit on periodic orbits (2/3; 2/5, 4/5; ...), which is where the moduli 3, 5, 7, 9 of Theorem W
  come from; the bottom corner is a repelling fixed point, which is the Long-Leg obstruction in this language (interpretation);
  (v) Observation: (L, 2^k) has a valid deal for every L and 3 <= k <= 8 (families checked to L = 3000-4000 plus search).
  Conjecture: every k >= 3. The general debt pair is 'the problem renamed'; the spiral/shadow form is what bought something.
* Own check (`explore/newshape/own_k3.py`, written from the table only): the (L,2,2,2) rule gives a valid deal for every
  1 <= L <= 20000.
* Literature position (README 3): spiders with at most 5 legs are already known graceful, so k = 3, 4 give no new graceful
  trees, only explicit deals; k >= 5 (six or more legs) is where a new family could be. Not searched.
* Referees AQ (opus), AR (sonnet) launched on (i)-(iii).

### Between units, 7 Dec (42): AR on gridpieces
* Referee AR (sonnet): (1) the (L,2,2,2) rule: no gap in statement or table; the report's argument was a sketch; AR's
  rewrite from the definition (long-leg lengths as explicit runs) is complete, valid for every L >= 1.
  (2) odd-k rule: the report was ambiguous (r must run 0..k-1; leg is 0 -> m-(2r mod k) -> 2q+(k+1)/2-r, M = L+k = 3q+1,
  m = L+2k). With that, AR proves it for EVERY odd k and every L >= (k-1)/2 in the class L+k = 1 mod 3 (long leg lengths are
  [1,q] and [q+k+1,M]; the short legs' second lengths are exactly [q+1,q+k]); it fails exactly for L < (k-1)/2, where
  Theorem 15.1 (k >= 2L+1) applies. Report `explore/referee_gridpieces_AR/REPORT.md`.
* Own check (`explore/newshape/own_oddk.py`, from AR's reconstruction): odd k <= 61, L <= 400, 4,133 cases: the deal is valid
  exactly when L >= (k-1)/2.
* If AQ agrees: Theorem 'for every odd k and every L with L+k = 1 (mod 3) the spider (L, 2^k) has a valid deal, hence is
  graceful' (rule for L >= (k-1)/2, stacking below). Any number of legs; not searched in the literature.

### Between units, 7 Dec (43): AQ on gridpieces; Theorem 15.3 Proved
* Referee AQ (opus): no gap in the (L,2,2,2) rule (supplied the range inequalities and the decrease step; L = 2 by hand);
  Tops Lemma restated precisely and proved (core puzzle + range conditions; q >= k suffices); odd-k rule valid by hand for
  every odd k >= 3 and L >= (k-1)/2, exactly the bound AR found; programs agree. Report `explore/referee_gridpieces_AQ/REPORT.md`.
* With AR: README Theorem 15.3 (Proved): odd k >= 3, L + k = 1 mod 3 -> (L, 2^k) has a valid deal; (L,2,2,2) explicit for
  every L. Tops Lemma: one referee, awaiting a second. k = 4..8 all L: Observation. INTUITION row, map updated.
* Literature: spiders with <= 5 legs Classical; the odd-k family (k >= 5) not searched. A literature unit needs the author's word.

### Between units, 7 Dec (44): literature check on (L, 2^k) — already known (May 2026)
* Author asked whether the search can be done from here: yes (web search works; paywalled PDFs are what needs the author).
* Found: Shan and Zhong, 'Graceful Labeling of Two Families of Spiders', arXiv:2605.14295 (v1 14 May 2026). Theorem 4: one
  leg of arbitrary length and all others of length at most two -> graceful with centre 0 (explicit, by parity of the long leg
  and position mod 4). Theorem 5: all but three legs of length at most 2 (printed '22' in the HTML, apparently a typo; and its
  proof for unequal long legs looked incomplete to the reader agent; not checked against the PDF). Theorem 3: fast-growing leg
  lengths. Cites Bahls-Lake-Wertheim 2010 (legs differing by at most one), Panpa-Poomsa-ard 2016, Panpa-Imnang-Wasuanankul
  2025 (five legs), Saengsura-Poomsa-ard 2025, HKR 1982. A second 2026 preprint (arXiv:2605.02303) treats three-edge legs plus
  pendant leaves at the centre: NOT yet read; it may touch Theorem 15.2.
* Consequence: Theorem 15.3 and the one-long-leg corollary of Theorem 15.1 are not new graceful trees. Still ours: valid deals
  (decreasing lengths), stacking on any base with a deal, length-3 stacks (to be checked against 2605.02303), Long-Leg Theorem,
  the tent-map mechanism. README and map say so.
* Their edge labels along the long leg are not decreasing (m-4 follows m-2s-3), so their labelling is not a deal.

### Between units, 7 Dec (45): second preprint read; ladder3 returned; author's new question
* arXiv:2605.02303 (Niu, k legs of length 3 plus pendant leaves at the centre): WITHDRAWN by its author on 14 May 2026 'on
  novelty grounds': the result is Bahls-Lake-Wertheim 2010 Theorem 1 (legs differing by at most one, with an apex-zero
  labelling) plus a pendant-extension lemma. Only the abstract page is available. Relevance: equal legs of length 3 from a
  bare centre are Classical (BLW 2010); Theorem 15.2 (an odd number of length-3 legs on top of ANY base with a deal) is not
  that statement. No paper found so far covering it. BLW 2010 itself not yet read here.
* ladder3 (opus) returned, `explore/ladder3/REPORT.md`: no perfect-ladder formula for every odd m. Kept: fattening keeps a
  perfect ladder perfect (argument written, unrefereed), so each solver ladder at (m0,h0) gives even k >= (2m+1)(2m0+7h0+1)/(2m0+1)
  at every offset m with (2m0+1) | (2m+1): ratio to 2m+1 between 4.84 and 6.44 instead of 8, for 51.4% of m <= 100000
  (Observation). New solver ladders at m = 13, 15. Long list of dead ends. Not entered in README (needs referees; partial).
* Author (7 Dec), new direction: observe what it is like to build a given tree in bracket notation one node or one edge at a
  time from a pre-solved small tree; and encouragement to keep extending the data model when a limitation appears and look for
  the pattern in the limitation. Helper onestep (opus) launched: pure extension (ends of the rail = 0-rotatability/anchors),
  minimal repair distance, greedy one-leaf-at-a-time builds, edge subdivision, n <= 12.

### Between units, 7 Dec (46): onestep returned (author's question: building one leaf at a time)
* Report `explore/onestep/REPORT.md` (helper's programs, with its own independent Python re-check for n <= 8-10; no
  coordinator check yet, no referees: everything below is Observation with the stated bounds unless marked).
* Free extension (no bracket moves) only at an end of the rail. Vertices that can never be at an end, n <= 12: exactly the
  double-hub middles failing the known H2 rule (Van Bussel 2004) and ends of paths hung from them.
* Distance E = insert one cell anywhere, brackets over it stretch, count old brackets re-hung. From the best labelling every
  one-leaf extension costs E = 0 (n <= 11); from a fixed labelling up to n-5.
* Leaf-by-leaf builds from K2: E <= 0 per step reaches every tree on n <= 11, Fails at n = 12 (4 trees, incl. spider (5,3,3));
  E <= 1 per step reaches every tree on n <= 13. Rail-move distance R: R <= 0 gives the caterpillars; R <= 1 Fails at n = 9
  (spider (2,2,2,2)); R <= 2 Fails at n = 13 (one tree).
* Conjecture (bounded repair): every tree can be built from K2 one leaf at a time, each step a gap insertion plus at most
  one re-hung bracket. Evidence: all trees on n <= 13. Not searched in the literature.
* Subdividing an edge: one re-hang from the best labelling (n <= 10).

## Unit 49 (7 Dec 15:51 UTC, scheduled)
* Budget 57 -> 58.
* Own check of onestep (`explore/newshape/own_chain.py`, `.out`, written from the definitions, Python): leaf-by-leaf builds
  by clean cell insertion (no re-hang) reach every tree on n <= 11, 547 of 551 at n = 12, 1290 of 1301 at n = 13: the tree
  counts agree with the helper's. Placements reached at n = 13: 69,270 here against the helper's 69,276 (difference of 6 not
  explained; the definitions may differ in a corner; to resolve). The one-re-hang version was run only to n = 9, where it
  says nothing new (clean insertion already reaches everything there). First version of my program had a bug (did not
  require the stretched brackets to keep distinct lengths); fixed before any number was recorded.
* Literature, read from the PDF: Bahls, Lake, Wertheim, Involve 3 (2010). Theorem 1: spider with all legs of length m or m+1
  is graceful (they note it follows from Poljak-Sura 1982). Theorem 2: even number of legs, all but possibly one in {m, m+1},
  graceful. For an odd number of legs their labelling has centre 0, alternates highest/lowest unused labels leg by leg, and
  by their equations (1),(2) the edge labels drop by l per step along a leg: it is a valid deal in our sense. Consequences:
  'one leg of any length + odd k legs of length 2 or 3' was known graceful in 2010 (Theorem 2), so the worked examples of
  Theorems 15.1-15.3 are Classical as graceful trees. README says so now. Not covered by BLW or Shan-Zhong: length-3 legs on
  a base with two or more other legs; length-2 legs on a base with more than three long legs.
* Helpers launched: rehang (opus; which bracket is re-hung, menu of step types, n = 14, leaf orders) and AS (sonnet; second
  referee for the Tops Lemma). Running.

### Between units, 7 Dec (47): AS on the Tops Lemma
* Referee AS (sonnet): no gap in AQ's statement and proof, the 'q >= k suffices' step, or the sum obstruction; own program:
  692 cases with the range conditions, all valid; the deal is sometimes valid one step below the range (range is sufficient,
  not necessary). Since AQ wrote the precise statement and proof, AS counts as its first independent referee; a second (AT,
  sonnet, asked to derive it without the Spiral Lemma) is running before the README says Proved.

### Between units, 7 Dec (48): Tops Lemma Proved; survey read; a correction of my own
* Referee AT (sonnet), derivation without the Spiral Lemma: no gap in the Tops Lemma; 541 instances, 0 invalid. With AS:
  README marks the Tops Lemma Proved.
* Gallian's survey, 28th edition (30 Oct 2025), section 2.1 read from the PDF text: spider results listed are equal legs
  (Sekar), olive trees, Bahls-Lake-Wertheim, Jampachon-Nakprasit-Poomsa-ard ('some classes'), Panpa-Poomsa-ard (four legs
  longer than one), Panpa-Imnang-Wasuanankul (five legs), Huamani-Bravo-Poma ('certain families'), Kanetkar-Sane (six or fewer
  legs in arithmetic progression). No statement of the form 'a graceful spider plus k equal legs is graceful' found there.
  Jampachon et al. and Huamani et al. not read (web search: Huamani's families are spiders with 3l, 3l+2, 3l-1 legs built
  from path labellings; details unknown).
* CORRECTION (mine): in unit 49 I wrote that the Bahls-Lake-Wertheim labelling is a valid deal. It is not: checked by program
  (`explore/newshape/own_blw.py`, 4,476 of 4,500 parameter choices fail), every second leg starts 0, small, large, ...
  README sentence fixed. Consequence: BLW gives gracefulness of near-equal-leg spiders but not a base for stacking; the
  notebook's own deals (sections 13, 20) are what stacking needs.

### Between units, 7 Dec (49): Corollary 15.4, first candidate for new graceful trees
* README Corollary 15.4 (Proved from 13.2/13.3 + 15.1/15.2): (4^K, 2^k) for k >= 8K+1; (5^K, 2^k) for k >= 10K+1; (5^K, 3^k)
  for odd k >= 10K+1. Own check of one instance from the definition: legs 5,5 + 21 legs of length 2 (53 vertices). The
  matching length-3 instance timed out in my plain search (300 s); not checked as an instance.
* Literature status: not found in Gallian 2025 section 2.1, BLW 2010, Shan-Zhong 2026, five-leg results. Unread: Jampachon et al.,
  Huamani et al., Saengsura-Poomsa-ard 2025, Kanetkar-Sane. NOT claimed new until those are read.
* Author (7 Dec): packaging for the maths community is costly on the author's side; do it only once a result is worth it;
  a stopping point is to be identified later, not yet; the public branch is the record meanwhile.

## Next
0. DONE (README 20.6-20.9 Proved). Was: When referees F and G report: write Theorems A and B (hub-set rule) and the four pairing families into README §20
   with the referees' general-s arguments; if two "no gap", mark Proved and restate Corollary 20.5 as
   "every K >= 3, M >= 2" (K >= 4 without centre at 0 via Lemma 20.4). Update web/rules.html status, INTUITION row, map.
1. DONE. Was: When Referee H reports: mark Proposition 20.2 / Rule U / Rule E accordingly; write Rule U and Rule E into §20.
2. DONE (README 20.10-20.12 Proved). Was: Legs-of-3 spiders, J = 2,3 mod 4 (helper m1hook): if a formula comes back, check it with own code, add to viewer,
   send to two referees. Then update README §13 (explicit deals for equal-leg spiders with legs of length 3).
3. Longer stems: Core Lemma + certificates in (referees M, N running); Core Lemma Proved (README §22). Wanted: explicit all-J core families for A=3, A=4 (helpers a3family, a4family running); then a rule in A. Was: same pipeline. Target statement: S(J,A,M) for all J, A, M beyond small bounds.
4. Literature: Morgan's MSc thesis (Memorial 2001). Jesintha-Sethuraman 2011 DONE (6 Dec); 2009 paper superseded by it for our purposes.
5. Sum game (board report): prove every tree has a sum-game labelling; literature check on k-graceful / alpha-type.
6. DONE (README Lemma 22.4, Prop. 22.5, Lemma 22.6).
7. DONE (helper rule33): mostly they do not; 7 of 20 undecided F33 trees settled. Open: a rule-33 formula for S(K,2,M) (centre 2, hub 0 opening); 13 trees undecided.
8. Next family after stems-with-hubs: unequal hubs (M_i differ), then two levels of branching (spherically symmetric
   trees), using the same "tile low cells, deal residue classes" picture.
9. Dog-ears (author's idea relayed by the tutor session, 6 Dec): see the entry above; one helper next unit.
10. Unequal hubs at stem length 4 (README 22.17-22.20, 6 Dec): open pieces are a hub of size 1, J = 10, 12, more than one odd multiplicity, cases (alpha), (beta) (needs a formula for the cycle splits of P_a + P_b), and the same deal for A = 2 and A = 3 cores (Lemma 22.17 holds for every A).
11. After units 19-20: (i) second referee for unequal4b Theorem B / Corollary B' (odd J <= 33) and the a3bool top-layer lemma, then README; (ii) prove the interval-support conjecture for jump multisets (would turn reach into the sum condition) or find it in the literature; (iii) a formula for the gadgets T, W, L (Conjecture G); (iv) BP_J formula for A = 3; (v) new J = 3 bases for three distinct sizes.
12. After units 21-23: README has 21.11, 21.12, 22.21, 22.22. Open: (i) interval-support conjecture in full (helper jumps2); (ii) gadget conjecture (helper gadget2); (iii) BP_J formula (helper bp3); (iv) Theorem A3 write-up; (v) items 10, 11(v).
13. After unit 24: README has 22.23 (gadgets {a,a+1}; Conjecture F). Open: Conjecture F (helper confF), opposite-parity pairs and triples; BP_J shift rule (helper bp4); A = 3 for J = 0, 1 mod 4 above 40 needs a top (Lemma 22.22 parity: even Delta); Proposition L3 restated then m = 3 level walk.
14. After unit 28: (i) bp5, bp4pic, lit-2star results -> own check, referees, README; (ii) read Kotzig 1984 scan when it arrives and restate Observation D; (iii) gap-free jump conjecture, next case negatives {1,2,3} (level walk L3); (iv) picture-first explanation of Theorem 22.26 and the unequal-hub theorems for the author to speak to; (v) optional PDFs: Zhang-Cao 2026, Jordon-Mitchell 2022, Stanton-Zarnke 1973, Poljak-Sura 1982.
15. After unit 29 (author's steer: problem first): (i) spiderEq, spiderOffset, spiderMix -> own check, two referees for any theorem, README 13; (ii) then B's induction (README 7) rerun with the jump/row-insertion moves of 21-22; (iii) then Conjecture A for lobsters by right slides; (iv) bp5, bp4pic when they return.
16. After unit 31: Conjecture S is false. (i) results of the n = 44..48 exhaustive search and the four-leg scan -> README 13 (smallest counterexample; evidence for S'); (ii) referees VV, WW -> Spiral Lemma and (L,2,1) theorem into README; (iii) topblock2, spiderEq, bp4pic when they return; (iv) characterise exactly which three-leg spiders fail (mod-15 pattern); (v) then items 15(ii), (iii).
17. After unit 32: (i) topblock3, topblock4, why44, spiderEq when they return; (ii) referees for topblock2 (families, reduction, hole obstruction) and bp4pic (mirror picture); (iii) n = 46..48 exhaustive results -> smallest counterexample; (iv) then top blocks for length 3 and mixed lengths.
18. After unit 34: (i) EE/FF on Theorem W -> README §13 (exact failing set; (L,3,1) observation must change: 727 fails); (ii) GG/HH on len2 caps -> offset 2 Proved; (iii) topblock5 (offset 3), topblock3; (iv) n = 47, 48 results; (v) tell the Visual proof session that Conjecture S fails; (vi) legs of length 5 equal-leg rule needs three groups; (vii) hand argument for alternation at small L (why 44 by hand).
19. After unit 35: (i) why44/PROOF.md -> two referees -> README Theorem W; (ii) topblock5, cpsum, spiderEq5 returns; (iii) n = 48 result -> state smallest counterexample; (iv) split bound T ≥ m + k/2 needs a second referee (cheap); (v) window 4m+3..6m+4 direct construction; (vi) hand argument at L = 44.
20. After unit 36: (i) MM -> README Theorem W (Proved modulo listed computations; apply LL's six minor points to PROOF.md); (ii) last two n = 48 cases -> README: (44,2,1) is the smallest counterexample; (iii) window, topblock5, spiderEq5 returns; (iv) if the window closes: Theorem 'top block for every m and k ≥ 2m+1' and the consequence for Conjecture TB restricted to legs of length 2; then legs of length 3 and mixed.
21. After unit 37: (i) window, topblock5, spiderEq5 returns; (ii) referee PP on the split bound; (iii) if the author says so, one literature unit: is 'one leg of length m plus k legs of length 2' already known graceful (spiders with many legs of two lengths), Theorem W, stacking vs Skolem/Langford; (iv) same end-to-end check for the upper half 3m+3..4m+2.
22. After the window return: (i) QQ, RR -> README §15 (even k and 6m+3 in the window); (ii) odd k in [4m+3, 6m+1]: new helper (E-like frame with one outlier, R3 deformed, per-residue m mod 3 templates); (iii) corollary then extends to every even k ≥ 4m+2 by insertion? check what insertion gives with only even window cases.
23. After unit 38: (i) windowodd, topblock5, spiderEq5 returns; (ii) if odd k closes: theorem 'top block for every m and every k ≥ 2m+1' (reduction to the window is already Proved) and corollary for every k ≥ 2m+1; (iii) literature unit on the graceful family only on the author's word.
24. After windowodd: (i) SS, TT -> README §15; (ii) the two remaining lines k = 6m+1 and k = 6m−1 (m odd): new helper with the 33 solver blocks in windowodd/open_blocks.json; (iii) topblock5, spiderEq5.
25. After topblock5: (i) WW, XX2 -> README §15 (offsets 3 and 5 complete); UU -> README §13 (legs of length 5); (ii) window lines k = 6m+1 and k = 6m−1 (m odd): helper with windowodd/open_blocks.json and the offset-3/5 recursion; can the recursion be made uniform in m (base blocks by formula)? (iii) even offsets 4, 6 by the same recursion (classes 0, 2, −2).
26. After unit 40: (i) windowlast, top3 returns -> own check, two referees; (ii) even offsets 4, 6 by the merge recursion (classes 0, 2, −2) if the lines stay open; (iii) literature unit on the graceful family only on the author's word.
27. After unit 41: (i) YY2, ZZ2 -> README §15 (length-3 blocks: bound, forced shape, F2, insertion); (ii) windowlast return; (iii) length 3: a frame for a range of k (the two sum-matchings out of the bottom band are coupled only by L3 < L2; try bottom band = second labels with k up to 3m+1, where zigzag blocks were observed to exist), and a perfect-ladder family; (iv) Lemma N for legs of any length L (is the bound always 2m+1?).
28. After Theorem 15.1: (i) YY2, ZZ2 on length-3 blocks; (ii) the same theorem for legs of length 3 (bound 2m+1 again; need a frame for a range of k and a split family), then mixed lengths = Conjecture TB; (iii) a picture page for Theorem 15.1 the author can speak to (bench-style: bottom m labels, the block on top, the ladder with its hole); (iv) literature unit on the author's word.
29. After unit 42: (i) top3b, topL returns -> own check, two referees; (ii) stackpage: done, https://claude.ai/artifact/8VMqDAD8G21qnPAtqVKDck ; (iii) literature unit on the author's word.
30. After unit 43: (i) top3b, mix23, AF returns -> own check; referees for anything theorem-like; band count -> Proved only if AF finds no gap; (ii) is the coin bound the exact criterion away from long-leg tight cases? state as a conjecture once the exceptions are understood ((10,2,2): why?); revisit Conjecture TB in that light; (iii) literature unit on the author's word.
31. After unit 44: (i) AI -> if no gap, README §15 entry for Rot3 (mixed stacks below 2m+1 for every m >= 3), the lift, the four sequences at c(m) (hypothesis m >= 1), map and picture page line; (ii) top3b, shortleg returns -> own check, referees; (iii) literature unit on the author's word.
32. After unit 45: (i) AJ -> if no gap, README entries for Theorem F and S2 (with AK's added justifications); (ii) top3b, longleg returns -> own check, referees; (iii) a corrected TB: bound the longest leg in terms of the number of legs (data in own_longleg.out); (iv) literature unit on the author's word.
33. After unit 46: (i) top3c, longleg returns -> own check, referees; (ii) corrected TB (bound the longest leg by the number of legs); (iii) c(m) for every m; (iv) literature unit on the author's word.
34. After unit 47: (i) ladder3 return -> own check, referees; (ii) corrected TB: conjecture a sufficient condition (longest leg below a bound growing like 4^(k/2m)?) from the exact tables; test on mixed short legs; (iii) picture page for the Long-Leg Theorem (spiral, holes, doubling) the author can speak to; (iv) c(m) for every m; (v) literature unit on the author's word.
35. Author's steer 7 Dec (top priority): constructing on the grid with debt (helper gridpieces); then a picture page of the grid; items in 34 after that.
36. After unit 48: (i) gridpieces return -> own check; target statement: a spiral with k holes whose (hole, missing length) pairs sum to N-1..N-k exists for every b >= b0(k) -> spider (b, 2^k, 1) graceful; then drop the extra edge; (ii) ladder3 return; (iii) grid picture page.
37. After Theorem 15.3: (i) second referee for the Tops Lemma; (ii) the other two residue classes for odd k and all classes for even k: a uniform rule mixing holes near 2/3 with 2/5, 4/5 (core certificates exist for k <= 18); goal: (L, 2^k) for every L and k >= 3; (iii) same mechanism with short legs of length 3, and with two long legs; (iv) picture page for Theorem 15.3 and the tent map; (v) literature unit on the author's word (now worth asking: is (L, 2^k) known graceful?).
38. Literature follow-up (cheap, do next unit): read arXiv:2605.02303 (three-edge legs + pendant leaves) against Theorem 15.2; Gallian survey 2025 spider section; then choose targets NOT covered: bases with several long legs, legs of length 3, two long legs + 2s beyond Shan-Zhong Thm 5.
39. After (45): (i) onestep return -> report to the author with pictures; (ii) read Bahls-Lake-Wertheim 2010 (open access) and Gallian 2025 spider section; (iii) referees for ladder3's fattened-ladder statement if the even gap is pursued; (iv) item 37.
40. After onestep: (i) own independent check of the E <= 1 chain at n <= 11 and the n = 12 failure of E <= 0; (ii) push E <= 1 to n = 14, 15 (cost?); (iii) look at WHICH bracket is re-hung in the E = 1 steps: is there a rule (always the shortest? always adjacent to the gap?) -- that is the limitation-pattern to mine, in the author's sense; (iv) page with the pictures.
41. After unit 49: (i) rehang, AS returns; (ii) resolve the 6-placement discrepancy at n = 13; (iii) Gallian 2025 spider section for anything on 'adding many equal legs to a graceful spider'; (iv) choose a target family outside BLW / Shan-Zhong / five-leg results and aim the debt mechanism at it: e.g. two long legs plus k legs of length 3, or several long legs plus 2s.
42. Next: (i) read the four unread spider papers (Jampachon et al.; Huamani et al. Contemp. Math. 2024; Saengsura-Poomsa-ard EJPAM 2025; Kanetkar-Sane) against Corollary 15.4; (ii) widen 15.4: any base family with a Proved deal (sections 13, 20, 22: stems with hubs are NOT spiders -- stacking legs at a hub?) ; (iii) rehang return; (iv) a one-page statement of the strongest candidate-new result with its proof chain, for the author to judge whether it is worth packaging.

(50) Between units, 7 Dec: literature for Corollary 15.4. Read from PDFs: Saengsura-Poomsa-ard EJPAM 2025 (Thms 1-7; Thm 7 = one arbitrary leg + equal legs, any number: covers K = 1 and the one-long-leg cases); Huamani-Tajudeen BICA in press (7l-1 legs: 3l of length 4m+1, 4l-1 of length 2m+1). As quoted: Kanetkar-Sane (3-6 legs AP), Huamani-Atoche 2024 (3l legs, ratio 1:2; PDF 403), Dumitru-Nacu arXiv:2607.12597 (self-matched legs packing; fixed legs + many unit legs, hub 1; conditional six-arm reduction), Rofa arXiv:2611.29448 (T(k,4) 0-rotatable). None covers Corollary 15.4 for K >= 4 (length-2 tops) or K >= 2 (length-3 tops). Unread: Huamani-Atoche full text, Jampachon et al. Also untracked 13 compiled binaries that had been committed by mistake.
43. Next: (i) one-page statement of Corollary 15.4 + proof chain for the author; (ii) Dumitru-Nacu self-matched legs vs our top blocks: can their multiplicative legs (labels q+1, 2q+1, ...) be read as brackets and combined with stacking? (iii) Rofa 0-rotatable T(k,4) vs our onestep finding (free extension at rail ends = 0-rotatability); (iv) rehang return.

(51) Between units, 7 Dec: the author supplied Huamani-Atoche 2024 (PDF not committed). Thm 2: 3l legs, l of length 2m+1, 2l of m+1; Thm 3: 3l+2 legs, one of 2m+1, l of 2m+2, 2l+1 of m+1; Thm 4: 3l-1 legs, l of 2m+1, 2l-1 of m+1; all l, m > 1. No overlap with Corollary 15.4 (ratio about 1:2 vs k >= 8K+1). Only Jampachon et al. remains unread.

(52) Between units, 7 Dec (author: "would love for you to discover more graceful shapes"; "start now"): Corollary 15.5 written: a top block sits on ANY graceful labelling with 0 at the attachment vertex, so any graceful tree + k >= 2m+1 legs of length 2 (or odd k >= 2m+1 legs of length 3) at the 0-vertex is graceful; towers repeat. own_hairs.py: 180 trees checked (bases 2..6 edges, random tree placements). Literature: not found in two searches; nearest Huang-Kotzig-Rosa 1982 alpha-gluing (2^k has no alpha-labelling, k = 3..5 own brute force), Barrientos-Minion P3 for rho-labellings. Needs: two referees are NOT needed for the corollary itself (definition + Proved theorems) but the base-independence sentence should be read by one referee; proper literature check (HKR 1982 statement, Koh-Rogers-Tan, Barrientos-Minion).
44. Next (shape discovery, author's list): (1) done -> referee + literature; (2) towers: done inside 15.5; (3) mixed blocks of lengths 2 and 3 (helper); (4) blocks of equal legs of length 4, 5: thresholds by search then a rule; (5) more spider bases with Proved deals. Also: which vertices of which trees can carry 0 (0-rotatability; Rofa) decides WHERE hairs can go.

(53) Between units, 7 Dec (author: "in those cases where there isn't enough to shuffle between, is there an additional maneuver?"): fewhairs experiment (own_few.py, own_few1.py, own_gap.py). T on m <= 6 edges, v any vertex, k legs of length 2 at v, k < 2m+1. Manoeuvre: keep a graceful labelling g of T (0 at v), open ONE gap of 2k cells at position p (old labels >= p move up 2k; old brackets crossing p get longer by 2k), drop the k legs into the gap. Observation (m <= 6): k = 3 works for every (tree, vertex) and for all labellings at m <= 5, 1320 of 1419 at m = 6; k = 5 works for every labelling; k = 1 and k = 2 work for the same labellings, about 60% (883 of 1419 at m = 6), and fail for some (tree, vertex) pairs. With holes anywhere (not one gap): k = 2, 3 work for every (tree, vertex) at m <= 5. Holes show no preferred fractions (unlike the long-leg case). Gaps sit low on the rail, where most old brackets cross.
45. Next: fewhairs to m = 7, 8 in C++; find the rule: given g and k, which p works and what the legs are (crossing set = old lengths >= some bound?); aim: 'every graceful tree + k >= 3 legs of length 2 at the 0-vertex is graceful' or its true threshold.

(54) Between units, 7 Dec (author's idea: shuffle labellings to move the 0; my variant: hang legs from a vertex with ANY label inside one gap). own_any.py, every tree on m <= 6 edges, every vertex u (77 pairs at m = 6), every graceful labelling, k = 1..4 legs of length 2 at u, one gap of 2k cells: Observation: some (labelling, gap) works for EVERY (tree, vertex), every k = 1..4, m <= 6 -- including the one vertex at m = 5 and the one at m = 6 that cannot carry 0 or m. Working label of u: any; with k >= 3 the end labels work for all but one pair.
46. Next: C++ version to m = 10-11, k = 1..6; then the rule. Candidate theorem shape: 'T graceful, u any vertex, k >= 1: T + k legs of length 2 at u is graceful' is of course implied by GTC; the content would be a CONSTRUCTION from a labelling of T by one gap. Find for which (g, u, k) a gap exists and whether a canonical choice of g exists (e.g. g with u at an end label, k >= 3).

## Unit 50 (7 Dec 2026, 16:51 UTC)
Topic set by the author during the day: discover more graceful shapes; manoeuvres when there are too few legs to stack; hang additions from any vertex.
Own work: gap.cpp (fast one-gap experiment). Every tree on 5..12 vertices, EVERY vertex u (6612 (tree,vertex) pairs at 12 vertices), every graceful labelling until solved, k = 1..6 legs of length 2 at u, one gap of 2k cells. Observation (n <= 12 vertices): k = 3, 4, 5, 6 work for every (tree, vertex). k = 1 and k = 2 fail for the same pairs: none up to 8 vertices, 2 at 9, 2 at 10, 2 at 11, 4 at 12; the failures are the two far leaves of one family (a hub with leaves, joined to a vertex carrying two paths of length 2) plus one relative at 12. own_where.py (m = 6, k = 3, 0 at u): no simple predictor of the gap position found (not 'lowest', not 'most brackets crossing'); the rule is helper work.
Helpers running (launched between units, count as this unit's three): rehang (Opus), hairs45 = top blocks of equal legs of length 4, 5 (Opus), mixed23 = mixed blocks of lengths 2 and 3 (Opus). None returned yet.
Also this stretch (entries (50)-(54) above): Corollary 15.4 literature check completed except Jampachon et al.; Corollary 15.5 (hairs on any graceful tree) written; fewhairs experiments.
47. Next: (i) process hairs45, mixed23, rehang when they return; (ii) helper: the RULE for the one-gap move with k >= 3 (which labelling, which p, explicit legs), starting from caterpillars/paths where labellings are explicit; (iii) one referee to read Corollary 15.5's base-independence sentence; (iv) the same one-gap experiment for legs of length 3 and for single leaves + one leg; (v) one-page statement for the author (15.4 + 15.5).

(55) Between units, 7 Dec (author: removal methods; "with enough addition/removal rules..."): moves.cpp = moves graph on labelled graceful trees from the single edge. Moves: add leaf by opening one cell (1), remove leaf by closing its cell (2), add a leg of length 2 at any vertex by opening two cells anywhere (4), remove a pendant leg (8). Observation: mode 1 reaches 547/551 trees at 12 vertices, 1290/1301 at 13, 3122/3159 at 14 (agrees with onestep and own_chain; states 34635 at 13 = my 69270 / 2 by mirror). Mode 3 (leaf add + remove, cap 12 and 13): no gain. Mode 5 (leaf add + leg add): EVERY tree at 12, 13, 14 vertices. Mode 15: same trees, more labellings. Running: mode 5 and mode 1 to 16 vertices. Also web/stack-pictures.html published (https://claude.ai/artifact/7mquLwGxtm5pWzsqJntjwW).
48. Next: result at 15, 16; if it survives: which trees NEED the leg move and where; minimal move set; an independent re-implementation (helper) before believing it; the statement 'every tree is built from an edge by leaf and leg additions with cell insertion only' implies GTC -- look for the first failure by pushing sizes (17+ needs a wider state encoding).

(56) 7 Dec: moves.cpp to 16 vertices. Mode 5 (add leaf by one cell, add leg of length 2 by two cells): 7741 of 7741 trees at 15 vertices, 19320 of 19320 at 16 (6,272,599 labelled states up to mirror at 16). Mode 1 (leaves only): 7628 of 7741 at 15, 18969 of 19320 at 16. Observation, n <= 16 vertices; unrefereed, single implementation (mode 1 agrees with two earlier independent counts up to 13).

(57) 7 Dec: mixed23 helper returned (src/attack2/explore/mixed23/REPORT.md). Theorem M (helper: Proved; here: AWAITING REFEREES): for every m and every a + b = 2m+1 an explicit top block of a legs of length 2 and b legs of length 3 (Lemma D: second labels 2m+1+D2, 2m+1+D3 with D2 u D3 = [-m,m] displacement sets of permutations; comb + CP(m,s)). Theorem A1 (awaiting referees): one leg of length 2 plus any even b >= 2m legs of length 3 -- bypasses the open even gap of Theorem 15.2 at the cost of one short leg. Theorem B, ladder line, three moves (top cut, top lift, bottom extension). Observation: for lengths 2, 3 the coin bound is the only obstruction (m <= 5, a+b <= 2m+12). Own check: own_mixed.py (Lemma D formula with permutations found by search, every split, m = 1..4, 28 blocks, from the definition); helper's mixed.py rerun m, t <= 60.
(58) 7 Dec (author: prioritise pushing past 16 and which trees need the leg move): beam.cpp (additions only, keep at most B labellings per tree; sufficient test). B = 3 misses trees from 13 vertices on; B = 10 misses 1 at 15; B = 30 reaches all to 16 (agrees with exact). Running: B = 30 to 21 vertices. profile.py: trees that leaf-adding misses (4 / 11 / 37 at 12 / 13 / 14 vertices) have few leaves (3 to 6) and 1 to 3 branch vertices: long-legged trees (spiders and near-spiders); e.g. spider (5,3,3) at 12.
49. Next: beam result; two referees for Theorem M + A1 (mixed23) next unit; hairs45, rehang, cutrule returns; README entries for Theorem M / A1 after referees; moves-graph result needs an independent implementation before it goes in the README.

(59) 7 Dec: cutrule helper returned (src/attack2/explore/cutrule/REPORT.md). Theorem P (parity cut; helper: Proved; here AWAITING REFEREES): if every odd old length crosses the cut p, the crossing even lengths are exactly the evens >= 2e, and u is at distance 2e-1 or 2e from the gap, then the one-gap move works for EVERY k >= 1 with nested pairs; converse for k = 1, 2. Theorem C (clean cut, rests on Theorem 15.1; awaiting referees): cut crossed by exactly the m-t longest brackets, u at distance t+1 (ANY label) => works for every k >= 2t+1; k <= 2t never. Coverage (Observation, n <= 12 vertices, every vertex): every rooted class has a labelling with a parity cut at the right distance (so any k >= 1), except 6 classes which have a clean cut with t = 1 (k >= 3). Fails: no universal threshold for every labelling and every u (m = 4 example). Conjecture R: u at label 0, any g, k >= m+1. Own check own_parity.py: Theorem P's construction from its statement, all trees m <= 6, 7164 (g,p,u) cases, k = 1..6, verified from the definition.
(60) beam.cpp B = 30: 18 vertices all 123867; 19 vertices 317953 of 317955; 20 vertices 823063 of 823065. Rerun B = 200 to 19 in progress.

(61) 7 Dec: hairs45 helper returned (src/attack2/explore/hairs45/REPORT.md). Theorem LB (helper: Proved; AWAITING REFEREES): legs of length 4 and of length 5 form top blocks of k = 2m+2 and k = 2m+3 legs at every offset m (explicit for m >= 3; with 2m+1 and multiples of 2m+1 from gluing/fattening). Theorem PW (AWAITING REFEREES): README Conjecture P (punctured window [-m,m] minus 0 is a block for every m >= 3) by explicit pieces in each class of m mod 4. Observation: for lengths 4, 5 every k >= 2m+1 tried has a block (m <= 5 / 4). Helper's verifiers rerun here (lines.py 60, pwfam.py 100).
(62) beam B = 200 at 19 vertices: 317954 of 317955 (one of the two B = 30 misses recovered). B = 30 at 21 vertices: 2144497 of 2144505. back.cpp = exact single-tree test by taking a labelling apart (leaf / leg removal); on spider (5,3,3): not buildable by leaves (exhaustive, 3264 labellings), buildable with legs -- agrees with moves.cpp, and is a second implementation of the leg move. Identifying the missed 19-vertex trees: in progress.

(63) 7 Dec: rehang helper returned (src/attack2/explore/rehang/REPORT.md). Observation (n <= 16): a re-hang is needed only while the tree has at most 8 vertices; from every labelling of every 8-vertex tree, clean insertions alone reach every tree on n <= 16 (from 7-vertex seeds Fails at n = 15, S(6,4,4)). E = 0 + slide-by-one reaches every tree n <= 14. Bounded-repair (E <= 1) Observation now n <= 16. Twin-leaf lemma (Proved by helper; awaiting referees). Memoryless induction Fails (adversary game, horizon 10 / 12). Leaf-adding misses trees with few leaves and long arms; S(a,2,2) missed for n odd (13, 15). Discrepancy resolved: onestep's 69,276 was a mask-aliasing bug; 69,270 (mine, and rehang's) is right.
(64) Missed at 19 vertices by beam B = 30 (missing.py): two trees. T1 = a path 5-0-5 ending at both ends in a fork of two legs of length 2 ("1 0 1 2 0 10 2 3 3 4 4 5 5 6 5 8 6 7 8 9 10 11 11 12 12 13 13 14 14 15 14 17 15 16 17 18"); T2 = a relative with two extra leaves near the middle. Exact test back.cpp running on both.

(65) 7 Dec: the dumbbell. beam.cpp TARGET mode = exact search restricted to the prunings of one tree (every intermediate of a build is one). T1 (19 vertices; path 5-0-5 with a fork of two legs of length 2 at each end; 4 leaves): with leaf + leg-of-2 additions, labellings reached: 5 at 18 vertices (one shape), 0 at 19. So T1 is NOT buildable by leaf and 2-leg additions: Fails at n = 19 (dumbbell19.out; single implementation of the restricted search, checked on spider (5,3,3) against moves.cpp and back.cpp). T2 (the other B = 30 miss) is reached with B = 200. With a third move, a leg of length 3 by opening three cells (LEG3=1), T1 is reached: 64 labellings (dumbbell19_leg3.out). Escalation so far: end-only leaf fails at 7 vertices; leaf anywhere fails at 12; leaf + 2-leg fails at 19 (one tree); leaf + 2-leg + 3-leg: not yet failed.
50. Next: full beam with LEG3 to 21+; the 8 misses at 21; all-moves search (slide, gap bundles, 3-legs); literature search on generating graceful trees by insertions; referees for mixed23 (M, A1), cutrule (P, C), hairs45 (LB, PW), rehang twin-leaf lemma.

(66) 7 Dec: family.py, dumbbells (path with a fork of two legs at each end; forks (2,2)|(2,2), (2,2)|(3,3), (3,3)|(3,3), (2,3)|(2,3)), 15 to 23 vertices, exact restricted search with leaf + 2-leg additions: every one is buildable EXCEPT the 19-vertex (2,2)|(2,2) one; but the number of labellings reached is tiny throughout (1 to 23; for the (2,2)|(2,2) line: 1, 5, 4, 3, 0, 4, 3, 4, 1 at 15..23 vertices). So the n = 19 failure is a thin margin hitting zero, not the start of a growing family in this line. With the 3-leg move the count at 19 is 64. Reading: long-armed few-leaf trees have very few buildable labellings under small moves; richer moves widen the margin.

## Unit 51 (7 Dec 2026, 17:51 UTC)
Referees launched (Opus, first referees): AU = mixed23 (Lemma D, Theorems M, A1, B); AV = cutrule (Theorems P, C, the Fails example); AW = hairs45 (Theorems PW, LB).
(67) Sampling the lay of the land (author, 7 Dec: sample more, state 'expected' before 'actual'). Margin = number of labellings of the target tree reached by the exact restricted search. First pass (30 trees per group, leaf + 2-leg): 20 vertices, leaves 3/4/5: zero 0/0/0, median 6/10/21; 25 vertices: zero 0/1/0, median 6/6/11.
PREDICTIONS written before reading sample_b.out (100 trees per group; sizes 12..25; leaves 3..6; leaf + 2-leg):
 P1 three-leaf median margin stays between 5 and 8 at every size from 14 up.
 P2 zero-margin trees are at most 2 per group of 100, and at most 10 in all 2800.
 P3 at each size the median rises with the number of leaves (3 < 4 < 5 < 6).
 P4 for 4 to 6 leaves the median falls by a third to a half from 16 to 25 vertices.
PREDICTIONS for two further probes (same samples):
 P5 leaf-only: zero-margin share for three-leaf trees about 20% at 16 vertices and above 50% at 25; for six leaves under 10% at 16.
 P6 three moves (with the 3-leg) at 25 vertices: no zero margins; medians at least 5 times the two-move medians.

ACTUAL (sample_b.out, 100 random long-armed trees per group, leaf + 2-leg; median margin by leaves 3/4/5/6):
 12 vertices 9.5/27/50/107; 14: 9/23/51/152; 16: 12/20/45/125; 18: 6/14.5/38/106; 20: 7/10/25.5/73.5; 22: 6/11/20/44.5; 25: 5/7/14/31.5.
 Zero margins: none up to 18; 1 at 20 (4 leaves); none at 22; at 25: 5 (3 leaves), 4 (4 leaves). 10 in 2800.
 P1 WRONG at 14, 16 (medians 9, 12): the three-leaf margin is not flat, it sinks slowly from about 10 to 5.
 P2 WRONG per group (5 and 4 at 25), right in total (10): zeros are not spread evenly, they concentrate at the largest size.
 P3 RIGHT at every size.
 P4 WRONG in size: the fall from 16 to 25 is 65% to 75%, not a third to a half.
 P5 (sample_leaf.out) roughly RIGHT: leaf-only zero share, three leaves: 4% at 12, 28% at 16, 22% at 20, 48% at 25; six leaves 0%, 2%, 25%, 64%.
 Reading: under leaf + 2-leg the margin decays steadily with size (roughly halving every 5 vertices for 4 to 6 leaves) and zeros start to appear around 20 to 25; it is the leaf-only curve delayed by about 10 vertices, not a flat thin margin. So the two-move set does give out; the 19-vertex dumbbell was the first hole. Holes are sporadic at first (author: 'swiss cheese').
(68) Literature (two searches + one paper read by a helper): Dagal and Hugo, 'Propagating Graceful Graphs and Trees', arXiv:2105.01514 (2021): adjacency-matrix view; add one vertex, shifting labels up to make room; claims to generate all trees 'but not necessarily graceful'; no computation, no multi-vertex pieces for trees, no removal. Nearest thing found to the moves graph; the reachability measurements here were not found. Mehendale arXiv:math/0503484 claims a proof by recursive generation; not accepted. Not found: counts of trees reachable by graceful-preserving insertions.
51. Next: referees AU, AV, AW; second referees (sonnet) after; P6 result (three moves at 25); README entries for the day's results once refereed; independent re-implementation of the restricted search before the Fails-at-19 claim goes in the README.

(69) Referees. hairs45: AW (opus) and AY (sonnet) both no gap -> Theorem PW (punctured window, every m >= 3; settles the conjecture after Theorem 13A) and Theorem LB (2m+2 and 2m+3 legs of length 4 and 5) are Proved and in the README. mixed23: AU (opus) no gap, seven wording corrections appended; second referee AX (sonnet) running. cutrule: AV running.
 P6 partial (sample_leg3.out): 25 vertices, 3 leaves, with the three-edge leg: 0 of 100 missed, median margin 825 (was 5 with two moves).
(70) Dense scan of the zone where two-move misses begin (author's steer: coarse point cloud, then denser where interesting). Run: sample.py n L 300 seed 7, n = 21..25, L = 3 and 4, leaf + 2-leg (sample_dense.out).
 EXPECTED before reading: D1 share of zero margins rises steadily with n, no jump: L=3 about 0.5%, 1%, 2%, 3%, 5% at 21..25; L=4 about 0.5%, 0.5%, 1%, 2%, 4%. D2 the zero trees share a shape: both ends of the spine carry a fork (two legs within 2 of the end), like the dumbbell. D3 median margin falls by under 10% per vertex.
 ACTUAL (sample_dense.out, 300 per group): zero margins L=3: 3, 5, 20, 10, 13 at n=21..25; L=4: 0, 0, 0, 7, 5. Medians L=3: 6, 6, 4, 5, 6; L=4: 11.5, 10, 8, 8, 7.
 D1 WRONG: not steady. L=3 peaks at 23; L=4 has none to 23 then jumps at 24. D2 WRONG for three leaves: the missed trees are spiders with two short legs of nearly equal length (4 to 7) and one long leg, not forked ends. D3 RIGHT: the three-leaf median is flat (4 to 6) across 21..25.
(71) Exact map of the holes among three-legged spiders (spider3.py, every S(a,b,c) with 12 <= n <= 25, leaf + 2-leg, exact restricted search; spider3.out). Not reached: none for n <= 20; n=21: (4,4,12); 22: (5,5,11); 23: (4,5,13), (5,5,12), (5,7,10); 24: (4,4,15), (5,5,13), (5,7,11), (6,6,11); 25: (2,11,11), (5,5,14), (5,7,12), (6,6,12). 13 of 425 spiders. The 300-sample found exactly this list at every size. Observation (n <= 25): holes are isolated; (5,5,c) is missed for c = 11..14, (5,7,c) for c = 10..12, (6,6,c) for c = 11, 12; (4,4,c) at c = 12 and 15 only. With the three-edge leg at 25 vertices: 0 of 100 missed for 3 leaves (median 825) and for 4 leaves (median 1164.5).
52. Next: does (5,5,c) stay missed for all c >= 11 (needs n > 25: widen beam keys or a spider-specific search)? Picture of one hole: why S(5,5,11) cannot be taken apart. Second referees AX (mixed23), AZ (cutrule).
(72) mixed23: second referee AX (sonnet) no gap -> Theorems M, A1 (and B, ladder line) Proved; M and A1 in README §15. cutrule second referee AZ still out.
(73) cutrule: second referee AZ (sonnet) no gap -> Theorems P and C and the Fails example Proved, in README §15 (new block "The one-gap move").
(74) spiderbuild.cpp: second, independent exact search for three-legged spiders (states = sorted edge lists, no size limit). Agrees with beam TARGET mode on every spider 12..25 vertices (same 13 not reached). Extended to 36 vertices (spidermap.out): not reached 6, 6, 10, 11, 12, 17, 22, 24, 26, 28, 31 at n = 26..36 (of 52, 56, 61, 65, 70, 75, 80, 85, 91, 96, 102). S(5,5,c) is not reached for every c = 11..25. Observation, n <= 36: the share of three-legged spiders not buildable by leaf + 2-leg insertions grows from 3% at 21 vertices to 30% at 36.
(75) Author's question: combine the bundle theorems with removal. shrink.py: base path with 2 or 3 edges, full bundle of 2m+1 two-edge legs (every block found, 6 and 28), then remove leaves or pendant 2-legs by deleting cells. Result: one leaf can come off, then nothing; T + j legs is not reached for any j < 2m+1. Fails as stated (m = 2, 3). Reason: in a block every leg's first length is its own label, so deleting cells below it breaks the top lengths.
53. Next: why S(5,5,c) is never reached (aim: a proof that it is not buildable for every c >= 11: an infinite family); picture of one hole; three-move map for spiders past 25.
(76) Structure-respecting trade (author: "removal that respects structure sounds ideal"). Found: leaves act as filler inside a block of two-edge legs. Theorem F (explore/leaffill/REPORT.md, awaiting referees BA opus, BB sonnet): a block of a leaves and b two-edge legs exists at offset m iff 2a+b >= 2m+1 (b odd), >= 2m+2 (b even). Necessity by the matching-sum (coin) inequality; sufficiency by legs (2m+2+i+p(i), m+1+i) with p a CP(j,0) or CP(j+1,1) permutation, leaves in the gap. Brute force m <= 4 agrees (trade_check.py); 297 blocks built m <= 9 (build.py).
 Author steer (7 Dec): negative results ("this fixed move set cannot build S(5,5,c)") are less interesting than what can be done; pursue a negative proof only if it yields sub-theorems about what is possible. So item 53's proof attempt is dropped; the spider map stays as an Observation that guides which larger pieces to add.
54. Next: referees BA, BB; the same leaf-filler trade for legs of length 3 and for mixed bundles; filler at vertices other than 0 (via the one-gap move); which filler pieces close the spider holes.
(77) Leaf filler: referee BB (sonnet) no gap, own brute force m <= 4 and 1260 blocks m <= 20; BA (opus) still out. An unverified illustrative formula for p removed from the write-up (it was wrong at j = 1).
(78) Leaf filler in the one-gap move (gapfill.py, every labelling of every tree with up to 9 vertices, every vertex u): Observation n <= 9: a leaves + b two-edge legs can be added at u from some labelling for every (a,b) tried with a <= 3, b <= 3, except (0,1) and (0,2), which each fail for one rooted tree at 9 vertices (as found before). With one filler leaf both failures disappear.
55. Next: gapfill in C++ to 12 vertices (the k = 1, 2 failures there were 2, 2, 4 pairs at 10, 11, 12); a cut rule with filler.
(79) Unit 52 (budget 61). gapfill.cpp, every labelling of every tree on 8..12 vertices, every vertex (gapfill_11.out). Rooted trees for which the one-gap move never works: (a leaves, b legs) = (0,1): 0,1,1,1,3 at 8..12 vertices; (0,2): 0,1,1,1,3; (1,1): 0,0,0,1,1; (2,1), (1,2), (2,2): none. Observation n <= 12: two filler leaves with one leg, or one filler leaf with two legs, can be added at every vertex of every tree.
 Launched: literature search on today's results (explore/literature2), unification of arm lengths (explore/unify). Referee BA on leaf filler still out.
(80) Leaf filler: referee BA (opus) no gap -> Theorem F Proved, in README §15 with explicit permutations (BA's closed forms, own check j <= 199).
(81) Lean pilot (author: "yes start the lean pilot"). Lean 4.35.0 installed through Nix (the usual installer and the release downloads are blocked here; no Mathlib). lean/LeafFill.lean: Theorem F construction, odd case, checked: label_range, label_inj, label_surj, length_range, length_inj, length_surj, decreasing; axioms propext and Quot.sound only. Next for Lean: even case; a definition of graceful labelling and the stacking step; Theorem 15.1.
 Even case also checked: lean/LeafFillEven.lean (same seven statements, same axioms).
(82) Literature search 2 (helper, web): report saved in explore/literature2/REPORT.md. Framework known (Superdock 2014 "consistent range-relaxed graceful"); m = 0 cases known (Bahls-Lake-Wertheim 2010; Shan-Zhong 2026); HKR 1982 = clean cut t = 0; punctured window = additive permutation fixing 0 (not found); general-T thresholds and parity/clean cuts not found. Jampachon et al. 2014 found and read (no overlap). Highest-priority unread: Jin et al. 1993 (joint sum). README attribution paragraph added before Theorem F. Note: Theorem F's "iff" assumes b >= 1 (stated).
(83) Unit 53 (budget 62), 7 Dec 18:51. Lean: lean/Stack.lean (definitions Graceful, Block; theorem stack; lemma perm_range_of_surj) and lean/LeafFillTree.lean (leaf_filler_odd: Theorem F odd case end to end, for every graceful T and j < m). Axioms standard only. Not in Lean: "connected with N edges = tree"; even case end to end; only-if.
 Spider holes with pieces up to 3 (holes3.out, still running): the first 11 holes (21..25 vertices) all close, 163 to 1013 labellings each.
 sample_leg3.out complete: 25 vertices, three moves, 100 each for 3, 4, 5 leaves: 0 missed; medians 825, 1164.5, 1853. P6 held.
 Helpers launched (opus): explore/zero (which vertices can carry 0, and what covers the rest), explore/branchy (arms that are not paths). Still running from unit 52: explore/unify.
56. Next: results of unify, zero, branchy -> referees; Lean even case end to end and Theorem 15.1; one-page statement for the author; classical gluing constructions crossed with stacking; Jin et al. 1993 when the author supplies it.
(84) Author supplied six PDFs (not committed): Jin et al. 1993 (joint sum), Liu et al. 1993 (radical product), Abrham-Kotzig 1981, Van Bussel 2004, Guyer 2016 thesis. Read. No overlap with the bundle theorems: joint sum Thm 2.1 is a chain T-R-R through the 0 vertices (own check of the label formula); glue tree = tree with an alpha-labelling. Punctured window: classical for m = 0, 3 mod 4 via middle-zero extended Skolem sequences + Abrham-Kotzig (own search lit_rosa.py, n <= 12); m = 1, 2 mod 4 not found. Van Bussel: non-0-ubiquitous trees 1,1,3,3,4,5,9,9,14 at n = 6..14, explicit conjectured class; passed to the 'zero' helper for comparison. Guyer: leaves at 0 then transfers elsewhere (the author's earlier question 'leaves at 0 that let you add elsewhere' is this technique). README attribution paragraph updated.

### (85) Up-and-down: additions plus removals on the spider holes (author's steer, 7 Dec)
`explore/moves/spiderud.cpp` (BFS, moves = add or remove a pendant leaf or 2-leg at the 0-vertex side per the build rule, universe = sub-spiders of the target enlarged by EXTRA per leg), `updown.sh`, `updown.out`.
Observation (three-legged spiders, 21..30 vertices, pieces <= 2): of 58 spiders not reached by additions alone, 34 are reached with removals allowed inside the target, 3 more with overshoot 2, none more with overshoot 4; 21 still not reached (e.g. (4,4,12), (4,4,15), (2,11,11)). S(5,5,11) is reached. One implementation only; not in README.

### (86) Removal rule and up-and-down on general trees (7 Dec)
`explore/moves/REMOVAL.md`, `removable.py/.out`, `treeud.cpp`, `treeud_dumbbell.out`.
Leaf rule (argument written, not refereed; 0 mismatches on every tree placement n <= 10): a leaf with bracket length r can be removed iff the brackets passing over it are exactly those longer than r.
Observation n <= 10: share of placements with no removable leaf or 2-leg: 0,0,10,15,19,24,29 % at n=4..10.
Dumbbell T1 (19 vertices): removals inside the tree NO; with a temporary 2-leg at the spine midpoint YES. treeud agrees with spiderud on 13 holes.
Pieces <= 3 on spiders: additions alone already build every three-legged spider 21..36 (scale_3.out), so no up-and-down needed there yet.
Next: (57) which scaffold positions rescue a hole (the middle vertex worked, the ends did not); (58) 2-leg removal rule in the same over/under form; (59) referees for the leaf rule.

### (87) Blind-context session (author's idea, 7 Dec)
A separate cloud session with no repository and no terminology ("Blind rules exercise", session_01MUVKBFfNnbHXwrvqjBi8Sa, opus). Brief (`explore/blind/brief.txt`) says openly that the name and background are withheld on purpose; data = every tree placement at 4, 5, 6 vertices plus samples at 8 and 9, as shuffled lists of pairs (`makedata.py`, `data.txt`). Asked for: validity rules, a picture, moves up/down/sideways (esp. down and up by more than one), reach from size 4 to size 6, own questions. Counts as one run. Read its report with list_events when it finishes.

### (88) Blind session 1 report; session 2 launched; unify helper returned (7 Dec)
Blind 1 (`explore/blind/REPORT_v1.md`): recognised graceful trees at once; independently found the leaf-removal rule in the same over/under form (independent confirmation of REMOVAL.md); two moves not in our toolkit: BRANCH FLIP (edge (u,s): reattach the s-side subtree from u to 2s-u, allowed when 2s-u is in range and outside the subtree; same length, same size) and SCALING (multiply labels by k, hang all unused labels at 0 as leaves). Its counts: leaf insertion + mirror + flip reaches 12/12, 40/40, 156/164, 674/752 at sizes 5..8; one stuck group of 8 at size 7.
Blind 2 (author's refinement: no examples, only one 30-point object + black-box checker; datatype = position list, so "distinct differences" is built in and invisible): session_01MUVKBGYzbEmXncrZjwJsmN, `make_v2.py`, `v2.txt`. One run (64).
Unify helper (`explore/unify/REPORT.md`, saved from hand-back; all awaiting referees): Theorem BP (band product), Cor BP3 (a leaves + odd b 3-legs iff a+b >= 2m+1), BP4, window coin bound, Theorem R, Theorem FR (2m+2 legs of length L whenever T(L); L = 4,5,11,15,17,19-28,30-40), FR6. Own check of three worked examples: pass.
Next: (60) referees for BP/BP3 and the window bound; (61) add branch flip to treeud as a same-size move and re-run holes; (62) read blind 2.

### (89) Four blind setups launched (author: "do all 4"), 7 Dec
3 = stuck vs free (two unlabelled groups of 45 at 8 points, `explore/blind/make_v3.py`, `v3_compact.txt`; session_01MUVKBG5Ji7uMdFvG59rvnd). 4 = staircase-board skin with black-box checker (session_01MUVKBGKVz7cBv3dXsEWnj8; checker bug fixed: entry = m-i raised IndexError, now False; session 2 told). Explain-back of `explore/blind/onepage.md` (session_01MUVKBEECgoxrSTLqrH5JwY). Blind referees BC (opus) and BD (sonnet) on Theorem BP / BP3 / BP4 and the leaf-removal rule. Runs: +3 sessions +1 referee pair = 68.
Loose thread started: `treeud.cpp` now has JUMP=1 (same-size move: one bracket jumps along its rail), running on the dumbbell and 12 stubborn spiders -> `treeud_jump.out`.

### (90) Build history as a word; the toolkit as a grid (7 Dec)
Fresh eyes 5 (author's favourite skin): letters (p, s) = open cell p, attach on side s; black boxes legal(word), same(w1, w2); `explore/blind/make_v5.py`, `v5.txt`; session_01MUVKBF8WR5AdHRUi7vaj9M. Own count: legal words 4, 20, 132, 992 at lengths 1..4 building 2, 4, 10, 26 distinct placements (26 of 40 matches fresh eyes 1). Run 69.
`explore/GRID.md`: every result as a cell (direction, where, piece, under it); empty cells listed. Referee BD: no gap on BP, BP3, leaf rule (wording fixes pending); BC still out.

### (91) Referees BC and BD: band product, BP3, BP4 (sufficiency), leaf-removal rule -> Proved, README §15 (7 Dec)
BC supplied the missing hypothesis min S >= h+1 for Theorem BP and corrected one reason in step 2; BD asked for the tau calculation to be written out. BP4 exactness stays an Observation (depends on the unrefereed window bound). Lemma LR (leaf removal) in README with both referees and the independent rediscovery by fresh eyes 1. Still unrefereed from unify: window bound, Theorem R, FR, FR6.

### (92) Bracket jumps merged with additions (7 Dec)
`treeud.cpp` with JUMP=1 (one bracket moves along its rail to any position; state stays a graceful placement of a pruning of the target), pieces <= 2: the 19-vertex dumbbell YES with additions + jumps alone (no removal, no scaffold); spiders (4,4,12), (4,4,15), (2,11,11), (3,9,13), (4,4,17) all YES with additions + jumps (`treeud_jump.out`). Removals add almost nothing once jumps are allowed (state counts within 1%). Limit: arrays hold 26 vertices. One implementation. Caution: this is connectivity of a richer graph, not an induction rule; the question it opens is WHICH jump is needed and when (a jump rule in the over/under form).

### (93) Fresh-eyes results so far; black boxes refused; construction-kit session (7 Dec)
* Sessions 2, 4, 5 declined to execute the base64 checker blob on a peer session's word and stopped to ask. Correct behaviour on their side; lesson: no opaque code in briefs. Sent each the same checker as plain Python (the position-list checker is only an acyclicity test, so "distinct differences" stays implicit). Awaiting their reports.
* Explain-back (`explore/blind/REPORT_explainback.md`): claims 2-4 are sufficient not sharp and the page must say so; claim 6 unreadable without an example and clashes with "old tree never touched"; first sceptic question = "isn't a block just a spider shifted by m?"; best line = "a leaf is worth two arms". Cost reported by the session: about $0.49.
* Fresh eyes 3 (`REPORT_v3.md`): separating property found as leaf-shrinkability (87/90; missed the 2-leg removal); a ONE-bracket jump frees 43 of 45 stuck objects. Cost about $2.41.
* Construction-kit session (author's idea: expose our toolset): `explore/blind/tools.py` (grow, grow2, shrink, jump, mirror, scale, bundle12 = Theorem F, bundle13 = Cor BP3; tested here, 0 mismatches against the theorems' ranges on four bases); targets T19 dumbbell, S(4,4,12), a random 30-point tree, two of its own at 40-50. session_01MUVKBDkMdBzt8ak6pvosH4. Run 70.
Next: (63) fix onepage.md per explain-back (sharpness wording, claim 6 example, answer the "shifted spider" question up front).

### (94) Coverage: what share of all trees do the theorems reach? (author's question, 7 Dec)
`explore/coverage/cover.py`, `cover.out`. Observation, every tree with 6..17 vertices: share covered by Theorem F on a graceful core (some vertex v with a leaves and b >= 1 two-edge legs, rest graceful with v at 0): 16.7, 18.2, 13.0, 10.6, 5.7, 5.1, 2.7, 2.2, 1.1, 0.9, 0.4, 0.3 %. Covered AND outside two classical classes (caterpillars; diameter <= 5): 0 up to 12 vertices, then 1, 2, 9, 14, 43 trees at 13..17 (about 0.1%). Classical for comparison: caterpillars 17% at 17, diameter <= 5 3.1%. Baseline caveat: every tree to 35 vertices is known graceful by computer (Fang 2010, from memory), so "share known graceful" is 100% there; the meaningful measure is share covered by a stated rule. Only two classical classes compared; others (lobster subclasses, symmetrical trees, gluing constructions) not subtracted.

### (95) Scheduled unit, 7 Dec 19:51 UTC (run 71): jumps that free stuck placements; one-page statement revised
* `explore/moves/jumpfree.py/.out` (Observation, every tree placement, 6..9 vertices). Stuck = no removable leaf or 2-leg: 4, 24, 142, 972. Freed by ONE bracket jump (tree shape may change): 4, 20, 136, 902 (100, 83, 96, 93 %). Freed by one jump that keeps the tree shape (a pure relabelling): 4, 4, 70, 288 (100, 17, 49, 30 %). So "jump then step down" nearly always exists, but mostly by passing through a different tree of the same size; relabelling the same tree with one jump works for a third to a half.
* `treeud.cpp`: state key changed to mixed radix (fits up to 33 edges); dumbbell verdicts unchanged (YES with jumps, 3463 states; NO with removals only, 342). `jumprun.sh` running in background on 16 spiders of 27..30 vertices, appending to `treeud_jump.out`.
* `explore/blind/onepage.md` revised per the cold read: says a block is a spider pushed up by m; marks which claims are exact; "away from 0" moved off the page; adds BP3 and the leaf-removal rule.
* Subagent launched: referee BE (opus) on the window bound, leaf lemma and Theorem R of `explore/unify/REPORT.md`. Still out: fresh eyes 2, 4, 5; construction kit; zero and branchy helpers.
Next: (64) read the four sessions; (65) jump rule: characterise shape-preserving jumps that create a removable leaf; (66) coverage with BP3 and Theorem M added; (67) second referee for the window bound if BE finds no gap.

### (96) Branchy helper returned (arms that are not paths), 7 Dec
`explore/branchy/REPORT.md` (saved from hand-back; everything awaiting referees). Claims: forks (root with two leaf children) follow the same exact threshold as two-edge legs, k + 2a >= 2m+1 / 2m+2, proved outside one residue gap with no leaves (Theorem S residue-class construction for stars with c children; Theorem L = Langford/Skolem triples x+y=z read as forks, Classical existence quoted from memory); charge identity (Theorem Q) necessary for every shape but not sufficient (Fails: one chair, m=2, a=3); one broom needs exactly 3m leaves; one chair 2m or 2m-1; chairs need the fewest arms. Own check of five worked examples from the definition: all pass. Next: (68) two referees for Lemma G, Theorem S, Q1, F2, B1, C1.

### (97) Jump rule work (author: "focus on the jump rule"), 7 Dec
* `explore/moves/JUMP.md`: Diamond lemma (two removable leaves stay removable after one is removed; own argument from Lemma LR), Core theorem (every placement has a unique core under leaf removal; stuck placements = cores), defect of a leaf, Jump rule (defect-1 leaf + re-place its one offending bracket on a red-blue pair on the right side). All awaiting referees.
* Observation (`core.py`, `jumprule.py`, every placement, 5..9 vertices): no order-dependent core, no diamond failure; stuck placements have least defect 1 in 2/2, 4/4, 30/30, 156/166, 1022/1110; the rule frees 64-72% of stuck placements from n = 7, any single jump frees 87-95%.
* Fresh eyes 5 (`blind/REPORT_v5.md`) found the diamond property and word-swap rules experimentally; fresh eyes 2 (`blind/REPORT_v2.md`) took the 30-point object down to one edge with 28 shortenings and 37 slides (never more than 4 slides between shortenings) and used a new shortening: contracting the length-1 bracket.
* Background: additions + jumps build spiders (3,4,19), (4,4,18), (3,5,19), (4,4,19) (27-28 vertices); run continues.
* Referees launched: BF (opus), BG (sonnet) on JUMP.md; BH (opus), BI (sonnet) on the branchy report. BE returned on the window bound (correct after an edge-case fix; leaf lemma and Theorem R no gap); second referee for it not yet launched. Runs 73.
Next: (69) contraction of the length-1 bracket: exact rule, and does the core stay unique with it; (70) jump rule with the tree shape held fixed; (71) "bounded slides between shortenings": measure the maximum over all placements n <= 10.
* (97, cont.) `jumpdepth.py`: every stuck placement with n <= 9 needs at most 2 jumps before a leaf is removable (1: 2, 4, 26, 158, 1026; 2: 0, 0, 4, 8, 84). Conjecture J (bounded jumps) recorded in JUMP.md §6.

### (98) Referees BF and BG: diamond lemma, core theorem, jump rule -> Proved, README §15 (7 Dec)
Both found no gap, each with own code on every placement n <= 9. Fixes applied: lemma holds for m >= 2; u stays a leaf because it is not adjacent to v; the single bracket counts as stuck; the jump rule is stated as sufficient only. Conjecture J recorded in README.

### (99) Same-tree jumps; branchy blocks through two referees (7 Dec)
* `moves/sametree.py`, `sametree_k.py`: placements of one tree joined by moving 1, 2, 3, 4 brackets. n=9: 2870 pieces for one bracket; sealed stuck placements 770 / 168 / 4 / 0. n=8: 94 / 14 / 0 / 0. n=7: 26 / 4 / 0 / 0. Every tree on n ≤ 9 has a free placement. Expected before running: single same-tree jumps would connect most placements. Actual: they connect almost nothing. Observation in README §15.
* Referees BH (opus) and BI (sonnet) on `explore/branchy/REPORT.md`: no gap; wording fixes appended to the report. Lemma G, Theorem Q, Q1, S, L, F2, B1, C1 entered in README §15 as Proved.
* Next (72): what are the three-bracket same-tree moves? (candidate: flip of a branch = one long slide; rotation of three brackets round a vertex). (73) author's idea: a grid of where the known graceful families intersect, given to a fresh session.
* (73) done as a first pass: `explore/overlap/overlap.py` flags every tree on 7..13 vertices by eight families (caterpillar, diameter ≤ 5, symmetrical, spider ≤ 4 legs, olive, firecracker, banana, Theorem F). In no family: 0 for n ≤ 9, then 5, 37, 165, 567 at n = 10..13 (4.7, 15.7, 29.9, 43.6%). Attributions from memory. Sent to a fresh session as plain source with neutral names (`table.py`, `brief.txt`).

### (100) What the three-bracket same-tree moves are (7 Dec)
* `moves/three.py`, `three_b.py`, `clean.py`, `via.py` (n ≤ 9). Expected one manoeuvre; found none. 85% of essential three-bracket moves at n=9 are three brackets moving by different amounts, mostly not touching. Group slides and group flips of any size plus single jumps leave 164 sealed at n=9 (any-two-brackets: 168). Half of the essential moves are single jumps through other trees; half pass through non-trees. JUMP.md §8.
* Reading: stop fencing jumps inside one tree. Next (74): work on the full network: from a stuck placement, the shortest route (jumps through any trees, plus leaf removal and addition) back to a free placement of the SAME tree; is its length bounded?

### (101) Jumps as edge exchanges; the shape graph (7 Dec)
* `moves/quotient.py`: exchange-neighbour pairs of shapes realised by a jump: 2/2, 9/10, 27/30, 111/115, 371/378 (n=5..9); shape graph connected, diameter n−3. JUMP.md §9. Placements = common bases of graphic matroid and length-partition matroid. Next (75): which 7 pairs at n=9 are not realised and why; lifting for leaf moves only (share of leaf-move neighbours realised, and from EVERY placement or only some).

### (102) Leaf moves, leaf swing, unjoined pairs (7 Dec)
* `moves/leafmove.py`, `swing.py`, `unjoined.py`. Swing lemma: a leaf bracket's only jump is the turn-over about the leaf (new parent 2l−u), always a tree. Leaf-move pairs of shapes joined by a jump: 8/9, 22/25, 82/85, 243/246 (n=6..9), nearly all by a swing; but mean share of placements that work 0.59 → 0.34. Unjoined families: spiders 2,2,1.. ↔ 3,1.. (none, n ≤ 11); double stars (n−2,2) ↔ (n−3,3) joined iff n even (n ≤ 11). JUMP.md §10.
* Next (76): prove or break the spider midpoint statement; classify double-star placements (few, rigid) to explain the parity; which placements admit the swing to a given neighbour (a rule choosing the placement).

### (103) The unit step (author's knight analogy) (7 Dec)
* `moves/unitstep.py`: for every tree T on n−1 vertices and every one-leaf extension S (9, 20, 48, 115 pairs at n = 6..9), some placement of S has a removable leaf whose removal is a placement of T: the unit step needs 0 jumps for n ≤ 9. Observation. Helper launched for n = 10..13 (`explore/unitstep/`), where leaf-only building is recorded to fail.

### (104) Shadows of formula hosts: negative (7 Dec)
* Author, 7 Dec: "keep reporting on the budget and stay at this pace but it's ok if we go over." The cap of 90 is now a reporting line, not a stop; pace unchanged.
* `explore/shadow/shadow.py`: hosts = standard zigzag placements of all caterpillars on ≤ 14 vertices; shadow = prune removable leaves. Shadows contain only caterpillars (72/106, 136/235, 272/551 at k = 10, 11, 12): pruning a caterpillar gives a caterpillar. Expected some non-caterpillars; wrong, and obviously so in hindsight: a subtree-closed family cannot have a shadow outside itself.
* `shadow2.py`: hosts = caterpillar (≤ 5 edges, standard or mirrored) + Theorem F bundle of two-edge legs with least leaves, ≤ 18 vertices. 77 hosts give only 112 placements in their shadows; 13, 18, 12 shapes at k = 10, 11, 12; none of the trees outside the known families. The formula placements are almost all cores: hardly any leaf is removable.
* Reading: a useful host must be (a) richer than the target and (b) loose (many removable leaves). Formula placements are tight. Next (77): measure looseness (removable leaves per placement) across all placements vs formula ones; find which placements of the 5 uncovered 10-vertex trees' one- and two-leaf extensions are loose (uses the unit-step helper's enumeration).

### (105) Literature check 4; stored tree in a starfish, pruned (7 Dec)
* `explore/lit4/REPORT.md`: Bell–Cummins 2019 ("Graceful pairings", AJC 75) Theorem 3.1 contains block gluing at offset k for exactly 2k+1 equal bipartite pieces, with our pairing δ. Lemma G and all "2m+1 equal arms, no leaves" cases are Classical. Leaf swing = one-leaf Hrnčiar–Haviar transfer. Not found: leaf-filler thresholds, BP with wider spacing, Lemma LR / diamond / cores, jump network. README §15 paragraph added. Still to do: cite Bell–Cummins at Theorem 13, 13A and Corollary 15.5 in their own places; read Koh–Tan–Rogers 1979 and Bell 2019 (Aequationes).
* `explore/shadow/shadow3.py`: bases = every tree placement with ≤ 6 edges (750 hosts with a Theorem F bundle, ≤ 18 vertices). Shadows hold 1730 placements; shapes reached 45/106, 48/235, 51/551, 65/1301 at k = 10..13; outside the known families: 0, 0, 0, 1. Pruning into the base happened for 3 shapes only. Reason: the inner bracket of a two-edge leg is longer than every base bracket but passes over no base vertex, so by Lemma LR no base leaf other than under special positions is removable while a leg remains.

### (106) Unit step to n = 14 (helper report, 7 Dec)
* `explore/unitstep/REPORT.md`: Observation, all trees n ≤ 14: every one-leaf extension (T, S) is realised with 0 jumps (12,486 pairs at n = 14); every tree has a placement with a removable leaf. What fails at 12 is building from a single edge: trees with no buildable placement 4, 11, 37 at n = 12, 13, 14 (first: spider 5,3,3 and three two-branch trees). From buildable starts, one insertion plus 1–3 jumps reaches most; at 14 two trees have no buildable one-leaf deletion. The obstruction is in the path, not in a step.
* Next (78): allow jumps at earlier sizes: least k such that insertions with ≤ k jumps per size reach every tree to n = 14. And: a strengthened statement to carry ("every tree has a placement with a removable leaf" is itself a conjecture-sized Observation; state it).

### (107) Route cost, core sizes, coverage metric, carry-0 helper (7 Dec)
* `explore/route/route.cpp` (least total jumps on any route from a single edge), Observation, all placements n ≤ 13: worst placement 1,1,3,3,4,5,6,6,8 at n = 5..13; per tree 0 for n ≤ 11, 1 for 4 trees at 12 and 11 trees at 13. n = 14 row pending.
* `route2.cpp` traces (15 trees at 12–13): the single jump is an inner bracket in 10, a leaf swing in 5, always changes the shape, and can sit as early as n = 5 on the route (then insertions only).
* `coresize.cpp`: core sizes that occur are 2, 5, 6, …, n (never 3 or 4). Smallest core per tree: 2 for all trees n ≤ 11; at 12: 547 × 2, 3 × 5, 1 × 6; at 13: 1290 × 2, 8 × 5, 3 × 6. **Candidate class that carries forward: placements whose core has at most 6 vertices** (seeds: the single edge, the 2 stuck placements on 5 vertices, the 4 on 6). Next (79): n = 14 for this; is the seed set finite?
* `coverage/cover2.py` (author's metric): trees outside the seven classical families and covered by a proved stacking theorem here (F, BP3, BP4, S on a small base graceful with 0 at v): 0 for n ≤ 11, then 1, 2, 4, 13, 22 at n = 12..16 = 0.18, 0.15, 0.13, 0.17, 0.11% of all trees; none via the Bell–Cummins case only.
* `explore/zero/REPORT.md` (helper): vertices that cannot carry 0, all trees n ≤ 15, are exactly Van Bussel's D′ family (counts match his Tables 1, 2). Leaf-peel lemma, divisor rule (tent map) for D(a,b), reduction of his Conjecture 6 to non-leaves: Proved by the helper, awaiting referees.
* Helpers running: leafy-family step theorem (`explore/leafy/`), standalone note on removal/cores.

### (108) Scheduled unit 20:51 UTC: seeds, standalone note, citations (7 Dec)
* `route/coresize.cpp` with seed identities (n ≤ 13). Seeds: the two stuck placements on 5 vertices are mirror images of one labelling of the 5-path (`1-2 2-4 0-3 0-4`); four stuck placements on 6 vertices. Trees with no buildable placement: at 12, 3 grow from the 5-vertex seed and 1 from 6-vertex seeds; at 13, 8 from the 5-vertex seed and 3 from 6-vertex seeds (3 and 6). Observation: every tree on n ≤ 13 vertices has a placement built by leaf insertions from the single edge, the 5-path seed or a 6-vertex seed.
* Helper (opus) returned the standalone note: `notes/removal_note.md` (removal rule, diamond lemma, unique cores, jump rule, worked 9-vertex example, evidence, literature). It found no gap and expanded three compressed steps. Its two additions (same-survivors remark; pointer to Newman's lemma) are the helper's own and unrefereed.
* README citation edits applied: Bell–Cummins 2019 at Theorem 13 (Novelty), Corollary 15.5, Lemma G, Theorem F; Lemma LR literature line; "Proved" capitalised at Theorem 13. Still to apply from the helper's list: Theorem 13A, 15.4, BP, lines for M/A1/P/C/LB/PW.
* Launched: referee BJ (opus) on the carry-0 proofs (`explore/zero/REPORT.md` §2). Still running: leafy-family helper. `route 14` still computing (6.5 GB).
* Next: (79) seeds at n = 14 (after the route run frees memory): do new seeds appear? (80) second referee for carry-0 after BJ; (81) apply the remaining citation edits; (82) leafy helper's theorem → referees.

### (109) n = 14 route row; usage reading (7 Dec, about 21:00 UTC)
* Usage reading from the author's screenshot: 64% of the weekly limit used; Fable at 47% of its allowance (allowance = up to 50% of the weekly limit); resets Thursday 2:00 AM; "on track". Author: "keep going!".
* `route.out` n = 14 (19 min, 6.5 GB): 73,547,332 placements; by total jumps 0: 221,404; 1: 2,295,426; 2: 10,512,896; 3: 25,000,136; 4: 26,278,636; 5: 8,697,646; 6: 537,760; 7: 3,428. Per tree: 3122 need 0, 37 need 1. Worst placement 7 (it was 8 at n = 13, for two placements). Observation: every tree on n ≤ 14 vertices is built with at most ONE jump in total.
* Remaining citation edits applied (15.4, BP, 13A). `coresize 14` running.

### (110) Three steps approved by the author: leaf-removability, seeds at 14, leafy lemmas refereed (7 Dec, evening)
* **Literature (`explore/lit5/REPORT.md`):** the leaf-removability conjecture (every vertex of every tree can receive a leaf in some placement) is on MathWorld's "Graceful Tree Conjecture" page with the gap construction (credit E. Pegg, pers. comm. 2026) and a reported check for all rooted trees of order ≤ 22 (E. Weisstein 2026, unpublished). Not new here. Status: Conjecture. Van Bussel's paper not opened; our label "Conjecture 6" unconfirmed. Arnold–Vitor 2026 report the same exceptional family ("scorpions") on all 15-vertex trees.
* **`explore/urem/`:** exact search `urem.cpp` (all yes on the exceptional family through 14 vertices; times out beyond) and local search `urem_sa.cpp` with independent `verify.py`. Exceptional family (failing D′ end + one leaf), run to 40 vertices in progress: 532 verified, 3 undecided at the 60 s limit so far (one of them found on a longer rerun), reached 28 vertices. Random Prüfer trees with a random leaf, in progress: 1046 at 20 vertices, 286 at 25, 39 at 30, all verified. Witness search only: "unknown" is inconclusive.
* **Seeds at 14 (`route/coresize14.out`, 16.5 min):** 3122 trees have core 2; 29 grow only from the 5-path seed, 7 from 6-vertex seeds, ONE needs a 7-vertex seed. Expected sizes 5 and 6 only: wrong. "Core ≤ 6" as a carried class Fails at n = 14.
* **Leafy helper (`explore/leafy/REPORT.md`):** insertion catalogue IC, stability ST, gap persistence GP, twin lemma, receivers, Theorem G (graft). Referees BK (opus) and BL (sonnet): no gap in the mathematics; two hypotheses added (ST: v is not the receiver; twin lemma and Theorem G: m ≥ 2). README §15 "Where a leaf can go in" written with the corrected statements: Proved. Conjecture L (every non-leaf vertex has a leaf neighbour ⇒ buildable; no failure n ≤ 17). Unbuildable trees 4, 11, 37, 113, 351, 998 at n = 12..17. Dead end: twins alone reach only caterpillars (n ≤ 15).
* **Carry-0 (`explore/zero/REPORT.md` §2):** referee BJ (opus) no gap, wording fixes for 2.3 (case y = m/2 first; the bijection line; optional midpoint; one status word). Second referee BM (sonnet) running.
* Next: (83) finish the urem runs, rerun undecided cases; (84) BM → README entry for carry-0 with BJ's wording; (85) identify the 14-vertex tree with the 7-vertex seed and the seed itself; (86) Conjecture L: is there a proof via Theorem G-type moves other than twins? (87) exact check of leaf-removability on the exceptional family past order 22 using the divisor rule.
* Later the same unit: referee BM (sonnet) on carry-0 §2: no gap; wording fixes (derive the bijection, exclude y < m/2 explicitly, y = m/2 case, "T ≅ D(a,b)" in the reduction, R has at least one edge in 2.7). README §15 "Which vertices can carry 0" written with both referees' wording: leaf peel, corollary for D′, reduction: Proved; divisor rule: Classical as a statement (Van Bussel, not read), own proof. The first urem batch was stopped by the time limit at 28 vertices of the exceptional family; undecided cases rerunning at 400 s.
* urem final counts for this unit (runs stopped by the time limit, not restarted): random trees 2000/2000 at 20 vertices, 928/928 at 25, 149/150 at 30 (1 undecided at 60 s); exceptional family 533/535 up to 28 vertices (2 undecided; the third resolved at 400 s). All witnesses verified by `verify.py`. README sentence added.
* Reruns at 400 s: exceptional family now 534/535 (one 26-vertex case undecided). Coarse scan for a proof on that family (`urem` with RLO/RHI): expected a single short bracket length to work throughout; wrong. Length 1 never works (no α-labelling with the end on bracket 1), nor m−1, m; length 2 fails for D′(6,3,0), D′(5,4,0), D′(5,2,2), D′(6,3,1) (+leaf); length 3 fails for D′(6,3,0). No uniform construction seen yet.
* `coresize.cpp` extended to print each tree whose smallest core has ≥ 7 vertices with one placement and its core; n = 14 rerun in progress.
* `coresize14.out` rerun: the one 14-vertex tree whose smallest core has 7 vertices is D(2,2) with a bare path of 7 edges hung at its middle vertex (two forks and a long tail; placement `7-8 5-7 6-9 3-7 4-9 3-9 3-10 2-10 2-11 1-11 1-12 0-12 0-13`). Its 7-vertex seed is a placement of D(2,2) itself with the middle vertex at 0 (`4-5 2-4 3-6 0-4 1-6 0-6`); the tail is then grown by end insertions. Same shape family as Van Bussel's exceptions (two stars at a vertex plus a tail), though D(2,2) itself passes the divisor rule.

### (111) Scheduled unit 21:51 UTC: hard-tree profile; helpers on Conjecture L and literature (7 Dec)
* Budget: run 86 of 90 (the cap is a reporting line since the author's note of 7 Dec).
* `leafy/hardstat.py` (expected: the hard trees all carry a long bare tail, as the 7-seed tree does; wrong as an "all"): trees with no buildable placement are over-represented among trees whose longest bare pendant path has 4 to 6 edges (n = 15: 29/1036, 26/423, 12/170, against 113/7741 overall) but occur at every tail length from 1 up; two of the 113 at n = 15 have no pendant path of length ≥ 2 at all.
* Rerunning the single undecided exceptional-family case (26 vertices) with three seeds at 500 s (background).
* Launched (opus): literature check on the insertion catalogue, nested placements, Theorem G, coronas / leafy trees and the buildable-placement count sequence; attack on Conjecture L (canonical insertion orders, coronas, wider receiver classes) in `explore/leafy2/`.
* Next: (88) process the two helpers; referees if the Conjecture L helper proves anything; (85 done) the 7-seed tree is two forks plus a 7-edge tail; (87) exact check of leaf-removability on the exceptional family past order 22; (89) seed sizes at 15 need a different method (14! bytes is too much): cores by forward growth from candidate seeds.
* The last undecided exceptional-family case (D′(2,1,19) plus a leaf, 26 vertices) resolved at 500 s with each of three seeds: the family is 535/535 verified up to 28 vertices (`urem/last_*.out`). README updated.
* Literature helper returned (`explore/lit6/REPORT.md`): corona-by-doubling is Barrientos 2005 Thm 1 (Classical); caterpillar graft at 0 is Huang–Kotzig–Rosa 1982 for gracefulness; the gap move is in print (MathWorld; Dagal–Hugo arXiv:2105.01514) without a criterion. Not found: Lemma IC criterion, twin step, nested ⇔ 2^(m−1) statement, leafy-tree gracefulness (coronas of arbitrary trees appear open), the buildable count sequence (not in OEIS). README credit paragraph added.

### (112) Conjecture L helper: the conveyor; referees launched (7 Dec, about 22:30 UTC; counted as run 87)
* Helper (opus) report `explore/leafy2/REPORT.md`. Conjecture L not proved. Mechanism: after an insertion at a usable gap, the half-gap on the receiving side is usable again with the same length r, and the two receivers walk towards each other (Lemma C, "conveyor"). Caterpillar seed + one conveyor run reaches every leafy tree for n ≤ 15 and misses 2 of 939 at 16; two runs reach all leafy trees for n ≤ 17 (Observation). Theorem D (diameter 4: centre with b leaves and k arms carrying s_i ≥ 1 leaves, buildable with the centre at 0 when b + k ≥ 2M+1, M a largest partial sum of alternate arms). Reduction of "label 0" statement Z* to hard vertices (one leaf, ≥ 2 non-leaf neighbours). All four: Proved by the helper, awaiting referees. Dead ends kept there (twin-then-sprout fails from n = 5; guaranteed receivers alone fail at K_{1,3} ⊙ K1).
* Launched referees BN (opus) and BO (sonnet) on Lemma C, Lemma E, Theorem D, Reduction.
* Own: `explore/seeds/treecore.cpp` (per-tree: all graceful labellings, smallest core and one seed), run on the hard trees at 12 and 14 as a check, then 15 (in progress). `leafy/leafy_examples.png` drawn for the author.
* Next: (90) referees BN, BO → README; (91) seed sizes for the hard trees at 15, 16 via treecore; (92) the open step: a caterpillar seed and a bounded number of conveyor runs for every leafy tree.
* Referees BN (opus) and BO (sonnet) on the conveyor report: no gap. Wording fixes applied in the README text: Lemma C receivers at r = 1 and missing receivers after end insertions; M = 0 for k = 0; first tree outside Theorem D alone is at n = 10; base case K2 named in the reduction. README §15 "The conveyor": Lemma C, Lemma E, Theorem D, Reduction: Proved. BN also: the hypothesis of Theorem D is sharp for the construction (15,568 failing orders tried with every r); spiders with 2, 4, 6 legs of length 2 have no buildable placement with the centre at 0 (Observation, n ≤ 13).
* `seeds/treecore` check at n = 14: 29 / 7 / 1 trees with smallest core 5 / 6 / 7, as `coresize14.out` (7.6 min). Running on the 113 hard trees at n = 15 in parallel.

### (113) Three steps approved by the author: Conjecture L by skeleton, hard-tree cross-check, defect scan (7 Dec, about 23:00 UTC; run 88)
* Launched (opus): Conjecture L by skeleton (finish the star skeleton; what decides the number of conveyor runs; spider and caterpillar skeletons), `explore/leafy3/`.
* `overlap/hardcross.py` (expected, or hoped: the trees with no buildable placement lie in classical families; wrong): hard trees in some classical family / in none: 1/3, 6/5, 5/32, 9/104, 14/337 at n = 12..16. So "buildable or classical" leaves 3, 5, 32, 104, 337 trees uncovered; 2, 1, 8, 22, 85 of those are lobsters. The classical hits are symmetrical trees and spiders with ≤ 4 legs.
* `defect/defect.py` running (EXPECTED.txt written first): force a leaf onto a blocked vertex, count missing lengths, repair by label swaps.
* `defect/defect.out` (all placements, n ≤ 8): a blocked vertex always takes a leaf with exactly one length missing (trivial: top end). One label swap repairs 2, 10, 56, 328, 2022 of 2, 12, 64, 400, 2460 blocked pairs at n = 4..8; two swaps repair all but 2 at n = 7 (not run at 8). The first repairing swap involves the new leaf / w / two other vertices in near-equal shares (627 / 599 / 796 at n = 8). Dead end as a rule: the repair is cheap but not describable.
* Next: (93) process the leafy3 helper → referees; (91) seed sizes at 15 (treecore running); (94) the 337 trees at 16 that are neither buildable nor classical: are they reached with one jump (route cost says yes to 14)?
* Author asked whether symmetries hide a rule in the defect repairs. `defect/defect2.py` collects ALL one-swap repairs per blocked pair and tests eight symmetry-invariant kinds. At n = 8 (2022 repairable pairs; repairs per pair: min 1, median 2, max 13): a repair involving the new leaf exists for 1132, involving w for 1152, swapping adjacent numbers 1152, swapping tree neighbours 838, leaf forced at an end gap 646, exactly (new leaf, w) 310. No kind covers more than 57%, and the shares fall with n (80%, 64–71%, 57–60%, 56–57% at n = 5..8 for the best kinds). Still a dead end for these eight kinds; other descriptions were not tried.

### (114) Scheduled unit 22:51 UTC: seeds and jumps; state of running work (7 Dec; run 89 of 90)
* Running from earlier units (not restarted): leafy3 helper (Conjecture L by skeleton; working files up to `cv20.out`, `hard18.txt`); `seeds/treecore` on the 113 hard trees at n = 15: 37 done after about 40 min, smallest core 5 for 28 and 6 for 9, none larger so far.
* `seeds/seedjump.py` (expected: every seed is one jump from a buildable placement, since every tree to 14 costs at most one jump): true for the 5-path seed (3 of its 3 single jumps land on a buildable placement, one keeping the tree) and for the four 6-vertex seeds (3, 1, 1, 3 such jumps); FALSE for the 7-vertex two-forks seed: none of its 5 single jumps reaches a buildable placement. So the 14-vertex tree that needs it gets its cost-1 route through a different placement, where the jump is not at the seed. Seeds and jumps are two different residues, not one.
* No new subagents this unit (one helper already out; run 89 of the cap of 90, which the author made a reporting line on 7 Dec).
* Next: (93) leafy3 helper → referees; (91) finish treecore at 15; (95) with the cap reached at the next unit, ask the author whether to continue hourly units or pause until the Thursday reset.

### (115) leafy3 helper returned; referees launched (7 Dec, about 23:40 UTC; run 90 = the cap, a reporting line)
* Helper (opus) report `explore/leafy3/REPORT.md`. Ladder lemma (after feeding one receiver x times, a ladder of x+1 usable gaps with lengths r..r+x, partner moving two labels per rung); Theorem 3A (every leafy tree with a three-arm star skeleton, centre with ≥ 1 leaf, is buildable with at most two runs; explicit rules S2R, S2R′, T3); Corollary 3S (spider skeleton with two legs of length 1 and one arbitrary leg). All: Proved by the helper, awaiting referees.
* **Fails:** "two conveyor runs for every leafy tree" at n = 18 (centre with 1 leaf, four arms of 3 leaves; needs three). Runs needed, all leafy trees: n = 18: 826 / 2607 / 12 / 1 for 0 / 1 / 2 / 3; n = 19: 1309 / 5300 / 43 / 0; n = 20: 2135 / 10856 / 145 / 1. Conjecture L itself still has no failure, now to n = 20. Expected by the helper and by me: two runs to 20; wrong. The count goes 1 (n ≤ 15), 2 (16, 17), 3 (18): the same slow creep as seeds and jumps.
* No visible feature separates one run from two (skeleton type, hard vertices, diameter, branch vertices). Best fit: if every skeleton vertex of skeleton degree ≥ 3 has at least 3 own leaves, one run suffices (4226 trees, n ≤ 20).
* README updated (the "two runs" observation corrected). Launched referees BP (opus) and BQ (sonnet) on the ladder lemma, Theorem 3A, Corollary 3S.
* Next: (96) referees BP, BQ → README; (91) treecore at 15; (97) ask: is the number of runs bounded by a function of the largest skeleton degree? star skeletons k = 4: 3 runs; k = 5, 6?
* Referees BP (opus) and BQ (sonnet) on leafy3: no gap in the ladder lemma, Theorem 3A (S2R′, S2R, D + appended arm, T3) or Corollary 3S; no uncovered three-arm parameter set (β ≤ 8, arms ≤ 14). Fixes: b-half by mirror image; "when it exists"; the seed is nested hence end-built; coverage argument stated; T3: g = s3 − t3, s1 ≥ t3 + 1 (u3 the smallest arm), intervals abut at β = 2; 3S needs the two-run rules (u3 on top), the flip, and the D(1,1) exception is unnecessary; the "picture" sentence about parity is heuristic. BP wrote the T3 proof out in full. README §15 "Three arms" written: Proved.
* `seeds/treecore` at n = 15, 110 of 113 hard trees done: smallest core 5 for 86, 6 for 22, 8 for TWO trees (seeds `2-3 2-4 1-4 3-7 0-5 0-6 0-7` and `3-4 4-6 2-5 2-6 0-5 1-7 0-7`). Largest seed needed: 6 at n = 12, 13; 7 at 14; 8 at 15 (interim, 3 trees still running).
* `seeds/hard15.out` final: all 113 hard trees at n = 15: smallest core 5 for 87, 6 for 24, 8 for 2. README updated.

### (116) Scheduled unit 23:51 UTC: is the seed size visible in the tree? (7 Dec; run 91, one over the cap of 90; the author made the cap a reporting line on 7 Dec, so the task was not disabled)
* `seeds/seedfeat.py` on `hard13.out`, `hard15.out` (expected: seed size tracks a visible feature such as the number of bare vertices or the tail length; wrong): at n = 15 the trees with smallest seed 5 and those with 6 overlap on every feature tried (diameter 6..12 vs 6..11, leaves 3..7 vs 4..6, bare inner vertices 3..9 vs 3..8, longest tail 1..10 vs 2..6, branch vertices 1..4 vs 2..3). The two trees needing an 8-vertex seed are the thinnest (diameter 10, 3 and 4 leaves).
* What the seeds ARE (Observation, hard trees at n = 13, 15 and the 14-vertex case): every 5-vertex seed is a stuck placement of the path P5, every 6-vertex seed of the path P6; the 7-vertex seed is two forks; the two 8-vertex seeds are the path P8 (`3-4 4-6 2-5 2-6 0-5 1-7 0-7`) and the spider with legs 1, 1, 5 (`2-3 2-4 1-4 3-7 0-5 0-6 0-7`). So most seeds are stuck labellings of a bare path: the kernel that leaf insertions cannot produce is usually a zigzag of a path that is not one of the 2^(m−1) nested ones.
* No subagents this unit. Nothing running.
* Next: (98) stuck placements of paths: which labellings of P_k are stuck, how many, and is "tree grows from a stuck path" a describable class (a path seed plus insertions = which trees)? (97) number of runs vs number of arms for star skeletons; (99) literature search for Theorem D / 3A / ladder.

### (117) Large structured families: runs vs number of arms (8 Dec)
Author's steer: stop extending exhaustive small-n tables; look for statements for all sizes, use large samples to suggest them.
Family S beta; s^k (centre with beta leaves, k arms of s leaves), cvsearch capped (3M states, 240 s): `explore/large/fam_runs.txt`, full builds `explore/large/builds_full.txt`.
Observation (single trees, upper bounds where the cap was hit): S1;1^k one run for k = 3..14 (already Theorem D); S1;2^k runs 1,1,2,2,3,3,3 for k = 3..9;
S1;3^k 1,3,3,3,3 for k = 3..7; S2;2^k 1,1,2,2,2,2 for k = 3..8. Expectation "about k/2 for odd s" was wrong (plateau at 3).
Builds for neighbouring k share feed words (e.g. S2;2^7, S2;2^8: aaaa(a)abbabbabb | abbabb). Helpers launched: explore/arms (closed-form recipe for all k, replay + proof), explore/large2 (random leafy / thin trees at 25-50 vertices).
Next: referee whatever explore/arms states; (99) literature for Theorem D / 3A.

### (118) Band lemma and equal arms at every size (8 Dec, same unit as 117's helpers)
explore/arms: band lemma + explicit recipe for F(beta,s,k). Referees BR (opus), BS (sonnet): band lemma and odd k no gap; both found the same gap
(even k: graft moves c to label s). BR supplied an even-k recipe with c at 0 (replayed, unrefereed). README paragraph "Bands" added.
Next: referee the even-k recipe; unequal arms (explore/band2 running); band inside a band.

### (119) Scheduled unit, 8 Dec 00:51 UTC (run 93 of cap 90; author said continue past the cap and report)
In since (118): even-k band recipe with c at 0 Proved (argument referee_even_BT/PROOF_even.txt; independent checks BR, BU) -> every F(beta,s,k) buildable with c at 0; README updated.
explore/large2 (random trees 25-80 vertices, Observation on samples): big leafy builds = short caterpillar seed + one long conveyor walking the skeleton end to end (zigzag);
difficulty tracks number of inner vertices; thin trees: seeds of 11-12 vertices common at n = 30-40 (largest 8 at n = 15) -> bounded seed set looks like the wrong tool for long bare legs.
Container restart stopped helpers; resumed. Running: explore/band2 (unequal arms), literature search (diameter 4/5 attribution, transfers vs leaf-by-leaf, band lemma, Theorem D/3A), explore/walk (spine-walking conveyor as a deterministic rule, launched this unit).
Next: (a) read band2 / walk reports, referee any all-sizes statement; (b) README attribution fix after literature report; (c) thin trees: a move for long bare legs other than seeds.

### (120) 8 Dec, run 94 (cap 90; author: continue and report)
Proved since (119): unequal arms D(beta; s_1..s_k), beta >= 1, buildable with c at 0 (band2/PROOF.txt; referees BX, BY on the full text; BV, BW earlier) -> Conjecture L for star skeletons. README "Unequal arms".
Literature (lit7): diameter 4 = Zhao 1989 (README corrected); transfers are not leaf-by-leaf; band lemma / IC criterion / buildable not found in print; lead: classical transfer labellings were buildable in every case tried.
explore/walk (handed back, unrefereed): a conveyor run = two rulers (queue form of Lemma C); Theorem S (spiders of stars, odd number of nearly equal legs, banded leaf counts: one run) and Rule L (p-regular lobsters, Observation; Fails for odd spine with p >= 2); lazy walk and greedy multi-run mop-up both break on random leafy trees at n = 50-200 -> a second run must be planned.
Animations: arms/gif, band2/gif, rules/equal/gif.
Launched: (a) two-pointer walk from a band seed for lobsters / deeper leafy trees; (b) are classical diameter-5 and banana-tree labellings buildable; (c) a move that lengthens a bare leg in the middle (thin trees).
Next: referee Theorem S + ruler lemma; one-page explainer for the author.

### (121) Scheduled unit, 8 Dec 01:51 UTC (run 95 of cap 90; author: continue and report)
Film of real attempts at 25/50/100 (`explore/wallmap/trygif.py`, `try_25_50_100.gif`): two-pointer walk builds unequal arms at all three; one belt builds regular lobsters inside Rule L's condition at all three;
one belt on a random leafy lobster built at 25, 50, stuck at 85 of 100; on a random leafy tree stuck at 24/25, 45/50, 45/100 (single seed, best of all starts).
Lean (`lean/LeafInsert.lean`, no sorry, recompiled in main session): Lemma IC both directions for all sizes (`insert_iff`), end gaps, receivers, two-pointer lemma (`two_pointer`). Lengths only; no tree field.
explore/transfer (handed back): alternating-chain labellings buildable in every sample (Observation: diameter 4, 900 trees 100-305 vertices, 23066/23066 intermediate placements; diameter 5, 100 trees 40-97, reconstruction).
Pair-transfer lemma Fails (m = 7: 0-7 1-7 2-7 3-4 3-6 3-7 5-7, move 2 and 5 from 7 to 0); NEST in bands Fails at m = 9. Single removable leaf move keeps the core (short argument, unrefereed). Banana trees not reconstructed.
explore/lobster (handed back): seed holding all inner vertices + one two-pointer walk = rook walk on receiver pair. Staircase from critical gap: 12-19 of 30 at n = 30/50/100. Direction-changing walks: 30/30 at 50, 18/30 at 100 (budget misses).
Fails for one leaf per inner vertex in that model (n = 30: four hubs with 3,1,5,2 arms; no walk from any full-skeleton seed).
explore/legmove (handed back during this unit): move D = double-leaf insertion (two new points, one new leaf on each, graceful before and after). Observation: D alone builds every tree on n <= 17 from one edge (n even) or 0-2-1 (n odd); samples 30-100 mostly built (search cap misses at 100). Lemma IC2 (stretch word 0^a (1|20)* 2^b; free lengths a+1, m-b+2): Observation m <= 7 with a written argument, unrefereed. Conjecture D (every tree, D moves only) stated; it implies GTC. Raw logs all*.txt / all*_D.out not committed.
Launched this unit: two referees for IC2 (opus, sonnet); fast D finder at 100-200 vertices (opus).
Running: explore/transfer2 (chain step preserves band criterion -> diameter-4 chains buildable at all sizes?), explore/lobster2 (walk may feed its own inserted points).
Next: IC2 referee verdicts; a class of placements closed under D (the conveyor's analogue); read transfer2 / lobster2; referee Theorem S + ruler lemma + single-leaf-move lemma; one-page explainer for the author.
IC2 referees A (opus), B (sonnet): statement right, no gap; both wrote the missing steps (same steps); assembled in legmove/PROOF_IC2.txt; README §15 paragraph "Two leaves at once" (IC2 and end-gap corollary Proved; D-buildability Observation n <= 17; Conjecture D).
Theorem CH (diameter-4 alternating-chain labellings buildable, odd centre degree, explicit removal order K): transfer2/PROOF.txt; referees CH_A (opus), CH_B (sonnet) no gap -> Proved; README paragraph. lit8: two-leaf chain and one-leaf chain not found in print; one-leaf operation appears in Dagal-Hugo arXiv:2105.01514 and on MathWorld (credited to Pegg, 2026).
web/playground.html: text-free whiteboard (artifact SWBqJGtRSjfwbrNWvhTTmS). legmove/gif/two_leaf_m12.gif.
explore/dmove (handed back): Conjecture D (D only) Fails at spider S(6,13,20), n = 40 (two exhaustive searches); L + D builds it. S(a,b,b+1) D-buildable by formula (Observation to n = 1002); paths by zigzag. D-only at n = 100/200 mostly cap hits. README updated.
explore/lobster2 (handed back): walk feeding its own points builds the 4 failing lobsters; construction Z (spine, arms on hub grid, zip) conditional, breaks by n = 100-200 (25/30, 14/30, 2/30); two-stack restatement unrefereed.
Next: closed class for L + D (what does the L step do in S(6,13,20)?); one-page explainer; referee two-stack lemma, single-leaf-move lemma, Theorem S.

### (122) Scheduled unit, 8 Dec 02:51 UTC (run 96 of cap 90; author: continue and report)
Main session: EXPLAINER.md (one page for the author: problem, picture, what is Proved / observed / new / not to say).
Since (121): IC2 and end-gap corollary Proved; Theorem CH Proved; D-only Fails at S(6,13,20); lobster2 construction Z breaks by 100-200; lit8.
Launched (opus x3): dmove2 (why S(6,13,20) needs an L step; criterion and L + D recipe for 3-leg spiders); referee_short_A (two-stack lemma, single-leaf move, path zigzag); dmove3 (written argument for S(a,b,b+1) by D moves).
Next: read the three reports; a class of placements closed under L + D; even centre degree for Theorem CH; referee Theorem S.
dmove3 (handed back): Theorems A, B (attach legs b, b+1 at the top label by D moves; S(a,b,b+1) and relatives) written; referees dmove3_A (opus), dmove3_B (sonnet) no gap -> Proved; README updated. referee_short_A: two-stack lemma, single-leaf move, path zigzag: no gap (one referee each).

### (123) 8 Dec, change of plan agreed with the author (same run 96)
Aim at the conjecture itself: find the induction hypothesis (a class C of placements every tree meets and that leaf re-insertion preserves). CLAUDE.md bullet added.
Launched (opus x3): atlas2 (all LD-buildable placements to m ~ 11-12; what is always available; query tool); tourney (candidate (peeling rule, class) pairs, killed by first counterexample; fixed insertion orders); deep1 (machine description of D, reachability, induction via two-stack state).
Still running: dmove2 (S(6,13,20)).
Next: read the four reports; pick at most one survivor for a long single-thread attempt; Lean for the induction step if one survives.

### (124) Scheduled unit, 8 Dec 03:51 UTC (run 97 of cap 90; author: continue and report)
dmove2 (handed back): all 4,490 three-leg spiders 5 <= n <= 55 searched to exhaustion for D-only builds; 138 Fail (first n = 40; 26 at n = 55), all with shortest leg 4..9 and gaps >= 6, >= 5.
Two legs within 3: explicit D-only labellings (differences 0 and 2 new here), replay to n ~ 1,000, argument unrefereed; difference 4 always built to n = 55, no formula.
L steps needed in L + D builds of the failures grow with n (5 spiders near n = 55: none found with <= 8). No bounded-L recipe; four candidate recipes broke. Spider line parked.
lean/TwoLeaf.lean (handed back, recompiled in main session, no sorry, core only): two_leaf_iff, two_leaf_iff', distinct_iff_patterns (three forbidden edge patterns), free_left, free_right, a decide example
where neither single insertion works. Not in Lean: word form 0^a(1|20)*2^b, end-gap corollary, tree field.
Outside post: MathOverflow search refused (site blocks the crawler); a mirror of its gen-AI policy says AI-generated mathematics is deleted. Agreed with the author: post nothing until an induction
hypothesis survives or a family not in Gallian's survey is proved; notes/mathoverflow_draft.md marked on hold.
No new helpers launched: atlas2, tourney, deep1 still running.
Next: read atlas2 / tourney / deep1; pick at most one survivor for a long single-thread attempt; Lean for the induction step if one survives; GTC statement in Lean.

### (125) Scheduled unit, 8 Dec 04:51 UTC (run 98 of cap 90; author: continue and report)
Read since (124): deep1 (comb gaps = machine for D; hypothesis R(T,v) "v is an L-receiver in some LD-buildable placement", Observation n <= 10; one induction case argued, two break),
atlas2 (full LD closure to m = 13; every vertex / pair / leaf servable in some placement, n <= 14; label 0 fails at n = 6), tourney (about 45 candidates; every online game lost by n <= 9;
DEEP LD, BFSF LD, ONESIDE survive n <= 15; pure-D rules fail by n = 14; search at n = 100 built 3-5 of 16).
Author asked for a stronger searcher. explore/search2/ldsearch.cpp: all L moves in O(m) per state (count + sum of crossing lengths), about 1e6 states/s; D by the IC2 word test;
16/16 random trees at n = 50 in under 6 s total (ordering: fewest open vertices that are not receivers). n = 100: reaches m = 93 of 99, strands the last leaves; six orderings,
dead-end weights, wide D in the endgame and an order-repair variant (ordsearch.cpp) did not fix it (0-2 of 12 non-spiders in 5 s). EXPECTED.txt: S1 right, S2 right, S3 wrong at 100, S4 untested.
Exact mode (all seeds both ways, all D gap pairs, no node limit): "every tree is LD-buildable from an edge" FAILS. S(5,20,26), n = 52, has no build; also S(6,14,33), S(6,15,32), S(5,16,33), S(6,15,33).
The other 133 of the 138 D-only failures (n <= 55) are built; their chains replay from the definitions. Checks: brute-force count of reachable final placements agrees on 36 trees (n = 8-10);
referee_ld_spiders (opus, own program, exact keys, second naive generator, not told the expected verdict): S(5,20,26) and S(5,16,33) not buildable, S(6,13,20) buildable, same 36 counts.
Mathlib installed here; lean/GTCStatement.lean (statement only). Environment "graceful" created (Lean 4.37 + Mathlib setup script). figures/ (TikZ -> PNG) for the author's README explainer.
Subagents this unit: referee_ld_spiders (opus) as above.
Next: why S(5,20,26) fails (what do the five have in common; is there a third move that builds them: three leaves, or a leaf plus a re-hang); smallest LD failure among all trees (exact mode on
lobsters / H-trees / random trees at n = 18-40); the pair hypothesis is now known false at n = 52 at the latest, so the induction hunt needs a wider class of moves; author's README explainer figures.

### (126) 8 Dec about 05:22 UTC: PAUSED by the author (usage limit reached)
Scheduled task trig_01JzhhVVrsuFRinAZnMs7DZW disabled. Two helpers launched after (125) were stopped within minutes, before producing results:
smallest_ld (smallest tree with no L+D build: all trees n >= 18, hard families to 50) and thirdmove (why the five spiders fail; which wider move builds them). Their briefs are the "Next" list.
Also since (125): README on the branch opens with the author's plain-language introduction and four figures (figures/make_readme_figs.py); large-tree animation not made.
Runs used stay at 98. Do not resume, re-enable the task or launch helpers until the author says so.

### (127) 17 Dec 2026: RESUMED by the author
Author: no cryptography concern applies (pure combinatorics); budget as in the Budget section (soft 80% / 85% / hard 90% of the weekly limit, run cap 100 as proxy, count restarted at 0);
direction left to this notebook's judgment: "what has the best chance at making a meaningful contribution en route to solving the GTC".
Decision: (1) relaunch the two stopped helpers (smallest tree with no L+D build; why the five spiders fail and which wider move builds them) - cheap and decisive for whether the insertion idea survives;
(2) then choose between a wider move set with a closed class, and a new graceful family in the field's own currency, on what they return.
Scheduled task re-enabled. Container state survived the pause (Mathlib install, search2 binaries).
Author, 17 Dec (later): inline links everywhere (CLAUDE.md updated). Meter: author will send a screenshot when reminded; ask at about run 30 and run 60. INTUITION.md wording: later.
Author's two suggestions for the next units: (a) look at the pattern of which brackets cross which (the crossing structure of a placement) for anything that separates buildable from non-buildable;
(b) "a graph of graphs": the graph whose points are trees (or placements) and whose links are moves, coloured by what is needed to reach each (2 kinds of move, 3 kinds, ...), and look for emergent structure.
Author relayed (from another session, unverified) public write-ups of AI-assisted mathematics worth reading for method: a zeta lower-bound write-up with "how it arrived" notes, Knuth's note "Claude's Cycles".

### (128) 2026-12-17 21:55 UTC, run 1 of 100: graph of graphs, first coarse pass (author's suggestion b, with a)
Level of a graceful placement = least k such that it is built from one edge by steps inserting at most k leaves each (src/attack2/explore/gog/levels.py; all graceful placements m <= 9 edges, all leaf subsets).
Counts at m = 9 (23,576 placements): level 1: 2,148; level 2: 14,108; level 3: 3,548; level 4: 538; level 5: 16; no level (stuck): 3,218. First level 3 at m = 6, first stuck at m = 7 (24 placements, listed in analyse.out).
Observation (n <= 10): every tree has a level-1 placement (one leaf at a time suffices). Expected E3 second half wrong.
Crossings (two brackets cross = intervals overlap without nesting): mean rises with level (m = 9: 5.0, 6.8, 7.7, 8.0, 9.4; stuck 7.6) but ranges overlap.
Observation (m <= 9): least crossing count at level 1, 2, 3, 4 is 0, 1, 3, 4 (level 5: 9; stuck: 4). In particular every placement with no crossing pair has level 1. Candidate lemma: "level k needs at least f(k) crossings".
Expectations: E1 wrong (level 2 dominates, 14% stuck at m = 9), E2 right (m = 7), E4 right on average only.
Helper returned: method reading (notes/method_reading.md). Lessons taken: failure ledger as do-not-repeat list; briefs carry a forecast and a control case; ask helpers for the sharpest obstruction; when search stalls at size, go back and read small solutions.
Helpers smallest_ld and thirdmove still running.
Next: (i) prove or kill "no crossing => level 1" and the level/crossing bound; (ii) m = 10, 11 in C++ and the same levels for the five failing spiders' neighbourhood; (iii) what the 24 stuck placements at m = 7 share (all contain 0-7 with 0-6,2-7 or 1-7,0-5).
Papers read 17 Dec (author supplied three PDFs; helper report in notes/papers_read_1.md, unrefereed reading): Hrnčiar-Haviar transfer (Lemma 3: re-hang a branch from u to v, labels fixed, when 2f(u1)=f(u)+f(v), or two branches when f(u1)+f(u2)=f(u)+f(v)) is the candidate third move; Van Bussel's paper is "0-centred and 0-ubiquitously graceful trees" (not the relaxed-labelling paper): Conjecture 6 (every tree outside an explicit diameter-4-based class is graceful with 0 at any prescribed vertex) is a stated stronger-than-graceful hypothesis; his closed-configuration question is close to our run-based growth.
Next (top): test L + D + transfer on the five failing spiders (pass the transfer to helper thirdmove if still running); test Van Bussel's Conjecture 6 against the atlas zero-label data.
Papers read 17 Dec, second batch (Anick 2016, Cattell 2007, Van Bussel 2002, Broersma-Hoede 1999; helper report notes/papers_read_2.md, unrefereed reading). Taken: (1) Anick searched all trees to 16 edges: no non-0-ubiquitous tree outside Van Bussel's class (supports his Conjecture 6 to 16 edges); (2) Broersma-Hoede Lemma 4 type 2: cut an edge, complement one side, reattach (lengths kept) = a second label-preserving move; (3) Cattell: any label at any vertex of a path, with listed exceptions; (4) Van Bussel 2002 Claim 4: "0 at any vertex" is inductive once repeated labels are allowed.
Next (top, after the transfer test): (a) are the stuck placements of gog (m <= 9) one transfer/reflection away from a leaf-buildable one? (b) tournament entry: "for every v a graceful labelling with f(v)=0, outside Van Bussel's class" as induction hypothesis with L moves at the end; where exactly does adding a leaf break it? Papers still wanted: Shan-Zhong 2026 (two families of spiders), Panpa et al. 2025 (spiders with at most five legs).
Papers read 17 Dec, batch 4 (Luiz-Campos-Richter 2020, Chung-Hwang 1981, Koh-Rogers-Tan 1979; notes/papers_read_4.md, unrefereed reading): 0-rotatability is open even for caterpillars (their Conjecture 2); proved closures: Delta product, contree lift. No tool in these papers adds a leaf at an interior label with 0 pinned.
Tournament entry "pinned-L" (helper's suggestion; gog/pinned.py, all trees n <= 10): for T, x able to carry 0, leaf u != x, some placement with 0 at x survives deleting u. **Fails**, smallest: path on 5 vertices, 0 at the centre, u an end. Failures 1, 1, 8, 11, 31, 51 of 13, 33, 93, 256, 721, 2025 triples at m = 4..9 (about 2.5% at m = 9; not dying out). Expected E5 wrong.
Pictures for the author: notes/img/stuck7.png (the 24 unbuildable placements at m = 7), notes/img/easy7.png (24 level-1 placements).
Author's physics idea (17 Dec): brackets as weights; does balance / clustering predict buildability? Coarse pass gog/physics.py (m = 7, 8): tilt = distance of the centre of mass of bracket midpoints from the middle. Mean tilt falls with level: 0.48, 0.38, 0.34, 0.32 for levels 1-4 and 0.26 for stuck (m = 8); max tilt of a stuck placement 0.75 against 1.75 at level 1; stuck have the lowest max degree (2.93 vs 4.09). Ranges overlap: a tendency, not a separator. E6 right on balance, wrong on spread (stuck are less spread).
Reading: the star is the heaviest-leaning placement and every slide moves weight toward the middle; buildable-by-leaves placements keep a lean (a hub near an end), stuck ones are balanced and path-like. Next: is "total tilt" monotone along L moves (a potential)? A force-layout picture of the slide graph coloured by level.
Papers read 17 Dec, batch 3 (Kotulova-Haviar survey 2020; Shan-Zhong arXiv 2605.14295; Panpa-Imnang-Wasuanankul 2025; notes/papers_read_3.md, helper re-built the constructions by script): Panpa Thm 3.2 gives a centre-0 labelling of every three-leg spider (via Huang-Kotzig-Rosa 1982 + Rosa + Cattell), tested by the helper on our five failing spiders and all three-leg spiders n <= 30. Their step = BLOCK INSERTION: at a cut that every bracket crosses, open n labels, drop in a graceful path, connect by a bracket of length n. L is the case n = 1. Candidate third move no. 1 now: block insertion at an all-crossing cut (many-label clean cut, README 9).
Attribution to fix in README 13: all three- and four-leg spiders graceful is Huang-Kotzig-Rosa 1982; our spider-with-hubs theorems must be checked against Shan-Zhong Thm 4/5 and Panpa before any novelty word. Hrnciar-Monoszova still not obtained (the Acta PDF is the Kotulova-Haviar survey).
Next (top): implement block insertion in ldsearch as move B; test L + D + B on the five spiders, then on random trees n = 50, 100.
Meter reading (author's screenshot, 17 Dec about 22:30 UTC, day 1 of 7): 5% of the weekly limit, 9% of the Fable allowance, after 1 scheduled run plus a long interactive session with about 8 Opus helpers. Well under the 80% soft ceiling. Next reminder at about run 30.
Islands of the slide graph (gog/islands.py; m = edges): 1, 1, 1, 1, 5, 11, 55, 171 for m = 2..9. Largest island holds the star and 148/164, 696/752, 3622/4020, 22082/23576 labellings. Island sizes come in equal pairs (mirror). No isolated labelling for m <= 9.
Stuck labellings: all 24 at m = 7 are in the main island; 20 of 306 (m = 8) and 110 of 3218 (m = 9) are off it; they have MORE slides than average (4.26 vs 3.60 at m = 9). So "cannot be built by leaves" is not "cannot be reached by slides": the stuck ones sit deep in the tangle.
LIVE FEED (author asked to watch runs as they happen, 17 Dec): page web/live.html, artifact https://claude.ai/artifact/RtBuSdoCysAd9DDT64HUwF, database collection "feed". In EVERY run, post an entry at each meaningful step with ArtifactData (action set, collection "feed", doc_id "e<ms>", data {ms: <date +%s%3N>, run: "<date, run n>", kind: start|step|result|dead|done, text: one plain sentence}). Post before starting a computation and when its result is read, not only at the end. No names or private details in entries.
All findings and computations are already kept in one place: this LOG (chronological), README.md (statements and status), src/attack2/explore/*/REPORT.md (each unit's detail), web/ideas.html (the map).
PROGRESS RELAY (author approved 17 Dec; budget: aim under $10/month, hard limit $20/month): Railway project "progress-relay" (private), service "relay" (one Bun file, tools/relay/index.ts, no stored data). Long searches pipe their output through `python3 tools/relay/relay_tail.py "<run name>"`; the author watches a private page. The address and the two tokens are NOT in the repo: they are Railway service variables (WRITE_TOKEN, VIEW_TOKEN) and in ~/.relay/env in the container; if the container was recycled, re-create ~/.relay/env from the Railway variables (list-variables) with RELAY_URL=https://<service domain>. Post counters and tree names only. Use it for any computation expected to run longer than about a minute.

### (129) 2026-12-17 22:55 UTC, run 2 of 100: non-crossing lemma; block insertion handed to a helper; live relay
Lemma NC (gog/NONCROSSING.md): no two brackets cross => label 0 or m is a leaf on the longest bracket and deleting it keeps the class; so non-crossing placements are exactly those built by end insertions (level 1). Two referees (opus, sonnet), each with its own program m <= 9: no gap in Lemma NC and NC1 -> **Proved**, README (Slides section list). NC2 (count 2^(m-1), caterpillars): gaps found in my first write-up; completed from their remarks; stays Observation m <= 9 until re-read.
Helper blockmove (opus) running: Move B (block insertion at an all-crossing gap) on the five spiders, closure with L, D for m <= 9, random trees at 50/100, exact rule when not every bracket crosses.
Helpers smallest_ld and thirdmove from earlier today: no hand-back yet.
Infrastructure: relay page now draws the current tree and a progress bar from JSON lines; gog/levels.py emits them with LIVE=1.
Next: (i) blockmove report -> own check -> README 15; (ii) second reading of NC2; (iii) stuck placements one slide / one transfer from buildable?; (iv) Van Bussel Conjecture 6 vs our zero-label atlas data; (v) update web/ideas.html each run.

### (130) 0 on any vertex, against our own placements (17 Dec, between runs)
`src/attack2/explore/gog/zero_ubiq.py` (output `zero_ubiq.out`), from all graceful placements with m <= 9 edges.
* Trees with a vertex that cannot carry 0, n=6..10: 1,1,3,3,4. Matches Van Bussel 2004 Table 2 (Classical; our count is an independent re-derivation). Each such tree misses exactly one vertex orbit.
* Observation (n <= 10): restricted to placements of build level <= 2, the counts are 1,1,3,3,6 -- unchanged to n=9, two extra trees at n=10.
* Observation (n <= 10): restricted to level 1 (one leaf at a time), 2,6,11,26,60 trees miss an orbit (2,6,14,42,119 orbits). So "0 anywhere" is not kept by one-leaf building alone; with two-leaf steps it nearly is.
Next: name the two extra n=10 trees; check whether the missing orbit is always the far end of the pendant path.

### (131) Block insertion (Move B): helper report collected and re-checked (17 Dec)
Report: `src/attack2/explore/blockmove/REPORT.md` (one helper, not refereed).
* Observation (the 5 trees): each of S(5,20,26), S(6,14,33), S(6,15,32), S(5,16,33), S(6,15,33) is built by L and D moves plus ONE block insertion whose block is the long leg. Chains in `blockmove/chains/`, replayed here.
* Observation (m <= 8, b <= 4 by the helper; m <= 6, b <= 3 re-checked independently with `blockmove/owncheck.py`, 102,006 cases, 0 mismatches): inserting a graceful block of b vertices at gap g with one connector of length l is graceful exactly when the lengths not crossing g are {b,2b,..,kb} and l=(k+1)b. b=1 is Lemma IC. A derivation is in REPORT.md section 5; not refereed, so not Proved.
* B reaches 6/24, 54/306, 442/3218, 2998/31252 of the stuck placements at m=7..10 (share falling).
* Dead end: on random general trees at n=100, L+D+B (path blocks) builds 0/15, same as L+D; only spiders improve (5/5 against 2/5). B alone is not the third move for general trees.
Next: referee the rule's derivation, then Lean; compare with thirdmove (transfer) on general trees at n=100.

### (132) Smallest tree with no L+D build: helper report collected (17 Dec)
Report: `src/attack2/explore/smallest_ld/REPORT.md` (one helper, not refereed; stopped early on request).
* Observation (all trees n = 18, 19, 20; 1,264,887 trees): every tree has an L+D build. With the earlier n <= 17, every tree on n <= 20 vertices is built.
* Observation: all 11,067 four-leg spiders with 18 <= n <= 50 and all 39,974 H-trees with 18 <= n <= 35 are built.
* No tree below 52 vertices without an L+D build was found; S(5,20,26) stays the smallest KNOWN failure. Not settled: 1,165 sampled trees on 30..50 vertices are undecided (fast search timed out; none exhausted).
Next (low priority): exact search on the undecided lists in increasing n, starting with caterpillar-plus-leg at n=30.

### (133) Third move candidates on the five spiders: helper report collected (17 Dec)
Report: `src/attack2/explore/thirdmove/REPORT.md` (one helper, not refereed; stopped early on request).
* Observation (the 5 trees): L+D plus ONE move P builds each of the five. P = insert two labels, hang a new vertex on an old vertex and a new leaf on the new vertex (a pendant 2-path). D and P together are "insert two labels, add any two new vertices". Builds in `thirdmove/min_LDP_five.out`, replayed here with `replay.py`.
* Observation (same 5): L+D plus at most one transfer also builds each. Three-leaf move T: 1 and 2 for the first two, rest not run. Subdivision E: Fails on S(5,16,33) (exhaustive, 662,417 states). Seeds of 3..7 vertices: no build for any of the five.
* Why they fail: all 1,399 proper sub-shapes of S(5,20,26) are L+D-reachable; the 36 placements one vertex short can only grow a leg that is already full (22) or no tip (14). Failures are isolated holes, not monotone in leg lengths.
* Not tested: P or transfer on general trees at n=50/100. Literature not searched for P.
Next: L+D+P on random general trees at n=50 and 100 (the test B failed, entry 131); exact rule for P; literature check.

### (134) Pendant pair: rule, rescue counts, and "0 anywhere but one orbit" (17 Dec)
E1 expected P to rescue most stuck placements: WRONG (25%, 22%, 18% at m=7,8,9; same order as block insertion).
E2 expected LDP to recover the two extra n=10 trees: HALF (one of two).
* Rule for P = Lemma IC2 (a),(b) + one line (addendum (c') in `legmove/PROOF_IC2.txt`); brute force `gog/pcheck.py` m <= 7, 0 mismatches.
* `gog/ldp.py 10` (output `gog/ldp.out`): placements LD-buildable 162/164, 698/752, 3308/4020, 16256/23576, 84896/155632 at m=6..10; with P 164, 716, 3458, 17412, 93066.
* Candidate induction hypothesis H (Observation, all trees n <= 11): with L+D-buildable placements only, every tree misses at most ONE vertex orbit for label 0. Exception trees n=6..11: 1,1,3,3,6,7 (LDP 1,1,3,3,5,6; all graceful 1,1,3,3,4,5 = Van Bussel Table 2).
Next: name the exception trees and the missed orbit; try to write the induction step for H (add a leaf at v: which 0-positions of T+leaf come from which of T); push ldp to m=11,12 in C++ to see whether "at most one orbit" holds.

### (135) 0 on any vertex with buildable placements, to n = 13 (17 Dec)
Correction: the all-labellings side was already done on 7 Dec to n <= 15 (`src/attack2/explore/zero/REPORT.md`); I overwrote its `zero.cpp` by mistake and restored it. New program: `zero/zero_ld.cpp`, output `zero/zero_ld_12.out` (21 s).
Observation (all trees n <= 13): trees with a vertex orbit that cannot carry 0, n = 6..13:
  all graceful 1,1,3,3,4,5,9,9 (Classical, Van Bussel) | L+D-buildable 1,1,3,3,6,7,13,14 | L+D+P-buildable 1,1,3,3,5,6,10,10.
  No tree misses more than one orbit in any column.
Observation (n = 10..13): the single extra L+D+P tree at each size is D'(4,3,L), L = 0,1,2,3 (two stars with 4 and 3 leaves joined through a centre, path of L edges at the centre); the missed vertex is the end of the path. D(4,3) passes Van Bussel's divisor rule (its centre carries 0 in some labelling) but in no buildable one.
Extra L+D-only trees include the paths P12 and P13 (P repairs them).
Next (step 3): why D(4,3)? List its labellings with 0 at the centre and see which move is missing; then the induction step by hand.

### (136) Run 3, 17 Dec 23:55 UTC: four moves lose nothing for "0 on v" (n <= 13); leaf-peel holds for buildable
No helpers launched this run (three collected earlier today, entries 131-133). Prior work index: `notes/INDEX.md` (`src/make_index.py`).
* D(4,3) (n=10) has exactly one labelling (and its mirror) with 0 on the middle vertex: brackets (6,7),(6,8),(3,6),(5,9),(4,9),(0,6),(2,9),(1,9),(0,9). No one or two leaves and no pendant pair can be removed keeping it graceful; three leaves can (`zero/step3.py`, `step3.out`).
* Move T = insert three leaves at once (no rule written yet; here it is "delete three leaves, close gaps, still graceful").
* **Observation (all trees n <= 13, `TMOVE=1 ./zero_ld 12`, `zero/zero_ldpt_12.out`):** with L, D, P, T the set of vertex orbits that carry 0 in a buildable placement equals the set for all graceful placements, for every tree. Exception trees 1,1,3,3,4,5,9,9 = Van Bussel's D' only.
* **Observation (m <= 9, each of LD, LDP, LDPT):** if a buildable placement has 0 on a leaf, deleting that leaf gives a buildable placement (4226/4226, 4396/4396, 4702/4702). The converse direction is an end insertion (an L move), so it is immediate.
Candidate induction hypothesis H4: "every tree T and vertex v outside D' has an LDPT-buildable placement with 0 on v".
Next: (i) write the exact rule for T (three-point stretch word, like IC2) and referee it with the P addendum; (ii) for H4, leaves are handled by leaf-peel; attack internal vertices: for v internal with 0, which move was last? tabulate the last move by (deg v, tree) at n <= 11; (iii) n = 14 run of zero_ld with TMOVE (needs ~73M placements; check memory first); (iv) literature check on P and T as moves.

### (137) Between runs, 17 Dec: k-point rule; last-move table; n = 14, 15 run started
* k-point insertion rule written as Addendum 2 to `legmove/PROOF_IC2.txt` (not refereed); `zero/kcheck.py` k=3, m <= 6, 0 mismatches.
* `zero/lastmove.py 10` (`lastmove.out`): smallest last move needed to put 0 on v with an LDPT-buildable placement, all trees n <= 11.
  - v a leaf, or v with a leaf neighbour: one leaf always suffices (as it must: leaf-peel / end insertion).
  - v "deep" (internal, no leaf neighbour): one leaf suffices for 1,6,17,53,144,400 orbits at n=6..11; the others (1 at n=5; 2 at n=7; 3 at n=9; 2 at n=10; 3 at n=11) need 2, 2P or 3. Those inspected (n <= 10) are all centres of two-star trees D(a,b): D(1,1)=P5, D(3,1), D(4,2), D(5,1), D(6,1), D(4,3).  Observation (n <= 10); n = 11 list being printed.
* Induction skeleton for H4: leaf v <- leaf-peel; v with leaf neighbour u <- H4(T-u, v) + end insertion (immediate); deep v <- one-leaf insertion away from v (Observation) except D(a,b) centres, which have their own divisor rule (zero/REPORT.md section 2).
* Running: `TMOVE=1 ./zero_ld 14 LIVE` -> `zero/zero_ldpt_14.out` (relay run "0 on any vertex, four moves: to 15 vertices").
Next: read zero_ldpt_14.out; for deep v, find WHICH leaf u and which gap work (is there a rule: e.g. u at maximal distance from v?); referee Addenda 1-2.

### (138) Between runs, 18 Dec: n = 14 passed; tournament of leaf-choice rules; hereditary test
* `zero/zero_ldpt_14.out`: Observation (all 3,159 trees, n = 14): LDPT-buildable exception trees = 14 = all-graceful count. The n = 15 part died (container restart); rerun owed.
* n = 11 deep vertices needing more than one leaf: middles of D(5,3), D(6,2), D(4,4). With n <= 10: all 11 such cases are two-star middles (Observation, n <= 11).
* Tournament (`zero/tourney.py 10`, `tourney.out`), 621 deep (T,v) pairs with a working leaf, n <= 11. All Fail:
  farthest leaf (n=7), nearest leaf (n=7), leaf on lowest-degree neighbour (n=7), leaf in smallest branch (n=7), every leaf type (n=7),
  leaf on highest-degree neighbour (n=9; 5 failures in all), leaf in a largest branch (n=10; 3 failures in all). First counterexamples in tourney.out.
* Hereditary test (`zero/hered.py 10`, `hered.out`): "if v carries 0 in T-u then u can be added last with 0 on v" Fails, smallest P5 with v the centre; but it holds for 1185 of 1209 deep triples at n = 11 (and 391/406 at n = 10). Also fails for a few leaf / leaf-neighbour triples (32 and 5 at n = 11), which is consistent: those v are served by a different leaf.
* Helper (opus) reading Koh-Rogers-Tan 1980, Burzio-Ferrarese 1998 and a Springer LNM chapter supplied by the author -> `notes/papers_read_5.md` (pending).
Next: describe the 24 BAD deep triples at n = 11 (is T or T-u always a two-star / D' tree?); rerun n = 15; then a hand proof attempt on the smallest non-trivial deep case.

### (139) 18 Dec: papers batch 5 and literature leads
* `notes/papers_read_5.md` (opus helper, unrefereed reading): Koh-Tan-Rogers, "Interlaced trees: a class of graceful trees", LNM 748 (1979) 65-78, Thm 8 = our block insertion B restricted to interlaced (alpha) labellings at the interlacing gap, base keeps label; small blocks give special cases of L, D, P, T at that gap (helper's derivation). Koh-Rogers-Tan 1980 and Burzio-Ferrarese 1998 are blow-up constructions, not insertions. Cahit 1987 "every tree is cordial": induction removes two leaves on one vertex or a pendant 2-path (D-type / P-type removals).
* `notes/lit_18dec.md`: Liu arXiv:2612.24069 (leaf extensions, prescribed zero, N >= 10^1500 n); Dumas (almost all trees 0-rotatable, Lean). Must be read before any novelty claim about "0 on v" statements.
Attribution to fix in README when next edited: B at an all-crossing gap for alpha-labellings is Classical (Koh-Tan-Rogers 1979, Thm 8), alongside Jin et al. 1993 and Panpa et al. 2025.

### (140) 18 Dec: the bad (T, v, u) triples for deep v, n <= 10
`zero/bad10.txt` (26 triples, tree written as nested brackets rooted at v, leaf u starred; from `zero/hered.py 9`).
Observation (n <= 10): in 24 of 26, v has degree 2 (the other two: degree 3, n = 9 and 10). In 21 of 26 the leaf u hangs on a neighbour of v that carries only leaves.
So "any leaf can be added last" fails almost only when v is a degree-2 vertex between two parts; "deg v >= 3 => any leaf works" Fails (smallest n = 9: `(((()()))(())((*)))`).
Helpers out (opus): Liu arXiv:2612.24069 -> notes/papers_read_6_liu.md; Dumas + one more PDF -> notes/papers_read_7.md.
Running: n = 15 rerun -> zero/zero_ldpt_15.out.

### (141) 18 Dec: papers batch 6-7 (helpers' readings, unrefereed)
* `notes/papers_read_6_liu.md`: Liu arXiv:2612.24069. Large-slack only (smallest hypotheses ~1680n leaves per site); no shifting-insert step; our stretched-lengths rule is a special case of its Prop 2.1 (helper's reading). Lemma 3.1: a single new vertex at a nonzero parent P must take label P/2 from an unused label. Cites an unverified preprint, Younso, "Every sufficiently large tree is graceful" (not seen by us; treat as an unverified claim).
* `notes/papers_read_7.md`: Dumas, "Almost all trees are graceful" (preprint, 9 Dec 2026; AI-developed arguments by the author's statement; Lean claimed; not checked). Lemma 6.1 = our P-move rule in final coordinates, many pendant 2-paths at once. Lemma 3.1 = leaf / degree-2-with-leaf reductions (L move + reflection). Finishing with 2-paths, not single leaves. Third PDF = Alfalayleh-Brankovic-Giggins-Islam survey (c. 2004); nothing new for us.
* Idea from the Dumas reading: test a "P last" version of the key sentence (a pendant pair has two free lengths, a leaf only one).
Next: (i) "P last" and "D last" versions of the deep-vertex test, split by deg v = 2 vs >= 3; (ii) read zero_ldpt_15.out; (iii) attribution pass in README (P rule: also Dumas Lemma 6.1 as a preprint; B: Koh-Tan-Rogers 1979).

### (142) 18 Dec: which last moves a deep vertex allows, bridges vs the rest
`zero/lastmove2.py 10` -> `zero/lastmove2.out` (all LDPT-buildable placements, n <= 11; last move never removes v). Deep (T,v) pairs: 530 bridges (deg v = 2), 102 with deg v >= 3.
* Observation (n <= 11): deg v >= 3 and deep => one leaf elsewhere can be added last (102 of 102). Every failure of the key sentence is a bridge.
* Observation (n <= 11): for every deep pair, "one leaf last or two leaves last" works, except two at n = 10: the middles of D(6,1) (needs P or three leaves) and D(4,3) (needs three leaves). Two leaves last alone works for 630 of 632; the nine odd-n two-star middles that fail one-leaf-last all allow two-leaves-last.
* "P last whenever T has a pendant pair away from v" Fails, smallest n = 7 (path P7, v the second-from-centre and centre orbits): it works for 520 of the 562 pairs that have one, n <= 11. So P last is not the uniform move; D last is closer.
* Predicted before running: P would cover the bridge failures. Wrong: D covers the odd ones, nothing short of T covers D(4,3).
Running: n = 12 -> `zero/lastmove2_12.out`. Helper (opus) reading Younso (hexagon:2612.01789v4) and Letzter-Pokrovskiy-Williams (arXiv:2511.11331) -> `notes/papers_read_8.md`.
Next: hand proof attempt for "deep, deg >= 3 => one leaf last" on the smallest case (n = 7); README attribution pass.
* (142, continued) n = 12 (`zero/lastmove2_12.out`): all 1,078 deep pairs (884 bridges, 194 with deg >= 3) allow one leaf last. So through n <= 12 the only deep pairs needing more than one leaf are the 11 two-star middles at n <= 11; deg >= 3: 296 of 296.
* `notes/hand7.md` + `notes/figs/hand7_build.png`: the 7-vertex spider S(2,2,2), 0 on the centre: four labellings, one allows a leaf last; built from the star by three L moves.

### (143) 18 Dec: papers batch 8 (helper's reading, unrefereed)
`notes/papers_read_8.md`: Younso, "Every sufficiently large tree is graceful" (hexagon:2612.01789v4, rev 1.5, 13 Dec 2026; by its own statement AI-developed, "No human verification or end-to-end formal proof is claimed", p. 79). Claim: some n0, non-effective. Compactness over four cases; builds on Dumas sec. 7. Helper checked the explicit gadgets by script (p. 6 join, B.3, E.1, F table: correct) but could not check the probabilistic core (Lemma 4, A.1, D.3, I, O, P); text has dangling cross-references (e.g. "Appendix D.2, sec. 3" absent). Side statements worth knowing: Lemma 5 (finitely many non-graceful trees per skeleton), Thm 11 (any vertex at 0 with span <= 2^312 s), Lemma 7 (many leaves at once). Nothing on adding a leaf with 0 fixed, nothing on Van Bussel's exceptions.
Letzter-Pokrovskiy-Williams arXiv:2511.11331 (refereed): every large tree has >= (1-eps)n distinct differences.

### (144) 18 Dec: mining the working labellings (deep vertices, n <= 11); meter reading
Meter (author's screenshot, day 1 of 7): 8% of the weekly limit used. Author: "you're absolutely fine on usage".
`zero/mine.py 10` -> `zero/mine.out`. For each deep (T,v) with a one-leaf-last placement, does SOME such placement have the shape? deg >= 3 pairs: 1, 2, 8, 23, 68 at n = 7..11. All Fail as universal statements:
* whole build by one-leaf moves only: Fails, n = 9 (S(2,2,2,2) centre, and one more); 53 of 68 at n = 11. So the hypothesis cannot be "L-only".
* neighbours of 0 are the largest labels: Fails, n = 7 (S(2,2,2)); 54 of 68 at n = 11.
* last leaf has length <= 2: Fails, n = 9; 66 of 68 at n = 11.   * last leaf hangs on a neighbour of 0: Fails, n = 9; 65 of 68.
* last leaf's label is above its parent's: Fails, n = 7; but 68 of 68 at n = 11.   * last leaf has length 1: Fails, n = 7.
Predicted: "neighbours of 0 largest" would hold. Wrong.
`zero/buildgif.py` -> `notes/figs/build_leaf_by_leaf.gif` (four random one-leaf builds with 0 fixed, 0 ending deep with >= 3 neighbours; n = 7, 10, 13, 13).
Next: 8-vertex hand argument; look at the two n = 9 pairs with no L-only build (what replaces the leaf steps).

### (145) 18 Dec: 8-vertex hand cases; the two n = 9 trees with no leaves-only build
`zero/hand8.py` -> `zero/hand8.out`; write-up `notes/hand8.md`. Labellings with 0 on the deep vertex / leaf-last / leaves-only: S(3,2,2) 14/9/1; cherry+2+2 3/2/1; n=9 (3-leg, cherry, 2-leg) 39/13/0; S(2,2,2,2) 7/6/0.
The "long brackets start at 0" hunch from hand7 did not survive n = 8. Surviving picture: the last leaf has a short bracket (length k means k-1 brackets miss its gap); k = 1 is the interlaced/alpha gap (Classical setting, Koh-Tan-Rogers), k = 2 one short of it. "k <= 2" Fails at n = 9 as a universal.
Next: test "near-all-crossing gap" at scale (random trees 30-100, deep v with deg >= 3): needs a solver that fixes 0 on v and asks for a gap missed by <= 1 (then <= 2, 3) brackets.

### (146) 18 Dec: leaf-last with 0 on a deep vertex, random trees 20-100 (first layer only)
`explore/leaflast/leaflast.py` (CP-SAT), `EXPECTED.txt`, `free.out`, `short.out`. Statement: T has a graceful labelling with 0 on a chosen deep v, deg v >= 3, in which some leaf passes the Lemma IC removal test (remainder NOT required to be buildable). Random Pruefer trees, v random among deep vertices of degree >= 3.
* any leaf length: n = 20: 4/4, 30: 3/3, 50: 6/6, 100: 4 found + 2 timeouts (120 s) of 6. 150, 200 not run (solver limit).
* leaf length <= 2, exactly 1, <= 3 (8 trees each, same trees): n = 20, 30, 50: 24/24 each size, no infeasible, no timeout. Observation (sampled): 24 random trees.
* Length 1 means every other bracket crosses the leaf's label: an interlaced-type labelling with 0 on v. So on random trees the short-leaf version is no harder than the free one; the small failures (n = 7 spider, n = 9) are special trees, not the trend.
Prediction check: n <= 30 found, k <= 3 "nearly always" when not asked (wrong: free runs gave k up to 85; right once asked), solver limit near 100 (right).
Next: add the second layer (remainder buildable / same property holds again one leaf down: a peeling chain), and aim at the special trees: which trees have NO length-1 last leaf with 0 on a deep v (exhaustive n <= 12 list, compare with trees lacking alpha-labellings).

### (147) 18 Dec: how short can the last leaf be? exhaustive n <= 11
`zero/short1.py 10` -> `zero/short1.out`. Deep (T,v) pairs; "first layer" = some labelling with 0 on v has a leaf of length <= K passing Lemma IC; "second" = and the remainder is LDPT-buildable.
deg >= 3 (pairs 1, 2, 8, 23, 68 at n = 7..11):  K=1: 0, 0, 0, 2, 18 (second layer 17 at n = 11);  K=2: 1, 2, 7, 23, 66;  K=3: 1, 2, 8, 23, 68 (both layers).
bridges at n = 11 (335 pairs, 332 with any leaf last): K=1 228, K=2 324, K=3 331 (second layer).
* Observation (n <= 11): deep, deg >= 3 => a leaf of length <= 3 can be added last with buildable remainder (102 of 102). "length <= 2" Fails at n = 9; "length 1" Fails at n = 7 and is rare for small trees (17 of 68 at n = 11), although it held on all 24 random trees at n = 20-50 (entry 146): small trees are the hard ones.
* Not explained by interlaced labellings alone: of the 68 pairs at n = 11, T has an alpha-labelling in 57 and one with 0 on v in 36, but only 18 have a length-1 last leaf.
Running: n = 12 -> `zero/short1_12.out`. Helper (opus): builds with 0 fixed on v for random trees n = 20-100 -> `explore/zerobuild/REPORT.md`.

### (148) 18 Dec 00:52 UTC: scheduled unit (run 4 of 100)
Fired while the main session was mid-work with the author; this unit is entries (142)-(147). Meter 8% (author's screenshot).
State of long jobs: `zero/short1.py 11` (n = 12) running. The n = 15 four-move rerun (`zero_ldpt_15.out`) is no longer running and did not finish: no n = 15 result. Do not restart it as is; it needs output flushing and a true total first.
Helpers: opus, papers batch 8 (done, entry 143); opus, builds with 0 fixed on v at n = 20-100 (running, `explore/zerobuild/`).
Next: (i) read short1_12.out and the zerobuild report; (ii) if "last leaf of length <= 3" survives n = 12, try to prove it for deep v with deg >= 3, starting from what a gap missed by <= 2 brackets forces; (iii) bridges: statement with two leaves last; (iv) README attribution pass (Koh-Tan-Rogers for B; Dumas Lemma 6.1 for P) and the LDPT n <= 14 Observation.

### (149) 18 Dec: short last leaf at n = 12; relay heartbeat; scheduled task off
* `zero/short1_12.out`: n = 12, with buildable remainder. deg >= 3 (194 pairs): length 1: 74, <= 2: 190, <= 3: 194. Bridges (884 pairs): 626, 872, 884.
  Observation (all trees n <= 12): every deep (T,v) that allows a leaf last allows one of length <= 3 with LDPT-buildable remainder, except one bridge at n = 11 (331 of 332). For deg >= 3: 296 of 296.
* The n = 15 four-move rerun died in a container restart (~00:49 UTC) with nothing written; marked "stranded" on the relay page.
* `tools/relay/watch.py`: heartbeat poster (job name, alive or stopped, last output line, time since last write) so the author's page is not a black box.
* Scheduled task trig_01JzhhVVrsuFRinAZnMs7DZW disabled at the author's word ("you can stop the scheduled run if it no longer serves us"). Runs used: 4.

### (150) 18 Dec: "last leaf of length <= 3" thrown at structured families (first layer, 0 on the centre / root)
`leaflast/famk.py 40` -> `leaflast/famk.out` (CP-SAT; "no" = proved infeasible, "?" = 40 s timeout). Smallest K with a last leaf of length <= K:
* spiders, j legs of 2: j = 3,4,5: 2;  j = 6, 8: 3 (K = 2 infeasible);  j = 10, 12: 4 found, K = 3 undecided;  j = 15, 20: 6 found, smaller undecided.
* spiders, legs of 3: j = 3,4,6: 2; j = 8, 12: 3 found (2 undecided).  legs of 5: j = 3,5: 2; j = 8: 3 found.
* centre with j forked branches: j = 3,4: 2; j = 6: 3 (2 infeasible); j = 8: 4 found (3 undecided).
* complete binary trees, root (a bridge): height 2 none at all (it is the two-star D(2,2)); heights 3, 4, 5: K = 1.
So: "length <= 2" Fails (smallest found: spider with 6 legs of 2, n = 13; exhaustive data says first failure is at n = 9). "length <= 3" is an Observation for n <= 12 only and probably Fails on wide spiders (10 legs of 2, n = 21): being settled by `leaflast/one.py` (900 s).
Hand argument (mine, not refereed): for the spider with j legs of 2 and 0 on the centre, K = 1 is impossible for every j >= 2: the leaf must sit at label j with its parent at j+1, the other leaves fill 1..j-1 and the other inner vertices j+2..2j, and the leaf brackets would need a permutation whose displacements t-s take each value 1..j-1 once, but displacements of a permutation sum to 0.
Looks like the same phenomenon as the dog-ears bound (README Theorem 23.1): wide spiders with short legs need long reaches. The right statement is then not a constant but "short relative to the tree", or a constant for trees of bounded degree at v. Gap-shape probe `zero/gapshape.py`: "the brackets missing the gap all touch 0" Fails at n = 9.
Next: settle K = 3 at 10 legs; measure min K against deg v on random trees with a high-degree deep v; restate the rule.
* (150, settled) `leaflast/one.out`: spider with 10 legs of 2, 0 on the centre, K = 3: infeasible (CP-SAT proof, 89 s); 4 works. **"A last leaf of length <= 3 always exists for deep v with deg >= 3" Fails; smallest known counterexample: the spider with 10 legs of 2 (n = 21).** Holds for all trees n <= 12 (entry 149). One solver's infeasibility proof, not independently re-checked.

### (151) 18 Dec: "a whole branch last" (0 on v, delete one component of T - v, close gaps, remainder LDPT-buildable)
`zero/branchlast.py 9` -> `zero/branchlast.out`; n = 11 summary in `zero/branchlast_11.out`. All (T,v) with deg v >= 2 that carry 0 at all.
* Observation (all trees n <= 11): a branch can be added last for every such (T,v) except two: v = centre of [star with 2 leaves + two 2-legs] (n = 8) and [star with 4 leaves + two 2-legs] (n = 10). Counts at n = 11: deep deg 2: 335/335; deep deg >= 3: 68/68; leaf-neighbour deg 2: 286/286; deg >= 3: 433/433.
* Bridges: 530 of 530 at n <= 11, INCLUDING the 11 two-star middles where no single leaf can come last. For a bridge the remainder is the other half with v as a leaf at 0 (the leaf-peel setting).
* Both exceptions have a leaf last (entry 142). So "leaf last or branch last" has no counterexample at n <= 11 among vertices of degree >= 2 that carry 0.
* The branch can be put on consecutive labels (a true block) in most but not all cases (deep deg >= 3 at n = 11: 61 of 68).
Predicted: branch-last would work for most deg >= 3 and be irrelevant for bridges. Wrong way round: it is the missing bridge statement.
Next: wide spiders (branch last with the general k-point rule, CP-SAT); the family of the two exceptions at n = 12, 14; write the skeleton H5: leaf v -> leaf-peel; deg v >= 2 -> a branch last, or a leaf last.

### (152) 18 Dec: branch-last at scale; H5 as one closed class survives n <= 11
* `leaflast/branchk.py 60` -> `leaflast/branchk.out` (first layer, CP-SAT). Branch last: yes for spiders with 3, 6, 10 legs of 2 (15, 20, 30 undecided at 60 s), 4, 8, 12 legs of 3, centres with 3-12 forked branches, 10 of 10 random trees n = 20, 30. No (proved infeasible for every branch): star with 2, 4, 6, 8 leaves + two 2-legs (n = 8, 10, 12, 14); yes with 3, 5, 10 leaves.
* **H5.** `zero/h5.py 10` -> `zero/h5.out`. Class G: placements with 0 at the left got from one bracket by (leaf) adding a leaf away from the 0 vertex [Lemma IC], (branch) inserting a whole branch at the 0 vertex when it then has >= 2 neighbours, (peel) hanging a new leaf at label 0 on the old top vertex after a left-right flip [the leaf-peel step]. The remainder must again be in G: no reference to the old L, D, P, T class.
  Observation (all trees n <= 11): every (T,v) that carries 0 in any graceful labelling carries 0 in a placement of G. n = 11: leaves 715/715, two neighbours 621/621, three or more 501/501. So through n = 11, G misses exactly Van Bussel's exceptions.
  Without the leaf step (branch + peel only): 1834 of 1837 at n = 11. Without the branch step (leaf + peel): 1493 of 1837.
* Helpers running (opus): zerobuild (builds with 0 fixed, n = 20-100); reusable lemmas from Dumas / Younso / Liu -> notes/reusable_lemmas.md.
Running: n = 12 -> `zero/h5_12.out`.
Next: the branch-insertion rule in closed form (what the k-point rule says when the new points are one branch hung on label 0); hand proof for bridges; Lean statement of G.

### (153) 18 Dec: H5 at n = 12; live search view
* `zero/h5_12.out`: n = 12, class G (leaf / branch at 0 / peel): leaves 1837/1837, two neighbours 1603/1603, three or more 1317/1317. Observation now reads: all trees n <= 12, every (T,v) that carries 0 carries it in G (4,757 pairs at n = 12; the helper's independent exhaustive LDPT count at n = 12 is also 4,757 built). Branch + peel alone: 4,747; leaf + peel alone: 3,781.
* `explore/zerolive/zb_live.cpp`: copy of the helper's searcher `zerobuild/zb.cpp` with a LIVE hook (current partial build as edges, 4 times a second, to the relay). Running on the 27 random 75-vertex trees left undecided at 20 s (`zerolive/inst75.txt`), now 300 s each -> `zerolive/rerun75.out`.
* Relay page: hide-finished toggle (default on); replay script kept (`tools/relay/replay_chain.py`) but switched off at the author's request for real-time only.

### (154) 18 Dec: branch step restricted to consecutive labels; H5 searcher handed out
* `zero/h5c.py 10` -> `zero/h5c.out`: class G with the branch step restricted to branches on consecutive labels (block insertion). Fails as a universal, smallest n = 7 (middle of the two-star with 3 and 1 leaves), but misses only 12 of 1837 pairs at n = 11 (7 with 0 on a leaf, 4 with two neighbours, 1 with three or more). Most missed trees are two-star-like.
* `leaflast/branchk.out` complete: random trees n = 50, 5 trees: 3 yes (via the big branch), 2 undecided at 60 s per branch.
* Live rerun of the 27 undecided 75-vertex trees (300 s each): first two built at 20 s and 33 s (`zerolive/rerun75_part1.out`); remaining 25 running -> `rerun75_part2.out`.
* Helper (opus) launched: searcher for H5 builds (leaf / branch at 0 / peel) with a live view, validation against h5.py for n <= 10, then random trees n = 20-100 and families -> `explore/h5search/REPORT.md`.

### (155) Bridge by hand: interlaced half + solid block (18 Dec)
Construction (hand-checked, unrefereed; likely a special case of the Koh-Tan-Rogers block constructions): bridge v between
halves A (p vertices, root a) and B (q vertices, root b).  Take a labelling of A+v on 0..p with v a leaf at 0 in which one gap
(g labels to its left) is crossed by every bracket.  Push the labels right of the gap up by q: lengths 1..p become q+1..q+p.
Label B gracefully on the q freed labels with b at block position q-g: the block gives 1..q-1 and the bracket 0-b has length q.
Needs g <= q and B able to carry label q-g (or g-1, by flipping) at b.
Expected before running: most bridges, failing on two-star middles.  Actual (`zero/bridge.py`, `bridge.out`): of the bridges
that carry 0, it reaches 3/3 (n=5), 5/5, 15/16, 32/35, 90/96, 219/238 (n=10).  First miss: two-star 3+1 middle (n=7), as
expected; other misses include paths-with-forks on one side.  Depth logger for live searches added (`tools/relay/depthlog.py`).
Next: second construction for the misses (interleaved branch); read `zerolive/depth75.csv` when the 22-tree run ends.

### (156) Reusable pieces from the Dumas / Younso / Liu preprints (helper, 18 Dec)
Report: `notes/reusable_lemmas.md`, scripts `explore/reuse/`.  Eight elementary statements checked exhaustively, no mismatch.
Parity rule (from Younso p. 53; I re-derived it: sum over brackets of (a+b) = sum of deg*label, and total = m(m+1)/2):
labels on even-degree vertices sum to an even number in every graceful labelling of any tree.  Same idea as Rosa's parity
condition.  Corollary: a tree's only even-degree vertex carries even labels only.  Hand proof mine, unrefereed.
Consistent-labelling iff (Younso App. J p. 60; Liu arXiv:2612.24069 s1.1): Observation 600/600 (n<=8, k<=2); leaves needed at u
is 0 or 1 for every rooted tree n<=12 (helper's count, not rechecked by me).  Dumas Lemma 6.1 is more general than move P.
Fails: converse of Dumas's reduction, smallest D'(2,1,2), n=8.  Helper's numbers otherwise not independently rechecked.

### (157) Second bridge construction: doubling (18 Dec)
The only labelling of the 7-vertex two-star (3+1) with 0 on the middle is 0-6, 0-4, 4-2, 6-1, 6-3, 6-5: a path 3-0-2-1 with
labels doubled, plus a leaf on each odd label hung from the top.  Doubling shape = every odd label is a leaf (even lengths come
from a smaller graceful tree doubled, odd lengths from the leaves).  Expected: covers the two-star-like misses.  Actual
(`zero/bridge3.py`, `bridge3.out`): every block-construction miss at n=7 (1 of 1) and n=9 (6 of 6) has a 0-on-v labelling of
doubling shape; none of the misses at n=8 (3) or n=10 (12) does (best: all but one odd label on a leaf, for 2 of 3 and 7 of 12).
So block + doubling reaches every 0-carrying bridge at odd n <= 9; even n needs a third idea (doubling then one more step?).
Picture: `notes/figs/doubling.png`.  Doubling with leaves is surely classical; not looked up yet.

### (158) Parity rule in Lean (helper, checked by me, 18 Dec)
`lean/Parity.lean`: `parity_rule` -- any edge list on labels <= m whose lengths are a rearrangement of 1..m has an even sum of
labels over even-degree labels 0..m.  No sorry; axioms propext, Classical.choice, Quot.sound.  I re-ran the build and read the
statement.  Source of the identity: Younso preprint p. 53; same idea as Rosa's parity condition.
Runs database: `tools/runsdb.py` (47,691 attempts).  Patterns list: `notes/patterns.md`.

### (159) Even-sized bridges: doubling plus one leaf (18 Dec)
Expected: every block-construction miss at n=8,10 is "doubling shape + one leaf added last".  Actual (`zero/bridge4.py`,
`bridge4.out`, using the small-tree table `tools/smalldb.py`): 11 of 15.  The 4 not covered: three where one half is a single
leaf (so v has a leaf neighbour; not deep bridges), and the two-star 6+1 middle at n=10 (which has exactly one labelling with
0 on v).  So for deep bridges, n <= 10: block, doubling, or doubling + one leaf covers all but that one two-star.
Live rerun of the 27 undecided 75-vertex trees at 300 s: 23 built, 2 undecided (both 0 on a leaf), 2 running.
Depth log (18 trees): 70+ of 75 placed within 3 s on 14 of 18; <3% of frames under 30 placed; but one recorded search
(r75_9_bridge) does fall back to ~20.  Gif: `notes/figs/search_75_vertices.gif`.
Next: the two leaf cases in peeled form (`zerolive/peel75.txt`); what is special about two-star 6+1.

### (160) Peel beats time: the two undecided leaf cases (18 Dec)
Expected: peeled form builds.  Actual (`zerolive/peel75.out`): r75_18_leaf and r75_19_leaf, both undecided after 300 s with 0
on the leaf, build in 4 s and 15 s once the leaf is removed and 0 is held on its neighbour (74 vertices, one or two leaves at
a time).  A build of T-leaf with 0 on the neighbour gives T with 0 on the leaf (hang the leaf with the top label, flip).
Note this final labelling is graceful with 0 on the leaf but its last step is the peel, not a leaf move.

### (161) Attribution for doubling (relayed by the author from a chat session, 18 Dec; page numbers not re-read by me)
One leaf per vertex with labels doubled ("spiking"): Broersma-Hoede, Ars Combin. 51 (1999) 183-192, proof of Thm 3 p. 185 and
p. 189; a special case of Koh-Rogers-Tan, Discrete Math. 31 (1980) 279-292, Thm 2 (specialisation worked out by the chat
session, not stated in the paper), who credit the identical-copies result to Stanton-Zarnke 1973 (unread).
Not covered by anything read: leaves placed freely on the odd labels (our 7-vertex example hangs all three from the top
vertex), so the general "every odd label is a leaf" shape of (157) is not yet attributed; novelty not claimed.
Live rerun final: of 27, 24 built directly, 2 by peel, 1 undecided (r75_20_bridge).

### (162) Free doubling as a statement; block construction at 75 vertices (18 Dec)
Free doubling lemma (arithmetic, hand-checked, unrefereed): H graceful on 0..k, labels doubled; hang a leaf on each odd label
2i+1 from an even label 2j.  Graceful iff the k odd lengths |2i+1-2j| are 1,3,..,2k-1 once each; the condition does not involve
H.  Number of hanging patterns for k=1..9: 2, 4, 12, 40, 168, 784, 4272, 25504, 171168 (`doubling/hang.py`).  Leaf-count
profiles over the even points that occur: 2/2, 4/6, 12/20, 35/70, 122/252, 415/924, 1514/3432 -- about half, no simple rule
found (`doubling/profiles.py`).  Limit: needs at least half the vertices to be leaves, so it is for leafy trees only.
Block construction by CP-SAT (`doubling/blockbridge.py`): r75_20_bridge, undecided after 300 s of move search, gets a verified
graceful labelling with 0 on the bridge in 2 s (block = the 66-vertex half, gap g=5; the other order is infeasible).  This is
a labelling of block shape, not a move-by-move build.  All 75- and 100-vertex bridge instances running.

### (163) Two uploads read: Dagal-Hugo arXiv:2105.01514 and Gallian's survey, 27th ed. (2024) (18 Dec)
Dagal-Hugo: restates the q! count of gracefully labelled graphs in adjacency-matrix form (one 1 per diagonal = our one
bracket per length) and adds a vertex by inserting a diagonal; nothing about keeping the graph a tree.  No use to us.
Gallian 2024 (searched as text, 712 pp.):
 * Parity rule attribution: Rosa's parity condition; Knuth (TAOCP 4B, ref [1769]) "in any graceful labeling of a graph with
   edges = 1 or 2 mod 4, the number of vertices with odd degree and odd label is odd" (p. 6 of the survey text).  Our
   even-degree form is the same identity; credit Rosa / Knuth.
 * TO READ: D. J. Anick, "Counting graceful labelings of trees: a theoretical and empirical study", Discrete Appl. Math. 198
   (2016) 65-81.  Survey p. 10: "k-ubiquitously graceful (k-rotatable)"; "gives two new families of trees that are not
   k-ubiquitously graceful"; enumerates all n! placements; trees with few labellings.  Directly on our 0-on-every-vertex
   question and on Van Bussel's exceptions.
 * Wang-Yang-Hsu-Cheng, Appl. Anal. Discrete Math. 9 (2015) 1-12: generalise Stanton-Zarnke / Koh-Rogers-Tan joins; relevant
   to the block construction's attribution.
 * Sethuraman et al. question (survey p. 10): if G is a graceful tree and v a leaf, is G-v graceful?  (Equivalent to GTC.)
 * Fang 2010: all trees <= 35 vertices graceful.  No entries for the 2026 preprints (edition predates them).

### (164) Anick 2016 read (uploaded by the author); the 6+1 two-star is a tripling (18 Dec)
D. J. Anick, Discrete Appl. Math. 198 (2016) 65-81 (read as extracted text, sections 1-2 and 5).
 * Our parity rule and its corollary are his Lemma 2 and Theorem 3 (p. 69-70): status Classical, credit Anick 2016 (and
   Rosa / Knuth for the parity idea).  `lean/Parity.lean` is a machine check of a classical lemma.
 * He tabulated, for every rooted tree with n <= 16 edges and every k, the number of labellings with k on the root, and
   reports no non-0-ubiquitous trees beyond Van Bussel's family D'.  So "0 on every vertex except Van Bussel's" is checked
   through 17 vertices by him (ours: 12 vertices).  Classical computation; cite, do not re-run.
 * Theorem 1 (p. 68): exact criterion, by divisors of n, for when the middle of a two-star C(m-1,0,n-m-1) can carry 0;
   Lemma 1(e): with the middle at the top label and one centre at 0, the other centre's label k divides n and the proper
   multiples of k hang on it.
 * Theorem 2: a vertex of degree d > n/2 cannot carry labels n-d+1..d-1.
Consequence for (159): the one labelling of the 6+1 two-star with 0 on the middle is 0-9, 0-6, 6-3 plus leaves 1,2,4,5,7,8
on 9: the path 3-0-2-1 with labels tripled, non-multiples of 3 hung from the top.  So "doubling" generalises to "dilate by
d and hang leaves on the non-multiples, lengths = the non-multiples of d" (d=2 at n=7, d=3 at n=10); cf. Broersma-Hoede
p. 190 generalised spiking.  With that, block / dilation / dilation + one leaf cover every deep bridge that carries 0, n <= 10.

### (165) Block construction at scale; why it fails; corrected coverage at small sizes (18 Dec)
CORRECTION to (159)/(164): "covers every deep bridge n <= 10 except one two-star" was wrong.  `bridge.out` printed only the
first 12 misses per size and I read the list as complete.  Recomputed from the small-tree table (`zero/bridge5.py`,
`bridge5.out`), deep bridges (two neighbours, neither a leaf) that carry 0, covered by block / dilation / dilation + leaf:
n=7 7/7, n=8 15/15, n=9 48/48, n=10 120/123, n=11 327/335, n=12 864/884.  Block alone: 6, 13, 43, 107, 308, 812.
The uncovered ones mostly have a half that is a vertex with two 2-legs, or stars on both sides.
At scale (`doubling/blockbridge_all.out`, CP-SAT, 60 s per order): 75 vertices, block-shape labelling with 0 on the bridge
found for 18 of 20 random bridges, proved impossible in that shape for 2; 100 vertices: see tally below.  It works with the
large half as the block; with the small half as block it is impossible because the gap position g (the size of v's colour
class in the other half + v) exceeds the block size.
Why the failures fail (3 of 3 checked against the table, 5 of 5 successes checked the other way): the small half + v has no
interlaced labelling with v a leaf at 0.  So: block works iff small side is interlaced at v and the big side can carry
label g-1 at its root.

### (166) Searcher speed-up taken from the "Repository process efficiency" session (18 Dec)
Commit 7135dbe (their branch claude/youthful-keller-1aenwz) cherry-picked: two-leaf move check by a sweep, O(m) per first gap.
Checked by me on 4 trees of inst75.txt (LD, seed 11): identical position counts (403910, 415754, 411426, 407625), wall time
22-29 s -> 6.5-8.2 s.  Not yet carried to zerobuild/zb.cpp or h5search/h5s.cpp (helpers still running).

### (167) Helper report: builds with 0 pinned (zerobuild/REPORT.md, 18 Dec; helper's numbers, spot checks noted)
FAILS: "whenever v can carry 0, some L/D/P/T build keeps 0 on v throughout".  Smallest counterexamples are centres of 3-leg
spiders: L+D: S(14,6,1), S(15,5,1) (n=22); L+D+P: S(16,6,1) (n=24); L+D+P+T: S(17,7,1) (n=26; also S(20,5,3), S(20,6,3),
S(21,4,4), S(21,7,1)).  Helper: exact backtracking confirms each centre carries 0; an independent brute force agrees at
n=22, 24; the n=26 verdict rests on the helper's searcher alone.  Among all 710 three-leg spiders n <= 30: 98 fail under
L+D, 19 under L+D+P, 5 under L+D+P+T; failing spiders have one leg about two-thirds of n.
Observation (all trees n <= 13, every vertex orbit, 12,486 pairs at n=13): no failure.
Random trees, L+D, 0 pinned: 80/80 at n=20, 30, 50; 78/80 at n=75; 21/80 at n=100 (36/80 with P, T; rest undecided).
L only: 35 of 80 at n=20, proved impossible for 45; nothing built at n >= 50.  57,104 builds replayed by a separate checker.
This kills the pinned-0 form of the induction for spiders; H5's branch and peel steps are not covered by this failure.
Running: does a whole leg go on last for these spiders (`leaflast/spider3.py`).

### (168) Branch step on the failing spiders, first layer (18 Dec)
`leaflast/spider3.py`: for all eight spiders of (167), every leg (short, middle, long) can be the last branch inserted at 0
with the remainder graceful after closing up.  First layer only: the remainder (a path with 0 at an interior vertex) is not
required to be in G here.  Since the 1-leg case is itself a single-leaf last step and the pinned-0 build still fails, a
first-layer yes is weak evidence; the real test is the full three-step search on these spiders (H5 helper).

### (169) Three-step certificates for the spiders where pinned-0 builds fail (18 Dec)
Expected: unsure (first-layer evidence was weak).  Actual (`leaflast/spider3g.py`, `spider3g.out`): all eight spiders of (167)
have a full certificate: zigzag path on the shortest leg + centre (peel steps only), then the middle leg inserted whole at 0,
then the longest leg inserted whole at 0, graceful after each stage.  Found by CP-SAT in <= 1 s each, first leg order tried;
each of the three layers re-verified by a separate script (8 of 8).  So the centres of S(14,6,1), S(15,5,1), S(16,6,1),
S(17,7,1), S(20,5,3), S(20,6,3), S(21,4,4), S(21,7,1) are in class G, where L/D/P/T with 0 pinned fails.
Shape seen: every certificate is "legs in increasing order of length".

### (170) Seed variance; racing tool (from the "Repository process efficiency" session, 18 Dec)
Their finding: the same tree with the same moves builds in 0.02 s or is undecided at 40 s depending on the random seed.
`tools/race.py` (their commit e063d0a, cherry-picked) runs K seeds per tree and takes the first to finish.  Their run, in
`zerolive/race75_LD_k4.out`: all 27 trees of inst75.txt built with L+D, 0 pinned, 61 s in total (I read the file: 27 built).
CORRECTION to (160) and patterns 4, 14: r75_18_leaf, r75_19_leaf and r75_20_bridge are not hard trees; they build directly
in 2-14 s with another seed.  "Peel beats time" and "block settles the last bridge" are true as stated but the direct search
also succeeds, so they are not evidence that 0-on-a-leaf is harder.  A single-seed "undecided" says little about the tree.

### (171) Helper report: three-step (H5) searcher (h5search/REPORT.md, 18 Dec; helper's numbers)
Independent forward check of (153): in complete mode the searcher builds exactly the 0-carrying pairs for all trees n <= 12
(4,757 at n=12) and proves "no build" exactly for Van Bussel's non-carrying pairs.  150 builds replayed by a checker, 0 fail.
Random trees: n=20 60/60; n=30 59/60 (one undecided); n=50 2/22 at 30 s; n=75 0/15; n=100 0/6.  No "no build" verdict at
any size.  Families: spiders with 6-20 legs of 2 4/4; star + 2a leaves + two 2-legs a=1..6 6/6; caterpillars 16/20;
complete binary trees n=7, 15, 31 built, 63 and 127 undecided.
Step usage in 150 builds: 2,071 leaf, 571 peel, 264 branch; branches 2-10 vertices, 174 spread over the labels, 90 on
consecutive labels; with branches capped at 3 vertices 3 of 12 random 30-vertex pairs are exhausted without a build, so the
general k-point branch rule is needed, not the block rule.  Consecutive-label losses n=7..12: 1, 1, 3, 7, 12, 28.
Always legal: peel; a leaf hung on the 0 vertex at the top label.  Fraction of all graceful placements in G: 1.0 (n<=6),
0.95, 0.88, 0.79, 0.70, 0.60 at n=7..11.
Searcher gives out between 30 and 50 vertices; single seed, no sweep speed-up, branch size capped at 8-20 -- all three
are now known to matter ((166), (170)), so the large-size "undecided" counts say little.

### (172) Three-leg spiders, centre at 0: the three-step certificate in increasing leg order (leaflast/spider3all.out, 18 Dec)
Observation, all 710 three-leg spiders with n <= 30: the centre carries 0 in a placement built as zigzag on the shortest
leg, then the middle leg inserted whole, then the longest leg inserted whole (CP-SAT finds each layer; `spider3all.py`).
710 of 710 in that order; no spider needed another order; none failed.  Includes the eight spiders where the pinned-0
L/D/P/T build Fails (167).  Expected before reading: all 710 (462 seen at the last check).  A hand rule for the two
inserts is not written yet.

### (173) Seed race on the three-step searcher; spiders with more legs, one leg at a time; "every leaf carries 0" (18 Dec)
* `h5search/out/race50_k4.out`: three-step searcher, 4 seeds racing, 30 s, first 20 trees of `inst/r50.txt`: 3 built, 17
  undecided.  Seed racing does not rescue it (unlike the plain L/D searcher, (170)); its hot path is the general branch
  generator, to which the sweep of (166) does not apply.  Thread left here.
* `leaflast/spiderk.py` (one joint CP-SAT model, legs inserted whole in increasing order, zigzag on the shortest):
  Observation, every spider with 4 legs n <= 14 (71), 5 legs n <= 14 (60), 6 legs n <= 13 (30), 7 legs n <= 12 (12): all yes.
  At 40 vertices the joint model times out (3 yes, 5 undecided of 8, 60 s).
* `leaflast/spiderseq.py` (greedy: the placement so far is kept fixed up to opening gaps; only the new leg's labels are
  searched): 12 of 12 random spiders at 40 vertices (six 4-leg, six 6-leg), each on the first try, 1-7 s.  At 100 vertices
  the shorter legs go in but the solver times out on the longest leg (legs 55, 34, 49; 30 s x 3 seeds): undecided.
* Hand note: inserting the new leg as ONE solid block at the common gap of an interlaced placement works only if the new
  leg is at least about twice the gap position (the 0-edge must land on the high side of the block's own gap), i.e. legs
  roughly doubling.  The solver's inserts are spread, not blocks.
* "Every leaf can carry 0": **Fails**, n = 7 (small.db: leaf-rooted pairs carrying 0 are 19 of 20 at 6 edges, then
  47/48, 112/115, 283/286, 715/719, 1837/1842).  Suggested as a test by the efficiency session.

### (174) Greedy leg inserts can dead-end (leaflast/spiderseq_100.out, 18 Dec)
* 100 vertices, greedy: 4 spiders finished before the run was stopped at its time limit, all undecided (solver timeout at
  legs 55, 34, 49 of three 5-leg spiders and at leg 14 of a 12-leg spider); the slowdown tracks the size of the placement
  already built, not only the new leg.
* Twenty legs of 2 (41 vertices): yes, first try.  Legs of 6: 3, 4, 5 legs yes first try; 6 legs yes on the third seed;
  8 legs: on each of three seeds the greedy build reached a placement into which the next leg of 6 provably cannot be
  inserted (CP-SAT infeasible).  So "any insert will do" **Fails** (first seen: 8 legs of 6, 49 vertices; smallest case not
  sought); the rule must choose its inserts.  Whether SOME chain of inserts exists for 8 legs of 6 is undecided (joint
  model `spiderk.py` timed out at 200 s for 6 legs of 6 and 100 s for 8).

### (175) Literature check on spiders; helper report on the leg-insert rule; equal legs (18 Dec)
* Gallian's survey (current text, #DS6 2026 edition, searched as text): Bahls-Lake-Wertheim (legs differing by at most one);
  Panpa-Poomsa-ard (at most four legs longer than one); Panpa-Imnang-Wasuanankul (five legs); Rhys (six legs, marked new):
  "every spider with at most six legs is graceful".  Nothing found there for general spiders with seven or more legs.
  None of these is stated with the centre at 0.  (Survey statements, papers themselves not read.)
* Helper (`leaflast/legrule/REPORT.md`, helper's numbers): no rule covering all spiders.  Lemma 1 (hand argument,
  unrefereed; brute-force agreement 13,587 cases): a leg of L goes in as one block at gap j iff the non-crossing old
  lengths are exactly {L, 2L, .., qL}, (q+1)L lies in [j+1, j+L], and P_L has a graceful labelling with an end at relative
  label (q+1)L-j-1.  One-block-only builds: 83 of 102 three-leg spiders n <= 16; **Fails** at (2,2,3).  Zigzag block chain
  ("ZB"): explicit, covers legs that roughly double (built at n = 88..193).  Two-block zigzag walks, cut-zigzag, spiral:
  all **Fail** at small cases (path (2,5); (1,3); P_3).  Solver inserts for long legs are spread over almost every gap
  (a leg of 25 into 15 labels used 18 runs); allowing at most 2 new labels per old gap still succeeds 10 of 12 at n = 40.
* Equal legs, partial backtracking (`spiderbt.py`, 4 seeds per level; `spiderbt_equal.out`): builds found for legs of 3
  x 4,5,8,10; of 4 x 4..6; of 5 x 4,5; of 6 x 4..6; of 7 x 4..6; not found (dead ends, not decided) for the rest up to 10
  legs.  Joint model (`spiderk.py`, exact): chains exist for 3x6, 3x7, 3x9 and 4x7, where the partial search failed.
  So dead ends are common but, where decided, a chain exists.  8 legs of 6 remains undecided.

### (176) Stuck against extendable placements, legs of 3, exhaustive (leaflast/stuck.py, chain3.py; 18 Dec)
* Paper identity for one insert (hand, elementary): if t_g new labels go into gap g of a placement with m brackets and
  x_g = number of old brackets crossing gap g, then  (sum of the new leg's lengths) - L(L+1)/2 = sum_g t_g (m - x_g).
  Each new label "costs" the number of old brackets that do NOT cross its gap; the block insert is the cost-0 case.
  Necessary only.
* Observation, legs of 3, every placement reachable leg by leg from the zigzag: 1, 3, 7, 17, 28, 62, 203, 943, 5999
  placements with 1..9 legs.  Stuck ones (no further leg of 3 fits): 0, 0, 0, 1 of 17, 10 of 28.  So the family of
  buildable placements grows; dead ends are a minority at these sizes but real from 4 legs on.
* No single simple feature separates stuck from extendable at 5 legs: least cost over gaps, number of cost <= 1 gaps,
  smallest label next to 0, number of legs starting in the lower half all overlap (`stuck_L3.out`).
* One full chain to 9 legs is printed in `chain3_L3.out`; in it the first leg stays outermost ([top, 1, top-1]) and each
  new leg lands in the middle, pushing the older legs outward (cf. pattern 15).

### (177) How the six-leg spider result is proved; equal legs settled leg by leg (18 Dec)
* Read: K. Rhys, "Every spider with at most six legs is graceful", preprint, 18 Sep 2026, doi:10.5281/zenodo.22837484
  (not peer reviewed; text extracted locally).  Not leg by leg.  Tools: Rosa (any vertex of P_n at 0 in an
  alpha-labelling except the centre of P_5), Cattell (an end of P_n takes every label in a graceful labelling; in an
  alpha-labelling except n = 4s+1, labels s, 3s), Huang-Kotzig-Rosa amalgamation, and his Theorem 3.3 "alpha-offset
  composition": a root-zero alpha-labelling of index k composed with a rooted tree H that has "offset" k (root 0, other
  labels [k+1, k+n], differences [1, n]).  **That composition is our block construction / bridge statement (155), (165),
  and the offset set Omega(H) is our "unproved piece"; credit Rhys 2026 (preprint) there.**  The helper's Lemma 1 third
  condition (path end at any label) is Cattell's theorem: Classical.  Panpa-Imnang-Wasuanankul 2025 (five legs; not
  obtained, publisher refused the fetch) is cited there for the root-zero alpha-extension "n > 2 alpha, n != 4 alpha+1",
  which is the helper's zigzag block chain for roughly doubling legs.  Hub at 0 is proved there for 3 legs, S(2,2,n), equal
  arms and the four-leg subspiders used; the final six-leg labelling is not claimed hub-zero.
* Rhys Theorem 3.1 gives an explicit hub-zero labelling of equal-arm spiders S(L^r): leg i, distance j from the hub, gets
  L(i-1)+rho_j (j odd), L(r-i)+rho_j (j even), rho a graceful path order with rho_1 = L.
  Observation (`leaflast/equalarm.py`, `equalarm.out`): with rho the zigzag, that labelling comes apart one whole leg
  at a time down to the zigzag on one leg, for (L, r) = (3,4), (3,6), (4,5), (4,8), (5,7), (6,8), (6,12), (7,9).  So
  8 legs of 6 (undecided in (174)-(175)) has a leg-by-leg chain; each insert there is two blocks in the middle (the
  new leg's odd-distance vertices in one block, even-distance in the other).  Expected before running: unknown.
  A hand proof that removing the middle leg of S(L^r) gives the formula for S(L^(r-1)) should be immediate from the
  formula; not written.

### (178) Unequal legs: two runs per insert, and "one block plus one stray label" (leaflast/twoblock.py, blockstray.py; 18 Dec)
* "Spread evenly = dilation" killed by parity: if all old labels became even, the new leg would lie on odd labels and its
  internal lengths would be even, but it must supply every odd length.
* Observation, exhaustive (zigzag on the first leg, then whole-leg inserts, each new leg's labels in at most two runs of
  consecutive labels, legs in increasing order): 3 legs n <= 15: 83 of 83; 4 legs n <= 14: 69 of 71; 5 legs n <= 14: 58
  of 60; 6 legs n <= 14: 44 of 44; paths (2 legs) n <= 16: 56 of 56.  The four failures (2,2,4,4), (2,2,2,7),
  (1,2,2,4,4), (2,2,3,3,3) all have a two-run chain in another leg order.  With three runs, increasing order: 4 legs
  n <= 13: 53 of 53.  "Two runs, increasing order" **Fails** at (2,2,4,4), n = 13.
* Shape of the two-run inserts met (3-leg spiders n <= 13, second and third insert): 194 one run, 16 odd/even positions
  split between the runs (the equal-arm shape of (177)), 1144 mixed; typical mixed insert = one block of L-1 plus one
  stray label, the stray being the first or last vertex of the leg.
* Observation, exhaustive, each insert = one block, or one block of L-1 plus one stray label, any leg order
  (`blockstray_K.out`), n <= 14: 3 legs 66 of 67 (62 in increasing order); 4 legs 71 of 71 (61); 5 legs 59 of 60 (54);
  6 legs 44 of 44 (43).  **Fails** at (2,2,8) n = 13 and (2,2,2,2,4) n = 13 (no order works).  Every failure of every
  shape rule so far starts with two legs of 2 (the centre of P_5, Rosa's one exception for alpha-labellings of paths).
* Not yet done: exact hand condition for block + stray (analogue of the helper's Lemma 1); big cases.

### (179) Block + stray: other starts, and 40 vertices (leaflast/bsbig.py; 18 Dec; run still going)
* A different start does not remove the two-legs-of-2 failures: starting from either hub-0 labelling of the 2+2 path
  (instead of a zigzag on one leg), block / block+stray chains exist for none of (2,2,8), (2,2,2,2,4), (2,2,4,4),
  (2,2,7,2)-type cases; the ones that work do so by inserting a leg of 2 later (any-order search of (178)).  (2,2,8) and
  (2,2,2,2,4) remain without any block/block+stray chain.  Suggested as a test by the efficiency session.
* Random spiders, depth-first with a budget of 3000 placements and a 4000-node cap on the leg walk, increasing order then
  20 shuffles (`bsbig_4_40.out`): 4 legs at 40 vertices: 4 increasing order, 2 another order, 4 not found.  6 legs at 40:
  first three 1 found, 2 not found.  "Not found" is budget-limited, not a proof.  Earlier chat figure "1 of 4" was the
  first four lines of this run.

### (180) Equal legs: one block per leg, hand argument; stuck against extendable, pictures (18 Dec)
* `notes/equal_legs_proof.md`: with the zigzag as path order, Rhys's equal-arm labelling F(L,r) has its centre leg on
  L consecutive labels, and removing it and closing the gap gives F(L,r-1).  So S(L^r) is built from the zigzag one
  leg at a time, each leg one block in the middle.  Hand argument, one referee (no gap), script
  `leaflast/equalarm_block.py 30 30` (870 removals).  Corrects (177): the insert is one block, not two.
* `notes/img/stuck_pairs.svg` (`leaflast/stuckpairs.py`): legs of 3, the 1 stuck placement at 4 legs and the 10 at
  5 legs (counted with arrival order, so some are the same labelling), each next to the extendable placement sharing
  the most brackets.  The 4-leg pair differs only by reversing the inner order of two legs (9,10,5 / 9,5,10 and
  7,3,6 / 7,6,3).  Most extendable 5-leg placements have exactly one way to take a sixth leg.

### (181) Which next-leg lengths a placement accepts; "a longer leg always fits" (18 Dec; idea 2 of the efficiency session)
* Exhaustive, `leaflast/accept2.py 10 8` (`accept2_10.out`; stopped by its time limit at 60 of 83 spiders with 2-4 legs,
  <= 10 edges): for every placement reachable leg by leg in increasing order (all inserts kept), the next-leg lengths
  refused by some placement are within 2..5 and never exceed the longest existing leg (tested up to longest+4, total
  <= 17 labels).  Length 1 is never refused.  A leg EQUAL to the longest can be refused ((1,4,5) refuses 5).
* Candidate, **Observation**: a placement built leg by leg (increasing order) accepts every leg strictly longer than all
  its legs.  Random test `leaflast/longer.py` (greedy CP-SAT insert, 60 s): 40 spiders each at 30, 45, 60 edges with
  strictly increasing legs: 573 inserts, 0 refused, 8 timeouts (all at 60 edges).
* Stronger version, every centre-at-0 graceful labelling of a spider accepts any strictly longer leg: **Fails** at legs
  (1,1,2,3), labelling legs (4), (5), (7,1), (2,3,6), which refuses a leg of 4 (accepts 5 and 6); exhaustive to 7 edges
  (`leaflast/longer_all.py 7 2`: 460 tests, 1 refusal).  That labelling is not reachable leg by leg (8 of 26 are).
* Same with distinct legs only (`DIST=1 longer_all.py 10 3`, `longer_all_dist10.out`, 3857 tests): **Fails** at legs
  (1,2,3,4): labellings (6),(3,7),(9,1,8),(10,5,4,2) and (9),(8,5),(10,3,2),(4,6,1,7) refuse a leg of 5 (2 of 825; both
  accept 6).  Neither is buildable leg by leg in any leg order (`chk1234.py`; 43 of 825 are, in increasing order).  So
  the surviving candidate is about built placements: "buildable leg by leg" seems closed under adding a longer leg.

### (182) Shrink test at n = 8 (author's playground idea, relayed by the efficiency session; 18 Dec)
* Candidate: from an all-different placement with enough spare slots, single-dot moves that keep all brackets
  different and never lengthen the line reach a graceful placement.  `explore/shrink/shrink.cpp` (C++ port of the
  efficiency session's `src/shrink.py`; reproduces its n = 6, 7 counts).  n = 8, all 23 trees, reach/all by spare slots:
  1: 121438/215652; 2: 1316288/1509508; 3: 6907894/6949952; 4: 24044312/24045752; 5: 67682752/67682752.
* So "4 spare slots suffice" **Fails** at n = 8 (1440 stuck placements over 18 trees, e.g. 44 on the path); threshold
  so far 2, 4, 4, 5 for n = 5..8.  Observation: 5 spare slots suffice for n <= 8.  The stuck fraction is tiny and falls
  with slack.  Not run: n = 9 (about ten times larger); the variant that allows temporary lengthening.

### (183) Shrink walk on big random trees (`explore/shrink/walk.py`; 18 Dec)
* Blind random walk: loose all-different start (span about 3m), one random dot to a random free slot, all brackets stay
  different, line never grows; after 20000 tries without progress one move may lengthen by one slot.  Random recursive
  trees, 1.5 million tries each (0.4 million for n <= 20).
* n = 10: 2 of 4 reach graceful, 2 end at m+1.  n = 20: 4 of 4 end at m+1.  n = 50: spans 53, 54, 56 (m = 49).
  n = 100: spans 117, 124 (m = 99).  About 70 lengthening moves per tree, none of which led to a finish.
* Reading: shrinking from loose to within one slot (n = 20) or 10-25% (n = 50, 100) is easy even blind and was still
  budget-limited at the large sizes; the last spare slots are where a blind walk fails.  Not a test of reachability:
  (182) says a path exists for most states; this says a random walk does not find it.

### (184) One-clash shrink rule at n = 8, 9 (`explore/shrink/shrink1.cpp`; 18 Dec)
* Rule (author's play, efficiency session's `src/shrink_clash.py`): single-dot moves or swaps, line never longer, at
  most one repeated bracket length at any moment.  C++ port reproduces their n = 6, 7 counts.
* Observation: from every all-different placement a graceful one is reachable: n = 8, all 23 trees, 1 and 2 spare
  slots (215652 and 1509508 placements, 0 stuck); n = 9, all 47 trees, 1 spare slot (1857346, 0 stuck).
* "Tight labellings with at most one clash form one connected set containing a graceful one": **Fails** at n = 8
  (116 of 110494 one-clash tight labellings cannot reach graceful; 8 of them on the path); n = 9: 3644 of 982698 tight,
  and 4 of 15282460 with one spare slot.  These are traps a downward move can enter.

### (185) "One line where every dot can take a leaf by a gap insert" (efficiency session's candidate (a); 19 Dec)
* **Fails** at the star on 4 vertices (best line serves 3 of 4 dots).  Exhaustive, all graceful lines, all trees
  n <= 8 (`explore/hostline/host.py 8`): trees having such a line: 1/1, 1/2, 1/3, 2/6, 2/11, 2/23 for n = 3..8; worst
  tree at n = 8 serves 5 of 8 dots.  So the line must depend on where the leaf goes.

### (186) "Every leaf peels with bracket 1, 2 or n-1" (helm session's candidate; `explore/peel/`; 19 Dec)
* **Fails** at n = 13: D(4,5) plus a leaf on the middle vertex w (also D(3,6)+leaf at w, and D(2,5) with a path of 2
  at w plus a leaf on its end).  CP-SAT proves d = 1, 2, n-1 all infeasible (`peelD.py 7 12 30`); independent direct
  model (`peelcheck.py`) gives the peelable leaf bracket lengths: D(4,5): {3,5,6,7}; D(3,6): {4,5,8}; D(2,5),L=2:
  {3,4,5,6,7,10}.  Eight failures among 364 members of the family (a <= b <= 7, L <= 12), all with L <= 2:
  D(2,5)L2, D(2,7)L2, D(3,6)L0, D(3,6)L1, D(4,5)L0, D(4,7)L0, D(5,6)L0, D(6,7)L0.
* In the same family d = n-1 is impossible in 143 cases; d = 2 works in 135 of them, d = 1 in none.
* Random Pruefer trees: n = 20 (30 trees, 248 leaves) and n = 30 (15 trees, 177 leaves): all three of d = 1, 2, n-1
  work for every leaf.  The leaf-removability conjecture itself is untouched (every killed case peels with another d).

### (187) Reported by the helm/efficiency session, not rechecked here (19 Dec)
* On "is the seed set of (108) finite": evidence against.  D(a,b) with a bare path of L edges at w (a, b <= 4,
  L <= 14): smallest cores 5, 7, 8, 9, 12 occur; D(1,2) + path 14 (n = 20) has smallest core 12 (a stuck line of the
  12-path); D(1,1): core 5 at L = 16,17,19,20,22,23 and 2 at L = 15,18,21,24.  Their tool reproduces our 4 of 551 at
  n = 12.  Branch claude/youthful-keller-1aenwz, src/peelcore/, tools/meet/FINDINGS.md row 34.
* Also theirs: explicit peel for D(a,b)+leaf on w (leaf bracket b+2), which repairs the (186) failures by hand.

### (188) Hard core trees under "one or two leaves at a time" (helm session's L1+L2 question; 19 Dec)
* Their L2 (two leaves at once) is our move D of `zerolive/zb_live.cpp` (7-17 Dec; patterns row 10), there with 0 pinned
  on a chosen vertex, which is a special case of their unrestricted reduction.  `zb LD 20 1` on every root:
  D(1,2)+path 14 (n = 20): built from 18 of 20 roots (2 exhausted); D(3,3)+path 10 (n = 19): 19 of 19;
  D(3,3)+path 13 (n = 22): 22 of 22; all in under a second.  So all three are buildable from one edge with single and
  double leaf inserts.  Inputs, outputs and one chain per tree in `explore/peel/ld/`.

### (189) L+D (one or two leaves at a time) on big trees, root free (`explore/peel/ld/big_ld*.out`; 19 Dec)
* `zb LD`, 15 s (12 s for the n = 100 path/D rerun) per root, up to 8 roots per tree (max-degree vertex, a leaf, 6 random);
  a tree counts as built if some root builds.  n = 50: 20 of 20 random Pruefer trees, the path, D(1,2), D(3,3), D(2,5),
  D(4,5) with long tails: all built.  n = 100: random 16 of 20 built, 4 undecided (every root tried hit the cap; the
  first run was stopped by the 30-minute limit with rand100_19 at 3 roots); path and the four D trees built.
* Per root, "exhausted" (no pinned-0 build from that root) is common on paths and the D family (about half the roots),
  so the choice of 0-vertex matters; no tree was exhausted on all roots.  Observation only.

### (190) Reported by the helm session, not rechecked here (20 Dec)
* Search-free rules for L+D builds: negative.  Greedy without backtracking: best of 14 policies builds 770 of 985 trees
  n <= 12.  Fixed vertex order read off the tree, gaps searched exactly: best order (inner vertices BFS, then leaves
  grouped by parent, some root) works for all trees n <= 14 but **Fails** at n = 15 (2 of 7741; one is edges 0-1 0-8
  1-2 1-5 2-3 2-4 5-6 5-7 8-9 8-12 9-10 9-11 12-13 12-14) and decays on random trees (30/30 at 20, 12/30 at 30).
  Their reading: the insertion order must respond to the line, not only to the tree.  Branch
  claude/youthful-keller-1aenwz, src/chainmine/, src/chainorder/, ledger rows 40-41.
