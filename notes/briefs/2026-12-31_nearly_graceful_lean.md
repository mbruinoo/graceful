# Brief: Theorem A in Lean (31 Dec 2026)
**Model:** Sonnet, the writer of `lean/Cordial/` if alive. Three hours. **Serves:** the headline statement of the new line, small enough to be checked whole.
**Prior-work hits:** proof [`exact_blocks_B`](../proofs/exact_blocks_B_31dec.md) sections 1 and 2; set-up and rules in [`lean/STATEMENTS.md`](../../lean/STATEMENTS.md).
State from Mathlib's definitions only: for a finite tree on n nodes with every degree at most D (D ≥ 3) there is a bijection f to 0..n−1 such that, for every k from 1 to n−1, the number of edges with |f u − f v| ≤ k−1 is at most k−1 and the number with length ≤ k−1+w is at least min(k, n−1), w = (D−2)·log₂ n + D − 1 (the easy bound). First the version for any growing order with w the largest cut; then the order.
No sorry, no native_decide, three standard axioms. Add a control showing that the statement is not empty (the path: error 0). Output `lean/Nearly/`, entry in STATEMENTS.md with a plain-words reading.
