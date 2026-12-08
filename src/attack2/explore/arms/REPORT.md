<!-- Helper hand-back, saved verbatim by the coordinator. -->

Finding: one explicit labelling builds F(β,s,k) for every β ≥ 1, every s ≥ 1 and every k.** It is a complete argument, so status **Proved**, but only once two referees find no gap. Nothing was committed.

This covers more than asked: every s at once, not just s = 2 then s = 3. But it is not phrased as seed + runs. It is a build order that adds one leaf at a time, each step checked against Lemma IC, and I did not count how many conveyor runs it uses. No uniform recipe in the requested form (seed, gap, r, word per run) was found or searched for: I left the conveyor search early, so no run shapes were tried and failed.

**Statement (Theorem A).** Every F(β,s,k) with β ≥ 1, s ≥ 1, k ≥ 1 has a buildable placement with c at label 0.

**Replay.** `verify.py` is independent of the proof. It checks:
- the labelling is graceful and the tree is F(β,s,k);
- leaves can be peeled off greedily using only the definition of a removable leaf;
- the remaining star is nested;
- inserting the leaves back in reverse order passes Lemma IC and gracefulness at every step.

Results: 1446 of 1446 OK. That is every β ≤ 4, s ≤ 6, k ≤ 60, plus k = 100 for β ≤ 2, s ≤ 3. The requested points k = 20, 50, 100 (β = 1, 2; s = 2, 3) are included, and k = 101 also passes. Randomly swapping two band entries is rejected about 90% of the time, so the checker is not vacuous.

**The recipe (β = 1, k = 2p+1 odd).** Write m = (s+1)k + 1.
- c is at 0.
- The bottom block 1..p holds arm vertices B₁..B_p.
- The top block m−p−1..m holds arm vertices T₁..T_{p+1}, with T_τ at label m−p−2+τ. The centre leaf is at m.
- The band of labels p+1..p+sk is s copies of the word `T_{p+1} T_p … T₁ B_p … B₁`. Each letter is a leaf of the named arm vertex, so every arm gets one leaf per copy.
- Example, s = 2, k = 5: c's neighbours are 1, 2, 13, 14, 15, 16 (16 is the centre leaf). The arm edges are 15-3 14-4 13-5 2-6 1-7 15-8 14-9 13-10 2-11 1-12.
- Other β and even k: graft one more arm and β−1 centre leaves at c, which sits at 0, by Theorem G.
- I read the recipe off the 7th of the 12 band solutions at k = 5 (`band_k5_all.out`).

**Proof sketch** (full text in `PROOF.txt`):
1. **Band lemma.** In a placement with c at 0, c's neighbours in a bottom block and a top block, and all arm leaves in between, the c-edges never affect whether a band leaf can be removed. Removing a leaf changes neither which brackets cover which points nor the order of the lengths. So removability comes down to a fixed pairwise relation, read off the final picture once.
2. **Pairs of leaves.** Two leaves on bottom arms never block each other provided their lengths increase left to right. Two leaves on top arms likewise, provided their lengths decrease. A bottom-arm leaf and a top-arm leaf always force one order.
3. **Criterion.** For each bottom-arm leaf v, the top-arm leaves that must be removed before it form an interval (min(A,L), max(A,L)], where A is the number of top-arm leaves to its left and L the number that are longer. If these intervals are nested in a chain, the placement is buildable, and the proof writes the removal order out.
4. **The labelling meets the criterion.** Copy j puts its top-arm lengths in the block (s−1−j)k+1..(s−j)k (one parity class) and its bottom-arm lengths in jk+1..(j+1)k (the other parity class), so it is graceful. Both monotonicity conditions hold. The chain follows from a short centre / half-length inequality, using that 2j+2−s has the same parity for every j.

Nothing in the argument used induction on k, Lemma C or the ladder lemma. I did not check the literature for this labelling: gracefulness of diameter-4 trees is Classical (Hrnčiar–Haviar 2001), and the band criterion and this build were not searched for, so I make no claim of novelty.

**Dead end, kept.** Making every arm leaf of F(β,1,k) removable at once, so that Theorem G twins would give every s in one step, is impossible. Over all graceful labellings for k = 3, 4 and β ≤ 3, at most 2 arm leaves are ever removable together (`wcheck.out`). Theorem D's builds leave only 1 (`thmD_W.out`).

**Not covered:**
- β = 0: the centre leaf at label m is used by the labelling.
- Arms of unequal sizes, apart from the one grafted arm.
- The question the search was originally about: the least number of conveyor runs.

Files are in `/home/user/graceful/src/attack2/explore/arms/`; `run.sh` rebuilds every output:
- `PROOF.txt` – the proof
- `recipe.py` – the labelling, including `general(β,s,k)`
- `verify.py` – the independent checker
- `rungeneral.py`, `sweep.out` – the 1446-case replay
- `bandsearch.py`, `showband.py`, `bandsearch.out`, `band_k5_all.out` – the search where the recipe came from
- `twocopies.out` – the first replay of the recipe
- `thmD_W.py`, `wcheck.py` and their `.out` files – the dead end
- `track.py` – shows the old search builds in queue terms
- `EXPECTED.txt` – expectations written before each computation, with results
