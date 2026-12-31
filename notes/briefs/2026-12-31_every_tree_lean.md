# Brief: every tree is nearly graceful, in Lean (31 Dec 2026)
**Model:** the Lean writer of `lean/Nearly/` (same session). Six hours. **Serves:** the target; the statement holds for every tree with no condition, so it is the one an outsider will ask about first.
**Prior-work hits:** section 5 of [`every_tree_B_31dec.md`](../proofs/every_tree_B_31dec.md); `lean/Nearly/Order.lean` (length, counting), `lean/Cordial/` (cutting a tree into pieces, if usable).
**Statement:** every finite tree on n nodes has a one-to-one numbering by 0..n−1 with: for every k from 1 to n−1, the k-th shortest edge has length within 4√n of k (as counts: at most k−1 edges of length < k − E, at least min(k, n−1) of length ≤ k + E, with 16n in place of the root: E² ≤ 16n). A weaker constant is fine if it saves a day; say which.
**Route:** reader B's sections 1 to 3. The left/right choice by pairs and the order of pieces are both greedy.
**Ends:** the theorem with the three standard axioms and an own-words challenge file, or the lemma that resists. Write in `lean/Nearly/Every*.lean`.
