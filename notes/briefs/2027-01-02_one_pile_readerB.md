# Brief: reader B for one giant pile (Theorem OP)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for the nodes that are not leaves, every large tree. Model: the stronger one (the deciding read, and Lemma 1 has to be written anew). Up to four hours. Fresh session: not the writer, not referee A.

**Write** `notes/proofs/theoremOP_B.md`: the clean, complete, corrected proof of Theorems 1 and 2 of [`zero_one_pile.md`](../zero_one_pile.md), after [referee A](../../tools/meet/referee/theoremOP_A.md). It counts only if your own check of every step passes.

1. **Lemma 1 first, in full**, not as a list of changes: statement with free roots; first head always the same number, whatever the root; no second filling; the order of all choices as one numbered list; the counts, with constants. Begin with the referee's mends (b) and (c), including their counts. They are outlines: check them, do not trust them. If one fails, say so at once. What is used from [Theorem F](../proofs/few_nonleaves_number_B.md) may be quoted by section, if it is used exactly as stated there.
2. Lemmas 2 to 5 with every size condition (Lemma 4, content 2: a₁ small enough that 2z+u < 2y).
3. Theorem 1: [Theorem Z](../proofs/theoremZ_B.md)'s cases re-read, each written down.
4. Theorem 2 and the corollary.
5. State Lemma 1 so that others can use it: [two piles](../zero_two_piles.md) §10 and the repair for three piles want it with several starting nodes and with the free numbers confined to given ranges. Say what it gives there, if anything, for nothing extra.
6. **Machine first, then by hand:** say which computations remain machine-only (the 82 rows), with two programs.
7. A small program that carries out Lemma 1 at honest sizes (real N, a constant times s), without retries: nothing so far tests it.

Mark everything that is new against the two pages, so that a fresh reader can go straight there.

**Ends the attempt:** Lemma 1 cannot be had at linear size. Then give the best size that can.

A fifth for your own lead. Units share a machine: stop only processes you started, by process id.
