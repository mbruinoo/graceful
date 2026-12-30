# Referee A: BOUND.md section 9 (Theorems C, D) and section 8 (30 Dec 2026)

**Verdict: stands.** One sign slip and two sentences worth adding; none changes a step, a constant or a statement.
Model: Sonnet, first pass. `check_two.py` and `check_hall.py` were not read or run.

## Checked by hand
* Definitions against step B section 1: length = top minus bottom; I is coloured top, so v, w are bottom, with lengths y − z and y − z − h. The sum condition Σ(2z + h) ≡ 2Σ y N_y − Σ l M_l is right, and equals step B's (C) with δ = 2.
* Counting (section 2): with L < n/9 at most 6L < 2n/3 nodes are not good; a good node has at most two same-colour nodes at distance 2; so q ≥ n/18.
* Merging: T\* is a tree with n − 2q nodes; its m − 2q edges are exactly the edges of T away from I, so their lengths are uniform and independent (shifted by constants). Merged nodes are distinct, so n_{z,h} is binomial.
* Probability of (C) is exactly 1/k: coefficient −8 on a merged node, −1 or −3 on a leaf.
* Flatness (terms in {0,1,2}, variance at most (n+q)/k), Chernoff for patterns, s, a, b: correct.
* Steps 5, 6: parity set J, moves (each l needs at most 8 copies, at least 10 are there), t₁ < 5k, the even-k parity, exactly one m: correct. Also for k = 2, where the top of {0,1} is a chosen label.
* Steps 7, 8: both Chatterjee exponents are at least 2 ln 8k; class sizes and zero sums, EGZ, Hall, and the final counts add up.
* Section 8 (Theorem B): Bernstein, the flat part, matching, (C), leftovers: correct. The 180ck ln(8k²) term is exactly what step 1 needs.
* Theorem D and c = k − 1: the two leaf cases are complementary; the corollary's delete-k-leaves step applies.

## Repairs
1. Step 6: "2Z ≡ 2Σ z_u − n₁ + t₁" should read "+ n₁ − t₁". Harmless, since t₁ ≡ n₁ (mod k).
2. Step 5 or 6: say that each pair carries its top and type as labels (for k = 2 the set {l, l−1} does not determine the top).
3. Step 7 uses d ≥ t₁: true since d ≥ 6k. One clause.

## Programs (`work_bound_sec9new/`)
* `run.py`, own implementation of both constructions on actual trees at the theorems' own smallest sizes, whole labelling recounted.
  Theorem C: k = 2 to 5, n from 2.9·10⁶ to 1.0·10⁷; paths, subdivided binary trees (paths of 5 and 9 nodes), random long chains. All finish; each time exactly one m.
  Theorem B: k = 2 to 7, n from 6.8·10⁵ to 3.6·10⁶; c = k − 1 leaves per node, leaves just over n/9, random. All finish.
  Sampled trees, one numbering each; not a check of the probability bounds themselves. The observed demand/supply ratios are far below the proof's.
  (A first run with paths of 4 nodes and a first "random" generator broke the hypotheses and were stopped by the script's own assertions.)
* `check_lemmas.py`: steps 5, 6 on random data obeying (C), k = 2 to 15; the constants of sections 8 and 9 for every k ≤ 200000 and powers of ten to 10¹⁵.
  The tightest inequality is class-0 supply in section 9 step 7: demand/supply at most 0.86, so 3·10⁵ has little slack but is enough.

Chatterjee's Proposition 1.1 is used as remembered; the paper was not opened in this pass.
