# Brief: referee A for Theorem 12 (stretches of polylogarithmic length)

31 Dec 2026, acting helm. Model: Sonnet (the frame is Proved; the new steps are finite tables and counts that own programs can attack). The deciding read by the stronger model comes after.

**Target served.** Large trees of bounded degree: with [Theorem V](../proofs/vanishing_B.md) this would settle all of them whose stretches are not too unequal.

**Claim.** [`src/blurred/BELOW_ROOT.md`](../../src/blurred/BELOW_ROOT.md), Theorem 12 and the Corollary. It stands on [`weave_B.md`](../proofs/weave_B.md) and [`spread_B.md`](../proofs/spread_B.md) (**Proved**: take as given) and, for the Corollary, on Theorem V (**Proved**).

**Attack, in this order.**
1. **Lemma 15** by hand and by your own program, u = 27, 81, 243, every degree from 3 up, cases O and X, both parities of a; sums, degrees, balance at the end, where each strand goes, the last leaf's strand, no two special nodes in one piece. (The text asks for u ≥ 81Δ; see from where it is true.)
2. **Lemma 14:** g copies start at a row of g·u₀ in balance, for rows 5.1, 5.2, 5.3 and Lemma 15. With g copies of case X: do the leaves at the front of the next row do any harm to the copies?
3. **Supply (§4):** enough branch nodes of one degree and one side, and enough leaves of one side, for both parts, down to the last step. Smallest trees: m near its least for given Δ and w/u; all branch nodes of degree Δ; all leaves on one side. After the choice, what is left must obey (leaves) = 1+Σ(d−2): with z₂ and the second part's nodes away. What if no branch node is left for the first part, or no leaf?
4. **The second part now has branch nodes.** Its side (W§7's parity), its pieces turned over, stretches with both ends below, stretches with ends in different parts: is everything that `spread_B` §§4–6 says about "the two strands from above" said again rightly? Can a cycle or a separate component close at row R?
5. **Heights and constants** (§§3–5), 2k+4 rows for s, arcs of length at most 8h with 2g different arcs in one row.
6. **Tracks (§6):** stages P only from row t+K on; does the *side* or the number of stages ever ask for another stage? 4g positions different; several exchanges at one height.
7. **The Corollary:** both cases. The first text said "any tree of bounded degree with every edge replaced by a path of ℓ ≥ 1 edges"; that is wrong for ℓ = 1 (a base tree with nodes of two neighbours has unequal stretches), and is corrected: the base tree must have no node with exactly two neighbours. Check the corrected line.

**Own check:** upper parts by your own program; one whole tree with own final check if it is quick. Do not run the page's programs before your verdict (the full run takes about half an hour; not needed). Runs of about a minute, parts in parallel.

**Report** `tools/meet/referee/below_root_A.md`: for Lemma 14, Lemma 15, Theorem 12, Corollary: *stands / stands with these words / breaks at*, with the smallest case.
