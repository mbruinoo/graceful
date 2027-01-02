# Brief: referee A for Theorem N (few leaves, 0 on a named node)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree. Model: Sonnet (first hostile read; the deciding read, reader B, will be the stronger one). Two hours or so.

**Attack** [`zero_few_leaves.md`](../zero_few_leaves.md) (called Theorem F there until today; renamed N, as [Theorem F](../proofs/few_nonleaves_number_B.md) is something else). Read [Theorem L, reader B's text](../proofs/long_stretches_number_B.md) first: N changes it, and is only as good as the places where it says "as in L".

The writer's own weak points, then mine:

1. §5, the special edge. Derive the counts yourself: marks 2k−1, edges n₁−k, sums 0 … n₁−k−1, (I4′). Is the outer opening with its 2s₀−1 marks really one that L's passes accept, and does W stay constant from half the height of the special edge on?
2. §5.1, §5.3: a round uses only the state. Prove it or break it. Does r² = V + C hold with exceptions in place? Whole numbers and parity for both parities of N.
3. §5.4, §5.5: the node i is joined already. Is every other inner mark joined once, are all lengths used once, and can no cycle be left?
4. §4: W just above P₀, at the squares, and the claim that a hanging edge never lowers W. Recompute one example by hand.
5. §2: the order of the constants. For each of L's lemmas that is quoted: which inequality between H, D₀, D, B₀, h₀ does its proof use, and does it hold in the new order?
6. §3: trees that fit neither start: v next to a leaf on a single way; x far from v; connections shorter than the zigzag; v a branch node with only short stretches but one; the whole tree a path.
7. Regime I, "the inner piece is one that does not contain v": does one always exist whose connection survives the low part?
8. The leaf rule as used in the answer, and the example that Fails.

Write your own program for what can be counted (items 1, 2, 3); do not run the writer's first. Say for each item: sound, mended (with the mend), or broken.

**Ends the attempt:** a broken item without a mend, or an inner node of a tree with few leaves that cannot carry 0.

**Report** `tools/meet/referee/theoremN_A.md`: verdict first. A fifth for your own lead.
