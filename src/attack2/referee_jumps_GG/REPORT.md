<!-- Helper hand-back, saved verbatim by the coordinator. -->

All five assigned claims hold as arguments: Lemma S, Theorem A, Lemma R and the Q(a,b) lemma have no gap, and the sharpness check is reproduced exactly. One stated claim needs a repair: the unimodal-cycle criterion is false as worded and has no written proof. The harness blocked writing REPORT.md, so this report exists only here.

Verdicts

1. Lemma S (§2): no gap found.
   - The numbers s_i = i + b_i and x_y = y + 1 + #{b_i ≤ y} are exactly the step numbers of the lower path; t_i and ℓ_y are the same for the upper path. So ρ is a permutation of [1, α+β].
   - Since b_i ≤ c_i, the set {c_i ≤ y} lies inside {b_i ≤ y}. Hence ℓ_y − x_y = −#{b_i ≤ y < c_i} = −w_y, as stated.

2. Ferrers lemma: no gap found. With b ≡ 0 the columns have heights c_i and the rows have widths #{c_i > y}, which are conjugate partitions.

3. Rotations: no gap found. Take b ≡ 0, c ≡ u, α = v, β = u.

4. Unimodal-cycle criterion: repair needed.
   - The report only states it; no argument is written.
   - As worded it is false: it omits ΣX = 0. Smallest counterexample: X = {1, 1, −1}, D = 3. Here ΣX⁺ = 2 = D − 1 and both counts are 0, but ΣX ≠ 0.
   - Suggested wording: "A zero-free X of size D with ΣX = 0 is the jump multiset of a unimodal cycle iff ΣX⁺ = D − 1 and |#{x ≥ 2} − #{x ≤ −2}| ≤ 1."
   - Proof to add, forward direction: let A be the up-set inside {2..D−1}. The positive jumps are the gaps of {1} ∪ A ∪ {D}; the negative jumps are the gaps of {1} ∪ Aᶜ ∪ {D}. A gap g ≥ 2 on one side corresponds to a maximal run of length g − 1 of the other side. Runs alternate, so the two counts differ by at most 1.
   - Converse: lay out alternating runs, starting with the more numerous kind. Their total length is D − 2 because |X| = D and ΣX⁺ = −ΣX⁻ = D − 1. The parts equal to 1 then come out right, since |A| + 1 = D − |N| = |P|.
   - "A ribbon gives a single unimodal cycle" is also unproved in the report; my code verifies it for D ≤ 10.

5. Theorem A (§3): no gap found. Every step checks out.
   - **Graph and connectivity.** All endpoints lie in [0, K]. The path edges need the odd values up to 2K − 1 ≤ M, which are in P.
   - **Parity.** The degree sum over even vertices is ≡ number of non-loop edges ≡ σ, and likewise for odd vertices. When r = 1, T adds one even and one odd vertex. So F has an even count in each parity class.
   - **Toggles.**
     - A pair (u, v) uses k in the open interval (u, v), so 1 ≤ k ≤ K − 1 and 2k ≤ M − 1. Only one copy of 2k is needed.
     - Consecutive pairing gives disjoint intervals within a class, and the two classes use k of opposite parities. So no loop is used twice.
     - The flips telescope to {u, v}, so the odd-degree set becomes T. Path edges are never touched, so the graph stays connected.
   - **Euler trail.** It runs from 0 to r. Σh = 2Σo + r, so Σo = (σ − r)/2.
   - **Overlaps.** σ ≡ n_1 (mod 2), so n_1 ≥ r and n_2 ≤ Σo.
   - **Shape and Lemma S hypotheses.**
     - b is nondecreasing because h_i ≥ o_i ≥ o'_i. c is nondecreasing because h_{i+1} ≥ o_i ≥ o'_i.
     - b_{i+2} − c_i = h_{i+1} − o'_i − o'_{i+1} ≥ 0, which holds because i + 1 ≤ α − 1.
     - So every row has width 1 or 2, β = n_1 + n_2, and exactly n_2 rows have width 2.
   - **Edge cases.**
     - M = 1 and M = 2: F = ∅, no toggles.
     - n_2 = 0: the columns are disjoint and abut.
     - Interior trail vertices equal to 0: harmless.
     - α = 1: only P = {1}, X = {1, −1}. The formula for h_α needs the implicit convention o_0 = 0; this is cosmetic.
     - r = 1 with few edges: the trail runs from 0 to 1.
   - **Mirror.** The sign-exchanged case and the min(M, m) ≤ 2 corollary follow via the inverse permutation.

6. Sharpness check (§3): no gap found. My own exact decider reproduces the 47.
   - Among 1,143 zero-free candidates with D ≤ 12 and negatives in {−1, −2}, exactly 47 are not jump multisets.
   - All 47 satisfy majorisation on both sides, and none has a positive part containing 1..M.
   - Allowing zeros: 52 non-jump multisets out of 3,073 candidates. None of the 393 cases meeting Theorem A's hypotheses fails.

7. Lemma R (§5): no gap found. The report gives no proof, but a one-line one works: set σ(x) = ρ(x) + b for x in [1, a] and σ(a + y) = ρ'(y) for y in [1, b].

8. Q(a,b) lemma (§6): no gap found.
   - b occurs once in Q(a,b), so the half containing b, Y_1, contains 1..b.
   - If −b were also in Y_1, then |Y_1| ≥ 2b > a + b. So −b is in Y_2, which then takes one copy of each of −1..−b.
   - What is left for Y_1 is at most one copy each of −1..−a, summing to at least −a(a+1)/2 > −b(b+1)/2. So ΣY_1 > 0, a contradiction.
   - The hypothesis a < b is needed: for a = b the split P_a | P_a exists.

Side remark, outside the assigned list ("What was found", item 2): Fails as written.
- The claim is that Lemma S realisations are "exactly the realisations whose up-arcs and down-arcs are each order-preserving". This is false once fixed points are allowed.
- Smallest counterexample: ρ = 321 has jumps {2, 0, −2} and order-preserving arcs, but no Lemma S shape gives that multiset at D = 3. Lemma S gives only 4 of the 5 jump multisets at D = 3.
- For derangements the claim holds: order-preserving = 321-avoiding = Lemma S, with counts 1, 2, 6, 18, 57, 186, 622 for D = 2..8.
- The report's ORD=1 runs are on zero-free multisets, so they are unaffected.
- Repair: restrict the sentence to derangements (zero-free X).

What my code checked
All scripts are in /home/user/graceful/src/attack2/referee_jumps_GG/. They were written from the report's text alone; the helper's code was opened only afterwards, to compare counts. Nothing else was edited and nothing was committed.

| Script | What it checked | Result |
|---|---|---|
| common.py | Shared code: Lemma S, an exact backtracking decider, majorisation | — |
| test_decider.py | The decider against all permutations, D ≤ 8: 10,605 zero-sum candidates | 0 mismatches |
| test_lemmaS.py | Every nondecreasing b ≤ c with α + β ≤ 10: 82,498 instances | 0 failures |
| test_lemmaS.py | 2,046 Ferrers cases (conjugacy checked) and all rectangles with u, v ≤ 11 | 0 failures |
| test_lemmaS.py | 511 ribbons with D ≤ 10 | all are single unimodal cycles; 511 equals the count of unimodal cycles |
| test_lemmaS.py | Order-preserving vs 321-avoiding vs Lemma S, D ≤ 8 | equal for derangements; differs with fixed points (side remark) |
| test_unimodal.py | All zero-free multisets of size D ≤ 10 against every unimodal cycle | agrees in all 186,095 cases with ΣX = 0; false without it |
| theoremA_ref.py | Every zero-free qualifying (P, n_1, n_2) with \|X\| ≤ 24: 3,334 multisets | 0 failures |
| theoremA_ref.py | \|X\| ≤ 16 rerun with 3 random seeds each: 1,245 constructions | 0 failures |
| theoremA_ref.py | 20,000 random large cases: M ≤ 60, up to 140 positives, n_2 at 0, at its maximum, or random | 0 failures |
| test_sharp.py | The sharpness count, as in verdict 6 | 47 reproduced |
| test_qsplit.py | All splits of Q(a,b) for 0 ≤ a < b ≤ 7 (28 pairs), plus a = b controls: 1,312,951 splits | no interval-support split for any a < b; exactly one for each a = b |

More on theoremA_ref.py:
- Each run randomised both the Euler trail and the choice of o', and asserted every intermediate claim of the proof.
- Every output was checked to be a permutation with exactly the right jumps, and its inverse to realise −X.
- Edge cases covered: M = 1 (60 cases), M = 2 (398), n_2 = 0 (141), α = 1 (1), r = 1 with α ≤ 3 (8).
- The helper's 14,582 equals my 3,334 zero-free cases counted with zero padding up to total size 24, so the counts agree.
