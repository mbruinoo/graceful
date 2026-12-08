<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Verdict: no gap.** Theorem CH, as stated in transfer2/PROOF.txt, is complete and correct for all sizes, given the band lemma in arms/PROOF.txt §1. I found no error in either file and no correction is needed to the mathematics. Two small wording points are at the end.

**Statement checked.** Let T have diameter 4 and an odd-degree centre c at label 0, with d = 2p+1 and s_t as in §0. Take any pools P_0 = W, with P_{t+1} ⊆ P_t symmetric about (s_t+s_{t+1})/2 and P_k = ∅. Let K_t = P_t \ P_{t+1}, and let each z ∈ K_t hang on s_t. Then:
- Removing the band leaves in non-decreasing K(z) = |r_z − (n−τ_z)/2|, with ties broken arbitrarily, is a valid Lemma LR removal at every step.
- The star on c at 0 with leaves 1..d remains, and it is nested.

**Lemma by lemma.**
- **Z(a):** correct. The reflection about (s_t+s_{t+1})/2 swaps lengths measured from s_{t+1} with lengths measured from s_t. Lengths from s_t are distinct because W lies strictly on one side of s_t: s_t > n−p−1 for even t, and s_t ≤ p for odd t.
- **Z(b):** correct, including t = 0 with s_{−1} = 0. I re-derived it with the side sign σ. The centre is |s_t − s_{t−1}|/2 = (n−t)/2 for both parities.
- **S:** correct. It needs 1 ≤ t+1 ≤ k−1, so that R_{t+1} is the length set of a passed pool, and that is exactly what the proof assumes.
- **R:** correct. S is applied j ≤ b−a−1 times. The chain R_{b−j} ⊆ R_{a+1} holds because b−j ≥ a+1, and r_z ∉ R_{a+1} by Z(a). Taking r_z > y gives r_z ≥ y+b−a.
- **Position formulas and (P):** correct, including the integrality of μ.
- **§3 (i) and (ii):** correct, and the signs are right. In (i), r_v − r_{v'} ≥ Δτ > Δτ/2 forces v' < v. In (ii), w' − w ≥ Δτ/2 > 0.
- **4a (pivot rule):** correct. The product (w−v)(r_w−r_v) = a² − b² with a = r_v − Z_μ and b = r_w − Z_μ. No tie is possible because a+b = v−w ≠ 0 and a ≠ b.
- **4b:** correct.
  - I re-derived the offsets: r_e − Z_α = A − (μ−α)/2 and r_l − Z_β = B + (β−μ)/2.
  - The two factors are (A−B−(β−α)/2) and (A+B−1/2), as written.
  - A+B is a nonzero integer, so its sign decides the second factor.
  - If r_e > r_l, Lemma R gives A−B ≥ β−α > (β−α)/2, so both products have the same sign. If r_e < r_l, both are negative.
  - So K(l) < K(e) iff |B| < |A|.
- **Ties:** r − Z_τ lies in Z + (n−τ)/2. A B-leaf and a T-leaf have τ of opposite parity, so their K values can never be equal, and ties occur only within one type.
- **Orientation of band lemma (e):** correct.
  - For a B-leaf v and a T-leaf w, P(v|w) = (X ⇔ r_w > r_v) with X = [w < v].
  - So w must precede v iff X agrees with [r_w < r_v], i.e. iff (w−v)(r_w−r_v) > 0. This is exactly how §4 uses it.
  - The B–B and T–T cases give "position order = length order" and "position order = reverse length order", which is how §3 uses them.
- **Band lemma hypotheses:**
  - The c-neighbours occupy 1..p and n−p..n, and every arm leaf lies in W = [p+1, n−p−1].
  - Centre leaves are c-neighbours, so their edges are c-edges and are covered by band lemma (b).
  - Lemma LR is an "iff" in the README, so removal needs only that sufficiency direction.
  - Band lemma (d) holds: positions and the order of lengths are preserved, and the blocks stay blocks.
  - The final star is nested, so Lemma IC (iii) applies.
- **Build:** the ordering argument is sound. When v comes off, every other-type band leaf still present has larger K, so P(v|w) holds. Same-type leaves never block.

**Independent test** (written from the definition, not reusing chain.py or tlib.py): `/home/user/graceful/src/attack2/explore/referee_CH_B/refcheck.py`, with the coverage count in `cov.py` in the same directory. It builds a chain from §0 and then does the following:
- It checks gracefulness of the labelling.
- It checks Lemmas Z(a), Z(b), S and R directly on the pools.
- It checks the band-placement hypotheses.
- It checks the position identity (P) and the pivot sign.
- It checks, for every pair of leaves, "P(v|w) fails iff K(w) < K(v)" for opposite types, "same-type pairs never block", and "no K ties across types". The P relation is taken from the bracket-covering definition, not from the formulas.
- It removes the leaves in K order with labels compacted, checks the placement is graceful after every removal, and checks the end state is the star 1..d. Ties are broken randomly, with 2 to 3 seeds per chain.

Results:
- **Exhaustive:** every chain for every p and k, at all n = 1..16 (5,200 chains), 0 failures.
- **Random:** about 4,500 chains at 20–200 vertices (about 61,000 leaves in the 1,500-chain main run), 0 failures. The kept-set strategies were min (everything at the first arm), max pass, random subsets, few-orbit and big-orbit passes.
- **Coverage:** in a 3,000-chain run, 2,036 had an arm with an empty kept set, 879 kept everything at one arm, and 2,020 had both B and T leaves.
- **Power:** wrong orders do fail. Reverse-K and random orders still passed in only about 30% of chains, mostly the trivial ones with a single leaf type.

**Wording points (not mathematical gaps):**
1. PROOF.txt Lemma S says "1 <= t+1 <= k-1". It should also say that this is what makes P_{t+1} a passed pool, so that Z(b) applies. The text already implies this.
2. The "Checked on 42179 pairs" remark in 4a is fine. The pair claim is also verified here for all leaf pairs.

Scope: G1 (that Hrnciar–Haviar's labelling lies in this chain class), G2, G3 and G5 are scope or novelty items. The theorem does not depend on them. No files were committed. The only new files are in `src/attack2/explore/referee_CH_B/`.
