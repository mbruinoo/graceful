# Brief: reader B for Theorem 11 (every stretch long, any number of leaves)

31 Dec 2026, acting helm. Model: the stronger one, and the same session that wrote [`weave_B.md`](../proofs/weave_B.md): it knows the rows, is neither writer nor referee of Theorem 11, and is asked for the deciding clean proof.

**Target served.** Large trees with middling numbers of leaves: between [Theorem V](../proofs/vanishing_B.md) (at least n^(1−c) leaves) and trees with very few. A smallest piece in the sense of `notes/target.md`: the tree in which every bare stretch is long.

**Claim.** [`SPREAD.md`](../../src/blurred/SPREAD.md): degrees at most Δ, every stretch at least C·√n·ln n, then an α-labelling. [Referee A](../../tools/meet/referee/sorting_A.md): Lemma 12 stands; Theorem 11 breaks as written (rows of Lemma 13 make an arc longer than a stretch); A's mend: no Lemma 13, s < w rows of type 5.3, each joining the two shortest arcs, so every arc at most 30h. A built whole trees with the mend, narrower than the text.

**Write** `notes/proofs/spread_B.md`: a complete proof, quoting `weave_B.md` §§1–5 (rows, fan, turning, special rows) and writing out everything else, in particular
1. Lemma 12 (fast sorting) in full;
2. A's mend: is the bound 30h right through the special rows too (arcs used by branch nodes and leaves, the greedy choice "two shortest", at least w/7+1 arcs left)?
3. the shares and passing on (`WEAVE.md` §6, which `weave_B.md` does not cover), with every constant in order, for few leaves as well as many; the caps counted in a share have different lengths;
4. the end: it is the given tree.

**Your own lead, please try it:** with your rows 5.1 and 5.2 (own leaves at q±δ) no k ≥ Δ+2 is needed, only w a constant times L. **Does the bound on the degrees disappear?** Then: *there is an absolute C such that every tree with n nodes and every stretch at least C·√n·ln n has an α-labelling.* If it works, make that the theorem. Lemma 3's giving of leaves by sides is needed for all special nodes at once then; the count with z₂ left out must be redone. If it fails, say where and prove the version with Δ.

**Ends the attempt:** a step that neither the text nor a repair of your own carries; then give the smallest case.

**Prior work (statements only; take no steps from the unchecked ones).**
* Zhang, hexagon 2612.06107v1, 22 Dec 2026: N at least about ℓ^50001 in the number ℓ of leaves, any stretches, any degrees. Does not contain Theorem 11. Not checked by us.
* Younso, hexagon 2612.01478v1, Theorem 2: a central tree and any number of outer trees, all of bounded order, joined by long paths whose lengths differ by at most about 1/80 of the shortest: graceful. Overlaps for nearly equal spiders; no bound on the number of paths there.
* Younso, hexagon 2612.01789v4: claims every large tree. Not checked by us.
* Kotzig 1973, Theorem 6 (one long edge). Bahls, Lake, Wertheim 2010 (nearly equal legs). Alon, Chung, Graham 1994 (parallel sorting on products).
* A search in OpenAlex, on the web and in our notes for "every edge replaced by a long path, any number of leaves" found nothing else (31 Dec).

**Machine first, then by hand:** say which computations the proof rests on; A gives a hand argument for the 8 steps of Lemma 12.

**Check:** own final check on two or three whole trees is enough (A's programs may be read after you have your proof). Runs of a minute or so. State the result in the field's idiom, prior work in one paragraph. About a fifth of the unit for a lead of your own.

**After you:** one fresh reader reads `weave_B.md` and `spread_B.md` together.
