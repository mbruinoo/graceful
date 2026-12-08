<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Every alternating-chain transfer labelling of a diameter-4 tree is buildable

I have a complete written argument for this (Theorem CH). It is not refereed yet, so its status is **Conjecture**. It becomes **Proved** once two referees find no gap. I did not commit anything.

All files are in `/home/user/graceful/src/attack2/explore/transfer2/`:
- `PROOF.txt` – the argument.
- `EXPECTED.txt` – expectations written before each run (T1–T4), with the results added after.
- `chain.py`, `inv.py`, `rule.py`, `key.py`, `order.py` – the scripts.
- `run.sh` – reruns everything in about 50 s.
- `*.out` – outputs.

**Statement.** Take a diameter-4 tree whose centre c has odd degree, labelled with c at 0. The centre's neighbours are n, 1, n−1, 2, …, with arms outermost and centre leaves innermost. Each arm vertex s_t keeps any subset K_t of the pool and passes the rest on by transfer. Any choice of kept sets and any order of arm sizes is allowed. Then the labelling is buildable.

The build order is explicit. Remove the arm leaves in increasing order of
  **K(z) = |r_z − (n − τ_z)/2|**,
where r_z is the leaf's bracket length and τ_z is the step at which it was kept. What remains is the star at 0, which is nested.

In the picture: each pool passed on is symmetric about a centre. The leaf whose length sat nearest the middle of its own pool comes off first. Reversed, this is the insertion order.

**How the argument goes** (no induction over steps is needed):
1. **Lemma Z.** The pool's lengths at step t are symmetric about (n−t)/2, so the centre drops by ½ each step.
2. **Lemma S.** Because of that drop, if y is a pool length at step t+1, then y+1 was one at step t. In other words, the top length of every run is forced out at each step.
3. **Lemma R.** If z is kept at step a, z′ at a later step b, and r_{z′} < r_z, then r_z − r_{z′} ≥ b − a.
4. **(i) and (ii)** follow from Lemma R and the position formulas: v = (τ+1)/2 + r for bottom leaves, w = n − τ/2 − r for top leaves.
5. **Pivot rule** (algebra): v − w = (r_v − Z_μ) + (r_w − Z_μ), with μ = (τ_v + τ_w + 1)/2. So of a bottom leaf and a top leaf, the one whose length is nearer Z_μ must go first.
6. **Ranking.** Lemma R plus the sign bookkeeping turns the pivot rule into "smaller K goes first". K never ties across the two types, for parity reasons. So (iii) holds, with the sets I(v) nested along K.
7. The band lemma (arms/PROOF.txt §1, Proved) then gives the build.

**Fail-fast checks** (expectations written first; none failed):
- **(i)–(iii) at 50/100/200 vertices:** held at every whole-pool stage and every pair-by-pair sub-step, about 58,000 placements.
- **Pivot rule:** matched the direct definition on every pair tested.
- **Removal in K order, checked step by step with Lemma LR:** reached the star in all 120 chains at 50–200 vertices, 200 at 500, 100 at 1000 and 20 at 3000.
- **Negative control:** removing in reverse K order gets stuck 60 of 60 times, so the checker does reject bad orders.
- **Reproducibility:** counts in `inv.out`, `rule.out` and `key.out` vary slightly between runs, because `transfer/tlib.py` uses the unseeded global `random` for its 'random' strategy. The 0-failure results do not change.

**Known gaps (scope; none in the argument itself as far as I know):**
- **G1 – what "chain" covers.** The class is the one in `transfer/tlib.py d4_chain`: the whole pool passes from s_t to s_{t+1}. I did not check against the paper that Hrnčiar–Haviar's own labelling falls in this class.
- **G2 – even centre degree.** Not covered. `transfer/` handles it with the Theorem G graft, which moves the centre off 0.
- **G3 – halfway through moving a pool.** Pair-by-pair intermediate placements are not covered by the argument; I only observed them.
- **G4 – dependence.** Everything rests on band lemma (b)–(e), which is Proved.
- **G5 – novelty.** I made no literature search for the ranking K.

**What a referee should attack:**
- Lemma Z(b): the identity |s_{t−1} − s_t| = n − t, including t = 0 with s_{−1} = 0.
- Lemma S: its combination of R_{t+1} ⊆ R_t with symmetry, used only for t+1 ≤ k−1.
- Formula (P) and the signs in §4a and §4b.
- The claim that K ties happen only between leaves of the same type.
- That the orientation of band lemma (e) was copied correctly: w goes before v iff (w − v)(r_w − r_v) > 0.

**Worked example** (n = 10, in `PROOF.txt` §5): edges 0-1 0-9 0-10, 10-2 10-5 10-6, 1-4 1-8, 9-3 9-7. The K order is 5, 6, 4, {3, 7}, 8, 2.
