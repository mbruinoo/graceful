# Brief: referee A for Theorem 15 (bounded degree, all stretches at least (ln N)³, any proportion)

1 Jan 2027 UTC, acting helm. Model: Sonnet (first pass, with own programs). The deciding read by the stronger model follows at once if it stands.

**Claim:** [`notes/proofs/unequal_B.md`](../proofs/unequal_B.md) §6. It would be the widest theorem of the notebook: no condition on how unequal the stretches are. It uses §§3 and 4 of the same page (first part T₁, families, loans), which are changed against [`UNEQUAL.md`](../../src/blurred/UNEQUAL.md) and wait for a reader too. **Proved**, taken as given: [`below_root_B.md`](../proofs/below_root_B.md) §§1–7, `spread_B`, `weave_B`. The older pages are not needed.

**In this order.**
1. **The one-row end (6.1, 6.2).** The count: lengths 1, …, q left; the Skolem table for every q = (3^k−1)/2; the second part starting from a row of w joined in q pairs: its own places, the plain stage after it, the free position as leaf z, rows 5.1 with a = 0, b = d−2 from there; the turning over; that every place and every number occurs once in the whole. Build this end by your own program for w = 27, 81, 243 with several branch nodes.
2. **Sides (P).** Colours of the nodes; stretches with both ends in T₁ (must they have an even number of short edges, and do they?), both in T₂, one in each; special pieces of T₂ with a short edge; the side of row R; the number s.
3. **Short stretches (6.3),** σ = 0 and 1, all ranges of μ, where the rows stand, and that exactly the wanted number of caps is used. **Lenders (6.4),** step 1 and the last family; halves; gifts do not run out; strands.
4. **T₁ is the side with B/2 branch nodes:** §4 with u₁ from B₁ (supply (c), heights, (b)); nothing there uses the second part; T₁ may have all branch nodes, T₂ only a leaf; T₂ may have no branch node at all.
5. **Constants (6.2):** R ≥ 10⁶h from the stated lengths; small m; Δ large.
6. Then §§3 and 4 for themselves (Theorem 13), and §2 (Theorem 14: identity, inequality (II), Lemma 16, §2.4), which has a new proof.

**Own whole trees** with own final check: a few trees like Y (bare long legs on a small core), and some with branch nodes in both parts. Do not run the page's programs before your verdict. Runs of about a minute, in parallel.

**Report** `tools/meet/referee/past_the_wall_A.md`: for 15, 13 (B), 13 (A), 14: *stands / stands with these words / breaks at*, with the smallest case.
