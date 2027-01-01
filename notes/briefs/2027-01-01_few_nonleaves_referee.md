# Brief: referee A for nearly all leaves with a number

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1: the last of three cases. Model: the stronger one, a new session.

**Attack** [`few_nonleaves_number.md`](../proofs/few_nonleaves_number.md): Theorem F, n ≥ 10^400·q. Press §§5.3, 5.5, 2.6, 6.3, and §5.3 above all, since no program has run it. Then:

1. *Averaging (§5.5)* is the new step, in place of rounding for each type of component. Is every component placed whole, and is every load held at once, for the largest component and for very many equal ones?
2. *Small truth:* write Lemma 1 (one pile) and Lemma 2 (two piles) again from the text alone, and run them on trees of your own choice, with the constants as small as they still work.
3. *Extreme trees:* q = 1, 2, 3; all leaves at two nodes; equal piles at all q nodes; one pile just under each threshold of §4; a path as the tree of non-leaves; a star as that tree.
4. *Folz §§9 to 12* (read only, nothing run or copied): is a condition there that is missing here? *Liu* ([arXiv:2612.24069](https://arxiv.org/abs/2612.24069), Theorem 1.1, n ≥ 10^1500·q): same statement with a larger number; does Liu meet a difficulty that this page passes over in silence?

**Report** `tools/meet/referee/few_nonleaves_A.md`: verdict first; what to repair; a line per section.
