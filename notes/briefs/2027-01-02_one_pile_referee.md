# Brief: referee A for one giant pile (Theorem OP)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for the nodes that are not leaves, every large tree. Model: Sonnet (first hostile read). Two to three hours. Fresh session.

**Attack** Theorems 1 and 2 of [`zero_one_pile.md`](../zero_one_pile.md) (together: Theorem OP). Read first [Theorem F](../proofs/few_nonleaves_number_B.md) §2 and [Theorem Z](../proofs/theoremZ_B.md), both Proved, which it changes.

Weakest first:

1. **Lemma 1**, a list of changes to F's Lemma 1: one list of paths for many trees; the order of choices (cuts first, then heads and debts); "F = 2^200 s gives room"; root numbers fixed late; forests with no long path. Write out the order for a small forest and look for a circle.
2. **Theorem 1**: Theorem Z's induction re-read with "even branch" for "leaf". Go through Z's cases one by one. The cases with v odd and N odd (two blocks of consecutive numbers). Where does Z use that the rest is fixed?
3. Lemma 2 (two even branches at any number): smallest cases by hand, the same numbers never twice.
4. Lemma 3 (an absorber) and Lemma 4: identities, signs, z and u with the same size; u itself a pile leaf, or p.
5. Theorem 2: the start; the bound u at most N/4; absorbers that share nodes.
6. Exact search at small sizes of its statements: v next to p and at distance 2 and 3, with and without an absorber; say from which size of pile on it holds.

For each: sound, mended (with the mend), or broken. **Ends the attempt:** a broken item without a mend, or a counterexample family. Programs of your own before opening theirs; no random retries where the page gives a list.

**Report** `tools/meet/referee/theoremOP_A.md`: verdict first. A fifth for your own lead.
