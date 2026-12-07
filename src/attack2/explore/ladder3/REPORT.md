<!-- Helper hand-back, saved verbatim by the coordinator. -->

ladder3 report: perfect ladders for infinitely many offsets via fattening; no every-odd-m formula family

## What was found

1. **No formula family for every odd m (or every even m) was found.** I could not find an affine perfect-ladder family at h = m+2 or h = m+3. The searches and why they stopped are under "Dead ends" below.

2. **Fattening keeps perfect ladders perfect, so every solver ladder gives an explicit infinite family.** Status: the argument is written below and has not been refereed. It uses the fattening of top blocks (README §15, Proved, referees AL and AN) and hole insertion (Thm 15.2 notes).
   - **Statement.** Take a perfect ladder at (m0, h0): 3h0 legs, h0 odd, split T0 = m0 + 2h0. For every g ≥ 0 put w = 2g+1. Fattening it leg by leg with half-width g gives a perfect ladder at
     - offset m = w·m0 + g,
     - h = w·h0,
     - split T = m + 2h.
   - **Consequence.** Every even k ≥ 2m+7h+1 = w(2m0+7h0+1) has a block at offset m. Since w = (2m+1)/(2m0+1), this says: whenever (2m0+1) divides (2m+1), the threshold is **(2m+1)(2m0+7h0+1)/(2m0+1)**. The old threshold is 16m+8 = 8(2m+1).
   - **Insertion, made explicit.** Shift every label > T up by 3k′ and add F1(T) (k′ = 2T+1) or O(T, t) (k′ = 2T+1+2t). The result is a block at offset m with k = 3h + k′ legs.
   - **Examples:**
     - base (11, 13): offsets m = 23g+11, every even k ≥ 114(2g+1).
     - base (15, 17): offsets m = 31g+15, every even k ≥ 150(2g+1). At g = 0 that is 150 against the old 248.
   - **Ratio threshold/(2m+1) for each base** (old: 8):

     | m0, h0 | 3,5 | 4,7 | 5,7 | 6,9 | 7,9 | 8,11 | 9,11 | 10,13 | 11,13 | 12,15 | 13,15 | 15,17 |
     |---|---|---|---|---|---|---|---|---|---|---|---|---|
     | ratio | 6 | 6.44 | 5.45 | 5.85 | 5.2 | 5.53 | 5.05 | 5.33 | 4.96 | 5.2 | 4.89 | 4.84 |

     The bases (1, 3) and (2, 5) give exactly 8, so no gain there.
   - **How many offsets it reaches (Observation, `coverage.py`).** With these 14 bases the threshold drops below 16m+8 for 196 of the m ≤ 400 and for 51.4% of m ≤ 100000.
   - It does **not** reach every m. It misses, for example, every m where 2m+1 is a prime ≥ 37, and every m where 2m+1 has no divisor 2m0+1 with m0 among the bases (that is, no divisor in {7, 9, …, 27, 31}).

3. **Written argument (split preservation, unrefereed).**
   - Theorem 13's proof shows the fattening map sends:
     - a label ℓ into the window [wℓ−g, wℓ+g];
     - the copies of an edge of length c to lengths exactly wc−g..wc+g.
   - Put T′ = wT+g.
     - A label ≤ T lands at ≤ wT+g = T′; a label ≥ T+1 lands at ≥ w(T+1)−g = T′+1. So a copied edge straddles T′ exactly when the original straddles T.
     - A length ≤ T becomes ≤ T′; a length ≥ T+1 becomes ≥ T′+1.
     - Hence "length > T iff the edge straddles T" carries over to T′.
   - The offset becomes wm0+g (fattening of top blocks), so T′ − m = w(T0 − m0) = 2wh0 = 2h. The leg count is 3wh0 = 3h, and h = wh0 is odd.
   - Hole insertion then gives k = 3h + k′ with k′ odd and k′ ≥ 2T′+1. Since 3h is odd, k is even, and k ≥ 2m+7h+1 = w(2m0+7h0+1).

4. **Checked from the definition with my own checker (`mycheck.py`, retyped F1/O).**
   - `fatcheck.py 400 3` covers every base and every g with m ≤ 400.
   - **535 fattened ladders**: each is a block with its split at m+2h.
   - **2140 inserted even blocks** (t = 0..3): each was re-checked as a block.
   - Larger t only uses family O, so it needs no extra check.

5. **New bases at m = 13 (h = 15) and m = 15 (h = 17)** (Observation, `bases.json`). They extend top3c's table, which stopped at m ≤ 12:
   - threshold at m = 13: **132** (old 216); at m = 15: **150** (old 248).
   - They were found by adding the "chain-2" restriction below to top3c's model; with it the solver found both quickly.
   - Without the restriction, top3c's model returned UNKNOWN at m = 13 and 14 (300 s each).
   - m = 17 was UNKNOWN even with the restriction (900 s).

6. **Chain-2 reformulation (true by inspection; a useful restriction).** Require every q-head to be a p, that is {q_s+s} = {p_s}. A perfect ladder is then:
   - starts x_s for s ∈ B, and a permutation σ of B;
   - y_s = x_s+s and z_s = y_s+σ(s), with y_s > x_{σ(s)};
   - X, Y, Z, A partition [1, 7h];
   - h short legs (a, b, c) with {b, c} = X.

   Solutions are plentiful (m ≤ 15). It is a pair of Langford-type pairings X→Y and Y→Z, both with differences B, sharing Y. In real coordinates the rung for t = σ(s) is (T+z_s, t, T+x_t+t).

## Dead ends (kept; all for h = m+2 with m odd unless stated)
- **Constant-sum involution σ(s) = 2m+2h+1−s** (chain-2): INFEASIBLE for m = 1, 2, 3, 4, 6; UNKNOWN at m = 5 (60 s).
- **Mirror chain-2** (Z = 7h+1−X, A symmetric): INFEASIBLE for:
  - m = 1..9 at h = m+2; m = 1, 3, 5 at h = m+4; m = 2, 4 at h = m+3;
  - even the partition part without the short legs is INFEASIBLE at m = 3, 5, 7.
- **X entirely below Y** (chain-2): impossible by sums when X ∪ A = [1, 3h]. ΣX would have to be 4h² + 5.5h, but the maximum is 4h² + h. The solver also gives INFEASIBLE at m = 5 for every cut w in [18, 27].
- **σ = identity** (partition into 3-term progressions): INFEASIBLE at m = 1, 3; SAT at m = 5; UNKNOWN at m = 7, 9 (60 s).
- **R an interval** [f0+1, f0+4h]: INFEASIBLE for every f0 tried, at:
  - m = 3 with h = 5, 7, 11;
  - m = 5 with h = 7.
- **q-run q_s = s−2 (κ = m−2):**
  - Very regular at m = 7 and 9: p has three runs with slopes +1, −2, +1.
  - At m = 7 the runs are p = s+3m−2, p = 8m+20−2s and p = s+m−6. The p-sets are R = [m−1, 4m+3] ∪ even[4m+4, 6m+8].
  - Writing that shape out for general m shows it breaks at m = 11. The third run's first labels pass 6m+11, and fewer than (m+3)/2 free slots are left for its m−4 first labels.
  - The 3-piece shape and several 4-piece slope patterns are INFEASIBLE at m = 11 and 13.
  - Fixing the even run from the m = 13 pattern is INFEASIBLE at m = 15, 17, 19, 21.
  - q_s = s−2 by itself is INFEASIBLE at m = 15, 17, 19.
  - Heuristic sum count (not a proof): any q-run with q_s = s − c and c = o(m) fails for large m. It forces Σ(short-leg first labels) ≈ (3 + 5c/m − π)m² ≤ o(m²), while those labels include [1, m−c]. A q-run needs c to grow like a constant times m.
  - For c = 3..10 at m = 15 the solver returned UNKNOWN at 60 s.
- **Regularity objectives** (chain-2 by s; q-run): no common structure beyond the q_s = s−2 runs at m = 7 and 9. The m = 13 and 15 chain-2 bases look random.
- **Other operations do not help the ratio:**
  - stacking ladders, or inserting a ladder into a ladder's hole, does give a ladder again, but with h ≥ m + 3h1 + 2;
  - split fattening (Thm 13A) keeps the offset wμ + g, so it reaches no new offsets.

## Files
Everything is in `/home/user/graceful/src/attack2/explore/ladder3/`:
- `mycheck.py`: my own checker, split test, insertion, fattening map, F1/O.
- `fatcheck.py`: the deliverable check (`python3 fatcheck.py 400 3`).
- `coverage.py`: which offsets improve.
- `fatladder.py`: first version of the check.
- `bases.json`: the m = 13 and 15 ladders.
- `morebases.py`, `morebases2.py`, `inv.py`, `chain2.py`: base searches and the chain-2 model.
- `sym.py`, `layer.py`, `try_sig.py`, `rband.py`, `qrun.py`, `qpw.py`, `qshape.py`, `skel.py`: the dead ends.

I did not commit anything. The coordinator had already committed this directory, including four raw `.out` logs. I deleted those logs by mistake and restored them with `git checkout`, so the working tree is unchanged. There is no `__pycache__` and there are no binaries. The literature was not searched (no web access); the fattening is the project's own Theorem 13.
