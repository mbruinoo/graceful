# Brief: referee A for Theorem G (many piles, 0 on a named node)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree, last case. Model: Sonnet (first hostile read; the deciding read will be the stronger one). Two to three hours. Fresh session.

**Attack** Theorem G in [`zero_piles_linear.md`](../zero_piles_linear.md), §§1 to 5. (Theorem P′, §6, is not yours.) Read [Theorem F](../proofs/few_nonleaves_number_B.md) first, which is Proved: G changes it.

Weakest first, by the writer and by me:

1. §3, "sites next to the start": is every tree covered? The zigzag Q, its last node y, the free shift, the spare at g. What if y's leaves are needed by the spare, or v is itself a site, or the start meets a second site?
2. §3, table of W and starts: is every W there, with a spare that exists? Smallest trees around v first: v of degree 2, w of degree 2, all neighbours of v leaves but one. Your own enumeration, without opening `starts.py`.
3. §4 (c), the parity count: redo it. Does it survive conversions whose output or input falls outside the free range? And (d): a giant pile at a loose site, used up by blocks in all four remainders together.
4. §5 point 1: the choice of sites without an upper bound for a pile. Where does F use that bound? Look at every place.
5. §5 point 3: F's table of ranges with "high start node on place g" for w; suppliers mod 480; the order of the constants.
6. §5 point 4: four remainders, conversions with their own random share.
7. The statement: "all piles but the k₀ largest together at least C·q leaves, then every node that is no leaf": try to break it with small numbers in place of k₀ and C, by exact search near D(a,b) (for example D(a,b) with one or two small piles elsewhere).

For each: sound, mended (with the mend), or broken. **Ends the attempt:** a broken item without a mend, or a counterexample family.

**Report** `tools/meet/referee/theoremG_A.md`: verdict first. A fifth for your own lead.
