<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BU verdict: no gap found.** I checked every line of `src/attack2/explore/referee_even_BT/PROOF_even.txt`. For even k = 2p, every β ≥ 1 and s ≥ 1, the band placement it gives for F(β,s,k) is graceful, puts c at 0, and is buildable. I found no mathematical gap. My own checker agrees in every case I ran.

**Hand check, section by section**
- **§0 labels.** The band runs from p+1 to p+sk, and p+sk+1 = m−p, so the top block m−p..m has q = p+1 labels. Every label 0..m is used once, and each of the 2p arm vertices gets exactly one leaf per copy, so s leaves each.
- **§1 lengths.** I recomputed both formulas:
  - T-leaf: λ = (s−j)k + 2 − 2t for t = 1..p. These are exactly the p even values of J_{s−1−j}; since k is even, hk is even.
  - B-leaf: λ = (j−1)k + 2t − 1 for t = p+1..2p. These are exactly the p odd values of J_j. The smallest is λ = 1 (at j = 0, t = p+1).
  - Over all copies the blocks J_0..J_{s−1} are each covered once, so the band lengths are p+1..m−q. With the c-edges {1..p} ∪ {m−p..m}, every length 1..m appears once: graceful.
- **§2 band-lemma hypotheses** (PROOF.txt §1). They are met:
  - The neighbours of c are exactly 1..p and m−q+1..m, and every other vertex is a band leaf joined to a neighbour of c.
  - The centre leaf at m−p is a top-block vertex with no leaves. Facts (a)–(f) never need a top vertex to carry a leaf: (b) only uses that top c-edges have length ≥ m−p, which exceeds every band length (at most m−p−1).
  - I re-derived (e) for the B,B, T,T and B,T pairs.
  - The star left at the end is nested, so Lemma IC (iii) applies.
- **§3 conditions (i) and (ii).** Both are correct, inside a copy and across copies.
- **§4 the chain condition.**
  - The formulas are right: A = (j+1)p, L = (s−1−j)p + c with 0 ≤ c ≤ p (in fact 1 ≤ c ≤ p), and I(v) = (min(A,L), max(A,L)].
  - The nesting test |c₁−c₂| ≤ |D₁−D₂| is the correct one: centre difference (c₁−c₂)/2 against half-length difference (D₁−D₂)/2.
  - The D formula is right for e ≥ 1 and for e ≤ 0.
  - Every case holds: same j; both e ≥ 1; both e ≤ 0; mixed signs with e₁+e₂ = 0, ≥ 2 and ≤ −2 (e₁+e₂ is even because e₁ ≡ e₂ mod 2).
  - An empty I(v) (A = L) is contained in every other set, so the sets form a chain.
- **§5 removal order.**
  - When v_a is removed, exactly I(v_a) is gone among the T-leaves.
  - When a T-leaf t in I(v_a) \ I(v_{a−1}) is removed, t lies in I(v_b) for every B-leaf v_b still present (because the sets form a chain), so P(t|v_b) holds by (e).
  - T,T and B,B pairs never block, by (i) and (ii).
- **Small cases.** p = 1 (k = 2) works: the top block is {m−1, m}, with the centre leaf at m−1. s = 1 works: for k = 2, edges 0–1, 0–4, 0–5, 5–2, 1–3 give lengths 1, 4, 5, 3, 2. The k = 2, s = 2 example in §0 checks out.
- **§6, β > 1.** At gap m+1 nothing crosses, so r = m+1 and the new leaf hangs on g − r = 0 (Lemma IC (i)). No label moves, c stays at 0, and the insertion words concatenate, so the placement stays buildable. Final m = (s+1)k + β, which is the correct edge count.

**Computation** (`src/attack2/explore/referee_even_BU/check_bu.py`, written from the definitions with no code from other directories)
- **What it does.** Removals are literal: delete the label, shift the labels above it down by one, and recompute every length. It does not use Lemma LR or the band lemma to decide removability. It checks:
  - graceful, a tree, exactly the shape F(β,s,k), c at 0;
  - both λ formulas and their parity and J-block claims;
  - the band lengths are p+1..m−q;
  - A and L counted directly from the placement, against the formulas, with 0 ≤ c ≤ p;
  - I(v) from the pairwise definition equals the interval (min, max];
  - c-edges and B–B pairs are on the correct side;
  - the I(v) form a chain;
  - the explicit §5 order works when replayed with literal removals, the remainder is a star at 0 with 2p+1 leaves, and that star then peels literally;
  - for β > 1, peeling the top leaves gives back the β = 1 placement exactly.
- `python3 check_bu.py algebra` — the integer sets (min(A,L), max(A,L)] are pairwise comparable for every p ≤ 12, s ≤ 14, j and c in 0..p: 830,270 pairs, all comparable.
- `python3 check_bu.py sweep` — β = 1..4, s = 1..6, even k = 2..16: 192 cases, all pass. Where m ≤ 60, a greedy literal peel down to one bracket also succeeds.
- `python3 check_bu.py large` — these six cases all pass:

  | β | s | k | m |
  |---|---|---|---|
  | 1 | 1 | 60 | 121 |
  | 2 | 3 | 40 | 162 |
  | 1 | 7 | 24 | 193 |
  | 5 | 2 | 30 | 95 |
  | 1 | 12 | 10 | 131 |
  | 3 | 1 | 100 | 203 |

  The proof checks also pass at s = 2, k = 200.
- **Control.** With the centre leaf moved to m (T_τ at m−p+τ−1), the placement is not graceful at s = 2, k = 4, so the checker does catch a wrong placement.

**Cosmetic points (no step affected)**
1. The file is BT's referee report with the proof written inside it, and it opens with BT's verdict. The README's citation should make clear which text is the argument.
2. The letter c means both the centre vertex and the count in L (BT flags this in §7).
3. Writing "c of the p evens" is correct as stated, but c is in fact always ≥ 1.

**Status.** With BT and BU both finding no gap, the even-k, c-at-0 claim meets the two-referee requirement for **Proved**. README §15 still lists it as a Conjecture, so that line needs updating (I did not edit it).

I edited no other files and made no commits. The only new file is `/home/user/graceful/src/attack2/explore/referee_even_BU/check_bu.py`.
