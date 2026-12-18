# Spiders built one leg at a time, centre at 0 (write-up, 18 Dec 2026)

**What was found.** Every spider we could decide has a graceful labelling with the centre at 0 that can be built one
whole leg at a time: label one leg as the zigzag 0, c, 1, c−1, …, then repeatedly open gaps between the labels already
placed and drop a new leg's labels into them, keeping the centre at 0 and everything graceful at each stage.
No hand rule for choosing the inserts was found for general spiders; simple shapes work for small spiders and for two
special families, and each simple shape has a recorded smallest failure. The conjecture, and gracefulness of spiders
with seven or more legs, remain open.

Picture: the bracket line with the centre at the left end. A new leg is a chain of brackets hung on 0; old brackets
that straddle a new label grow by one for each label they straddle.

## Results, each with its status

| Statement | Status | Where |
|---|---|---|
| Leg-by-leg chain exists, legs in increasing length: all 710 three-leg spiders n ≤ 30; all 4-leg and 5-leg n ≤ 14, 6-leg n ≤ 13, 7-leg n ≤ 12 | Observation | LOG 172, 173; `leaflast/spider3all.out`, `spiderk.py` |
| Cost identity: if t_g new labels go into gap g and x_g old brackets cross gap g (m old brackets, new leg of L), then (sum of the new leg's lengths) − L(L+1)/2 = Σ t_g (m − x_g) | Hand argument, elementary, unrefereed | LOG 176 |
| One-block insert at gap j is possible exactly when the old lengths not crossing j are {L, 2L, …, qL}, (q+1)L ∈ [j+1, j+L], and P_L has a graceful labelling with an end at relative label (q+1)L − j − 1 | Hand argument, unrefereed; agrees with brute force in 13,587 cases. The path-end condition is Classical (Cattell) | LOG 175; `leaflast/legrule/REPORT.md` |
| The one-block insert into a placement where every bracket crosses one gap is the "alpha-offset composition" | Known: K. Rhys, preprint 2026, Thm 3.3 (doi:10.5281/zenodo.22837484, not peer reviewed); also our bridge statement (LOG 155, 165) | LOG 177 |
| Zigzag block chain: explicit rule for legs that roughly double; built at 88–193 vertices | Hand argument, unrefereed; the same condition (n > 2α) is cited by Rhys from Panpa–Imnang–Wasuanankul 2025 (not read) | LOG 175 |
| Equal legs S(L^r): Rhys's explicit labelling (Thm 3.1), with the zigzag as path order, comes apart one leg at a time down to the zigzag; each insert is two blocks in the middle | Observation, (L, r) = (3,4), (3,6), (4,5), (4,8), (5,7), (6,8), (6,12), (7,9); hand proof not written | LOG 177; `leaflast/equalarm.out` |
| Legs of 3: reachable placements number 1, 3, 7, 17, 28, 62, 203, 943, 5999 for 1..9 legs; stuck ones 1 of 17 at 4 legs, 10 of 28 at 5 | Observation, exhaustive | LOG 176; `leaflast/chain3_L3.out`, `stuck_L3.out` |
| Each insert = one block, or a block of L−1 plus one stray label, legs in any order: all spiders with 3–6 legs n ≤ 14 except two | Observation, exhaustive (see Fails below) | LOG 178; `leaflast/blockstray_K.out` |

## Rules that fail (smallest counterexample)

| Rule | Fails at |
|---|---|
| Any insert will do (greedy, never revise) | 8 legs of 6 dead-ends on three seeds; exhaustively, 4 legs of 3 already has a stuck placement |
| One block per insert | legs (2,2,3); (1,2,2,3) |
| At most two runs per insert, legs in increasing order | (2,2,4,4), n = 13 |
| One block or block + stray, any leg order, any hub-0 start on two legs | (2,2,8) and (2,2,2,2,4), n = 13 |
| Two blocks with a zigzag walk between them; cutting one big zigzag; spiral | path (2,5); (1,3); P_3 |
| "Spread evenly" as a dilation (old labels doubled) | parity: the new leg would have only even internal lengths |
| Simple separators of stuck from extendable placements (cheapest gap, number of cheap gaps, smallest label at 0, legs starting low) | all overlap at 5 legs of 3 |

Every shape-rule failure above starts with two legs of 2, i.e. the centre of P_5, Rosa's one exception for
alpha-labellings of paths with a prescribed 0.

## Where the wall is
* Simple shapes thin out with size: block + stray built 6 of 10 random 4-leg spiders at 40 vertices and 1 of the first 5
  six-leg ones within the search budget (not proofs of impossibility; the run was cut short). The unrestricted solver
  spreads a long leg's labels over almost every gap.
* What is missing is an invariant: a description of the placements that can always take the next leg. None of the
  candidates tried survives.

## Literature (survey statements; only Rhys's preprint was read)
Gallian's survey: Bahls–Lake–Wertheim 2010 (legs differing by at most one), Panpa–Poomsa-ard 2016 (four legs),
Panpa–Imnang–Wasuanankul 2025 (five legs), Rhys 2026 preprint (six legs, not leg by leg). Nothing found there for
general spiders with seven or more legs, nor for the centre at 0 in general. Novelty of anything here is not claimed.

## Added later on 18 Dec

* [Equal legs, one block per leg](equal_legs_proof.md): hand argument, one referee, no gap found.
* [Stuck next to extendable, legs of 3](img/stuck_pairs.svg): eleven pairs to look at.
