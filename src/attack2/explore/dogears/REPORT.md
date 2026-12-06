<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Dog-ears: what was found** (helper `dogears`, 6 Dec 2026. Nothing is committed or refereed, and only `src/attack2/explore/dogears/` was touched.)

**Main finding.** Debt is not a new object. It is the hole bookkeeping of §11 and §14 read off one bracket at a time, and the two carry exactly the same information. What it adds is a new number to minimise, the **maximum debt** of a build. That number is small but not bounded:
- **Observation (all trees, n ≤ 19):** every tree has a growth placement in which every bracket is born with debt ≤ 2, with one exception. Debt ≤ 1 is enough for all but 1, 1, 1, 8, 22, 97, 368, 1,487 trees for n = 10..17.
- The exception is the spider with 9 legs of length 2 (n = 19), which needs debt 3. It is the only tree at n = 19 that does.
- **Observation:** the spider with k legs of length 2 needs maximum debt exactly ⌊k/3⌋, for k = 3..12 and k = 14 (k = 13 was not run). So every fixed bound on debt **Fails**, and the bound ≤ 2 first fails at n = 19.
- That spider formula is the cleanest target this run produced. It is unproved and was not checked against the literature.

**(1) Dictionary with what is already in the repo.**

Notation: labels 0..m, S = the set of unused labels. The debt of a bracket {a<b} is the number of labels in S outside (a,b). Debts never grow, so a build's maximum debt is the largest debt any bracket has when it is placed.

- **Debt of the newest bracket when it is placed** = the number of used labels strictly between its feet = the number of unused labels outside it. This is exactly README Lemma 10's `j + b`: the partner is the (1+debt)-th used cell. In §14's stack picture it is "how many places down", counted in used cells.
- **Relation to Lemma 12's offset.** For an across move, debt = offset (H+s) − (holes the bracket passes over). This held for all 382,494 across moves in growth placements with n ≤ 11 (`checks.py`).
- **Debt of an older bracket** = how many current holes lie outside it.
- **The whole debt profile is equivalent to the tape** (§11's runs and holes), given the condensed tree. Reason: the "unused under" count `|S| − debt` of each bracket equals λ(b) − λ(a), where λ(v) is the number of unused labels left of v. On a tree these differences fix λ, so the true labels are recovered as condensed position + λ.
  - Checked on all 73,996 (placement, time) pairs for n = 6, 8, 10 (`recon.py`).
  - So the tutor's remark "Lemma 10 in other clothes" is right, and it extends to the whole profile.
- **"Condensed picture graceful" ⇔ all debts 0 ⇔ the build so far is a staircase.**
  - The first equivalence is a counting argument: condensed length = graceful length + debt.
  - The second: with debts 0, the condensed picture is a growth placement whose brackets all jump the unused labels, so README Theorem 9 applies.
  - Consequence: at any time with an unused label left, all debts 0 forces the build so far to be a staircase. Observation, all (placement, time) pairs n ≤ 13; the argument above is not refereed.
  - "All debts 0 at every step" ⇔ staircase ⇔ caterpillar (Theorem 2, Rosa; Theorem F1 of the folds line).
  - The tutor's correction is right: one run throughout is not enough. Some one-run builds have debt (back steps, or a partner deeper in the block).
- **Not literally any existing invariant.** Minimum max-debt is 0 exactly for caterpillars (all trees n ≤ 13). Beyond that, it differs from the other measures:

| invariant | trees where it differs from min max-debt | example |
|---|---|---|
| skips (`skipmin`) | 696 of 1,301 at n = 13 | S(4,4,2), n = 11: debt 2, zero skips. S(3,3,3,3), n = 13: debt 1, two skips |
| runs − 1 | 695 of 1,301 at n = 13 | same kind of examples |
| tidiness_A (§19) | 15 of 1,301 at n = 13 (233 of 235 equal at n = 11) | nearly the same, but not equal |

- F33's back step creates a large debt (the whole run lies outside the bracket), so debt-bounded builds and F33 builds are different vocabularies.
- **New reading of the bound:** max debt ≤ D means each new bracket jumps over at most D already-used labels. Then the unused labels are always the newest bracket's inside, with at most D used cells in it and at most D holes outside it.

**(2) Data** (`debts.cpp`: every growth placement, n ≤ 13; `mindebt.cpp`: per-tree search, n ≤ 19; counts match README's G(n)).

- **Max debt over all placements at n = 13:** 0: 2,048 · 1: 39,992 · 2: 570,736 · 3: 598,588 · 4: 62,880 · 5: 1,124.
- **Per-tree minima at n = 13:**

| quantity | value: number of trees |
|---|---|
| min max-debt | 0: 528 · 1: 765 · 2: 8 |
| min total debt-steps | 0 to 17 (most ≤ 4) |
| min number of brackets in debt at once | 0: 528 · 1: 663 · 2: 101 · 3: 8 · 4: 1 |

- **Trees needing debt 2:** S(3,3,3) at n = 10, S(4,4,2) at 11, one three-arm tree at 12, and eight at 13. The n = 13 ones include S(5,5,2), S(4,4,4), the spider with six legs of length 2, and four cherries on a centre.
- **Trees needing more than 2:** none for n ≤ 18. One at n = 19 (spider with 9 legs of length 2).
  - Three n = 18 trees hit a node limit at first. All have debt-2 builds when run with a higher limit (`hard18.txt`).
  - Note: `le2_18_2.txt` holds that limited first run, so it lists them as undecided.
- **Nesting.**
  - Debt time-intervals cross: **Fails**, smallest at n = 7 (example build in `checks_out.txt`). At n = 13: 6.5M disjoint pairs, 15.5M nested, 4.9M crossing.
  - Missed-label sets laminar at every time: Observation for n ≤ 10; **Fails** at n = 11.
- **How long a debt stays open:** from 1 up to m − 3 steps, mostly short (n = 13 histogram in `out_13.txt`).
- **Heredity Fails.** Adding a leaf to a tree that needs debt 2 can bring it back to debt 1 (smallest: S(3,3,3) plus any leaf, n = 11). The minimal "needs 2" trees number 1, 1, 1, 7, 12, 49, 102 for n = 10..16, so there is no small list of forbidden shapes.
- **Counting** (`countD.py`, exact dynamic programme, cross-checked against the enumeration for n ≤ 13):
  - Placements with debt ≤ 1 grow by a ratio falling towards about 2. Half their number drops below the number of trees from n = 30 on, so most large trees need debt 2. The explicit S(3,3,3) already shows debt ≤ 1 **Fails** at n = 10.
  - For debt ≤ 2 the ratio is about 3.13 at n = 45. That is above the tree growth rate 2.956, so counting does not rule debt ≤ 2 out; S(2^9) does.

**(3) The 2-D picture** (`twod.py`, all growth placements n ≤ 10, every time step).

| definition | result at n = 10 |
|---|---|
| A, author literal: a foot of a bracket in debt hangs one row; length = width − drop | graceful at every step only for the 256 = 2^(n−2) staircases |
| C, a vertex hangs by its own bracket's debt (not added up) | graceful at every step in 3,548 of 7,888 placements |
| C2, same heights, Euclidean distance (only distinct lengths tested) | 5,976 of 7,888 |
| P, cumulative hanging: a vertex hangs its bracket's debt below its parent, so a whole branch hangs together; length = width − drop | always works, n ≤ 10 |
| S, the tape drawn as a staircase path (y = unused labels to the left, taxicab length − \|S\|) | always works |

- P and S work only because they are true by construction (a tree always carries such heights; taxicab length is the true length), so neither adds information.
- **The picture worth keeping comes from P:** at each step every bracket's length grows by exactly 1. It either spans the new column (gets one wider) or does not (its hanging branch rises one row).
- Vertices only ever rise. The deepest row reached is 6 at n = 10.

**(4) Induction.**
- **Inserting one label, keeping the old order of brackets, works only if no older bracket owes the new label.** Argument: the brackets that jump the new label lengthen by one; for the lengths to stay distinct they must be exactly the longest ones. That is README Lemma 8. Checked: all 15,098 successful single-label insertions for n ≤ 9 are of this form (`insert_check.py`).
- In debt language: a leaf is clean exactly when its arrival lifts no dog-ear and no later bracket jumps it.
- Appending a new last leaf of length 1 works only for staircases (Theorem 9).
- So any useful dog-ear step must reorder brackets or move more than one label. That is §10 (vertex splitting) and the board report's insertion-plus-exchange territory. No debt rule was found that states more easily than those, and no closure count beyond them was run.

**(5) Literature** (web searches only; no project details sent).
- Searched: Gaussian-integer graceful labellings, hereditary graceful labellings, Z^2 / vector graceful labellings, "nested graceful" / nearly graceful, and Horton-style longest-first construction.
- Found only unrelated notions: Gaussian Tribonacci r-graceful labelling (Sunitha–Sheriba, Ratio Mathematica 2022), Gaussian prime labellings, a lattice-path preprint by Mehendale, and the gracesize paper (arXiv 2511.11331; I opened the abstract).
- Nothing matched "condense the partial labelling and track the deficit". Not found is not a claim of novelty; MathSciNet was not used.

**For the author.** Folding a dog-ear is a good way to draw the bookkeeping, but it records exactly what the holes already record. From the hanging picture you can rebuild the hole tape and back again. Two things are genuinely new to look at:
1. The motion rule in the bent picture: every step, every bracket gets one longer, either by stretching over the new dot or by its hanging branch lifting one row.
2. The question of how deep anything ever has to hang. Almost every small tree can be built with nothing hanging more than one row, and every tree up to 18 dots with at most two.

Spiders with k legs of two edges need exactly k ÷ 3 rows, rounded down, as far as checked. So hanging depth grows, but slowly and very regularly. The most promising next picture is that spider family: draw its best builds, see why three legs fit per row, and try to prove the k ÷ 3 rule. That would be a small, fully pictured theorem.

Files are in `/home/user/graceful/src/attack2/explore/dogears/`:
- `debts.cpp`, `mindebt.cpp` (C++; binaries kept in the scratchpad only)
- `summarise.py`, `checks.py`, `twod.py`, `recon.py`, `insert_check.py`, `heredity.py`, `countD.py`
- outputs: `out_*.txt`, `md_*`, `le2_*`, `countD*.txt`, and the four `*_out.txt` files
