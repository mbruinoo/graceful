<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE L: REPORT.md sections 2-3

VERDICTS
1. Lemma U0 and U1: no gap found in the mathematics. The proofs are terse, and three sentences need the wording fixes listed below. The "Seams" part of U1 is written out in full below.
2. Lemma U2: no gap found for general J and M. One wording error: Theorem A says the seam is (2J, J) everywhere, which is false for J = 3 and J = 6. See fixes.
3. Lemma U3: no gap found. The bijections and π − σ = t hold for general r.
4. Theorem A: no gap found. The construction proves exactly the stated range. Two wording fixes, below. The "J ≥ 10, J ≡ 2 (mod 4)" exclusion is the construction's own limit. It is not a claim that no placement exists.

I wrote my own code from the report text and the README formulas. I did not read src/attack2/explore/unequal/ or allJ/.

MACHINE CHECKS
My code is in /home/user/graceful/src/attack2/referee_stems_L/. Run any script with `python3 -B`. There are no binaries or caches, and I edited no other repo files.
- refL.py holds the checker (a generic BFS from the vertex labelled 0 that tests the Theorem 7 condition, plus the label and length bijections) and the construction. The construction covers the bases of Theorems 20.3 (J = 3, 6), 20.6 and 20.7 with Families 1–3 of 20.8, the block insertion U1, the blocks U3, and Theorem A.
- Base pairing: I paired each family block "hub ascending with leaf descending" from the README tables. All of them closed up and verified, so the tables are right as written.
- run1.py:
  - Every base was verified as a growth placement, for J = 3..80 (excluding J ≡ 2 mod 4 except 6) and M = 1..7 (M ≥ 2 for J ≡ 3 mod  4 with J ≥ 7). That is 8 stems at M = 1.
  - Each base has seam (2J, J), except J = 3 with seam (5, 2) and J = 6 with seam (10, 4). Its hub shifts equal the full interval for odd J, and the punctured interval for even J.
  - U0 (c = J − q) held on all 2780 seams found.
  - The U3 bijections and π − σ = t held for every r < 400, full and punctured.
- run2.py: seams (5, 2) and (10, 4) hold for M ≤ 11. The J = 7 formula of Theorem 20.3 is a valid growth placement but has only the trivial seam (m, m), M = 1..5. This confirms the report's "no seam".
- run2.py also runs Theorem A over every size multiset up to these bounds:

| J | max size | built and verified | ineligible |
|---|---|---|---|
| 3 | 12 | 144 | 220 |
| 4 | 7 | 28 | 182 |
| 5 | 6 | 126 | 126 |
| 6 | 5 | 35 | 175 |
| 7 | 5 | 80 | 250 |
| 8 | 4 | 35 | 130 |
| 9 | 4 | 140 | 80 |
| 10 | 3 | 0 | 66 |
| 11 | 3 | 12 | 66 |
| 12 | 3 | 28 | 63 |
| 13 | 3 | 84 | 21 |

  - That is 712 vectors built and verified as growth placements, with per-hub sizes as predicted.
  - On every one of these multisets, "my builder succeeds" agreed exactly with the report's eligibility rule: parity condition, ranges, and minimum size.
- run3.py: the nesting condition U_j ⊂ U_{j+1} holds exactly when the claim says, for all ordered compositions (n_1..n_r) of every J ≤ 16.
  - For J odd, that is exactly one n_j odd (this includes an odd n_j at any position).
  - For J even, it is all n_j even.
- run3b.py: 120 random eligible vectors with J ≤ 44 and sizes ≤ 14, all verified.
- run4.py: U1 stress test. Bases were J = 3..8 (M = 1, 2, 3). Random hub multisets b with repeats, up to 6 of them, were tried. σ was found by brute force, giving 61 solvable cases.
  - Every result was a growth placement.
  - (p, τ) and (p + k, τ + k) were seams.
  - Every old seam survived, shifted by k above p.
  - Extra new seams can appear, for example (7, 4) and (8, 5) in one J = 3 case. That is harmless, since the report only claims survival.
- run5.py: U0 held on 1402 seams of Theorem A outputs, 175 of them with q > 0.
- I did not run the report's own long-range checks (J ≤ 61). My random checks reach J = 44 only.

WRITTEN ARGUMENTS

U0. Take a growth placement, which is graceful, so each length 1..m occurs once. Take a seam (p, τ).
- The edges with both ends in [0, p] are exactly those with upper end ≤ p. These are exactly those with length ≤ τ, so there are τ of them.
- The induced graph on [0, p] is a forest on p + 1 vertices, so it has p + 1 − τ components.
- Count the components directly. The vertices ≤ p are: the centre, all hubs, the q mids ≤ p, and some leaves.
  - A leaf ≤ p is attached to its hub, which is ≤ p.
  - A mid ≤ p joins the centre and its hub.
  - A mid > p cuts its hub off from the centre.
  - So there is 1 centre component plus J − q hub components, 1 + J − q in all.
- Hence τ = p − J + q, so c = p − τ = J − q. ∎

The report's proof skips the step "number of edges inside [0, p] equals τ". It needs that step, which uses the lengths being exactly 1..m.

U1, with the Seams part in full. Setup: (p, τ), c = p − τ, k blocks. Every edge has an endpoint ≤ p, because it meets the centre or a hub and all hubs are ≤ p. So every lower end is ≤ p. The "hubs whose mids are > p" hypothesis is used in the Growth step. Each sentence of Lengths and Growth follows.
- Lengths: an edge with upper end > p gains exactly k, since its lower end does not move. A new leaf has length p + π(i) − b_i = τ + c + π(i) − b_i = τ + σ(i).
- Growth: the map ℓ ↦ ℓ (ℓ ≤ τ), ℓ ↦ ℓ + k (ℓ > τ) is strictly increasing. A new leaf has length ≤ τ + k. Its hub's mid is > p, so that mid–hub edge has length > τ and now has length > τ + k.
- Seams. Let e_old be an old edge and e_new a new leaf edge. Let S' = (p', τ') be an old seam.
  1. (p, τ) is a seam of the result. Hubs are ≤ p. e_old with upper ≤ p is unchanged, with length ≤ τ. e_old with upper > p now has length > τ + k > τ. e_new has upper p + π > p and length τ + σ > τ. So the biconditional holds.
  2. (p + k, τ + k) is a seam. Hubs are ≤ p ≤ p + k. Edges with upper > p + k are the shifted old edges with old upper > p. These have lengths > τ + k. e_new has upper ≤ p + k, so it is excluded, and its length ≤ τ + k. Old edges with upper ≤ p have length ≤ τ, and are excluded from the "upper > p + k" side.
  3. Seam (p', τ') with p' < p. Since τ' counts edges with upper ≤ p', and p' < p, τ' ≤ τ. Old edges with upper ≤ p are unchanged. Old edges with upper > p are shifted: upper > p ≥ p' and length > τ + k > τ'. e_new has upper > p' and length > τ ≥ τ'. So (p', τ') is still a seam, with no shift.
  4. Seam (p', τ') with p' > p. Then τ' ≥ τ. Take (p' + k, τ' + k).
     - Hubs are ≤ p' ≤ p' + k.
     - Old edges with upper ≤ p are unchanged and have length ≤ τ ≤ τ' + k. They are not above p' + k either.
     - Old edges with upper > p are shifted by k in both upper end and length, so the old biconditional carries over.
     - e_new has upper ≤ p + k ≤ p' + k and length ≤ τ + k ≤ τ' + k. So e_new satisfies "not above, not longer".
  - So every other seam survives. The report only treats p' < p explicitly. The p' > p case needs τ' ≥ τ, symmetric to τ' ≤ τ.

U2. Every edge with upper end ≤ 2J is a first-leaf edge, so these are exactly the lengths 1..J. Every other edge has length > J, because lengths are distinct and 1..J are used. Hubs are ≤ 2J. Dealt leaves, mids and the other edges lie above 2J, as computed in 20.6 and 20.7. In 20.7 hub J has no first leaf, hub J + 1 has two, and the lengths 1..J are still exactly used. In 20.7 the dealt leaves of hub J start at 2J + 1. I computed them directly, and they are all > 2J. That gives seam (2J, J) with c = J. Note this argument is the simple one: no length-by-length case check is needed.
- J = 3, seam (5, 2): the only edges in [0, 5] are leaves 1 and 5, with lengths 2 and 1. Hubs 2, 3, 4 are ≤ 5. All other edges have length > 2, as the H-mid lengths are ≥ 3.
- J = 6, seam (10, 4): leaves ≤ 10 are 1 (hub 5, length 4), 2 (hub 3, length 1), 6 (hub 9, length 3), 10 (hub 8, length 2). Every other dealt leaf length is ≥ 5, and mid–hub lengths are ≥ 6M − 1 ≥ 5. Hubs are all ≤ 9.
- Hub shifts (hub − J) match the report:
  - J = 3: {−1, 0, 1} (full).
  - J = 6: ±1..±3, no 0 (punctured).
  - Family 1 (J ≡ 1 mod 4): [−k, k], full.
  - Family 2 (J ≡ 0 mod 4): [−k, k] ∖ {0}, punctured.
  - Family 3 (J ≡ 3 mod 4, J ≥ 7): [−k, k], full.
  - Family 4 (J ≡ 2 mod 4, J ≥ 10) is not an interval. For J = 10 the shifts are {−6, −4, −3, −2, 0, 1, 2, 3, 4, 5}, and J = 14, 18 are also not intervals. So the exclusion of J ≡ 2 mod 4, J ≥ 10 is correct for this method.

U3. Full [−r, r] (k = 2r + 1):
- t ≥ 0: σ = t + 1 ∈ [1, r + 1], π = 2t + 1 gives the odd numbers 1..2r + 1.
- t < 0: σ = t + 2r + 2 ∈ [r + 2, 2r + 1], π = 2t + 2r + 2 gives the even numbers 2..2r.
- The ranges are disjoint and fill [1, k]. π − σ = t in both cases.

Punctured (k = 2r):
- t > 0: σ = t ∈ [1, r], π = 2t gives the even numbers 2..2r.
- t < 0: σ = t + 2r + 1 ∈ [r + 1, 2r], π = 2t + 2r + 1 gives the odd numbers 1..2r − 1.
- Bijections with π − σ = t, as above.
This holds for all r by direct computation, and I checked r < 400.

THEOREM A.
- Hub sets (checked in run1): the shift sets are exactly those in the report. They agree with Theorem 20.8 for Families 1–3, with Theorem 20.3 for J = 3 and J = 6, and with Theorem 20.6/20.7.
- Nesting: if U_j is the punctured interval for even N_j and the full interval for odd N_j, then:
  - punctured ⊂ punctured and full ⊂ full always hold;
  - punctured N ⊂ full N' (N' odd) holds whenever N < N';
  - full N ⊄ punctured N', because 0 is in the first but not the second.
  - So nesting holds iff no odd N_j precedes an even one, that is, the even N_j all come first. In terms of n_j: all n_j are even when J is even, and exactly one n_j is odd when J is odd (J = N_r odd forces the count of odd n_j to be odd, and a second odd n_j would put an even N_j after an odd one). I verified this equivalence on all compositions for J ≤ 16.
- Telescoping: a hub whose shift lies in U_j ∖ U_{j−1} is in U_j, ..., U_{r−1} (the case U_r is the whole base set and gets no block). It gets v_r + Σ_{i=j}^{r−1}(v_i − v_{i+1}) = v_j. |U_j| = N_j and |U_j ∖ U_{j−1}| = n_j, as needed. Hub sizes from the machine runs match.
- Repeated insertions at one seam: after each insertion (p, τ) is still a seam with the same offset c = J (U1), and all hub labels b ≤ p are unchanged by the shift. So the next copy can be inserted at the same seam. Every hub's mid is > p throughout.
- Minimum size: J ≡ 3 mod 4 with J ≥ 7 needs v_r ≥ 2 because of Theorem 20.7's hypothesis M ≥ 2. The other bases accept M ≥ 1 (verified for J = 3, 6 and J ≡ 0, 1 mod 4). Machine runs agree: "ineligible" in my tables is exactly the eligibility rule.
- Exclusions: J = 2 (the report's own search shows failures), J ≡ 2 mod 4 with J ≥ 10 (non-interval Family 4 shifts), and odd J not allowed to carry two or more odd multiplicities.

WORDING FIXES NEEDED BEFORE "Proved"
1. Theorem A, "insert at the seam (2J, J)" is wrong for J = 3 and J = 6. The seam is (5, 2) for J = 3 and (10, 4) for J = 6. The offset is J in every case, which is all U1 uses. Suggested text: "at the seam of Lemma U2 (offset J)".
2. U0: add the step "the edges inside [0, p] number τ, because lengths 1..m occur once, so the forest has p + 1 − τ components".
3. U1: state the hypothesis that all mids of b_i are > p (you do say this) and add "every lower end is ≤ p" before the length claim. Write out the Seams cases, including p' > p with τ' ≥ τ. The report only mentions p' < p.
4. U2: replace the per-case check with: "the first leaves use lengths 1..J, so all other edges have length > J". That also covers Theorem 20.7, where hub J has no first leaf.
5. Theorem A: "at most one n_j odd when J is odd" should say exactly one (the sum is odd). State "nesting holds iff even N_j precede odd N_j" with the one-line reason above. Remove "(2J, J)" per fix 1.
6. "What was found" bullet 1: "For odd J this covers every vector with at most two distinct sizes" is unqualified. It fails the minimum-size rule at J ≡ 3 (mod 4), J ≥ 7, where a size of 1 is not covered. Add that condition.
7. "Checked against the definition" / U2 "J ≤ 79 and M ≤ 7": my run1 reproduced the base check up to J = 80 independently. The report's own random run goes to J ≤ 61 and mine to J ≤ 44 (sizes ≤ 14). That is consistent but not a replication of the J ≤ 61 range.
8. The status line should drop "not refereed" and read "Proved" only once these are fixed.
9. The "Proved" in README also needs the novelty/literature caveat the README already has for the §20 family: the report has no literature check for the unequal banana placements.
