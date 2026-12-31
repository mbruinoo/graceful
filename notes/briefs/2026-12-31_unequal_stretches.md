# Brief: bounded degree, stretches of very different lengths

31 Dec 2026, acting helm. Model: the stronger one, the session of the reader B of Theorem 12 (it found the leads and holds the construction; no known route).

**Target served.** Large trees of bounded degree. **Proved** so far: [Theorem V](../proofs/vanishing_B.md) (at least n^(1−c) leaves) and [Theorem 12](../proofs/below_root_B.md) (every stretch at least C·Δ²(ln N)³ and at least C·Δ√(average·ln N)). *Missing step:* the second condition, then stretches shorter than (ln N)³ in a tree with fewer than n^(1−c) leaves.

**Wanted, in this order.**
1. **Theorem 13:** degrees ≤ Δ, every stretch ≥ (ln N)^C, nothing about how unequal they are ⇒ α-labelling. Your §9(c): w = C·m; stretches shorter than 2R live on few strands and borrow from long ones. *The obstacle you name:* a stretch with one end in each part must be longer than R, so the second part must be cut off by long stretches only; and by §9(b) each part needs many leaves or m² edges. Ways to try: (i) N ≥ C·m²: the fan of S suffices, no second condition? (ii) N < C·m²: the stretches longer than a constant times R, cut there; do the pieces give a second part with enough leaves, or several beginnings joined through rows of width 1? (iii) a second part whose short stretches are finished *inside* it, by exchange rows of its own.
2. If 1 is out of reach for all trees: the largest honest class, and the smallest tree that stops it.
3. Claim L (§9(a)) written out as part of this if it is used.
4. *Only a look:* stretches shorter than (ln N)³. Do they behave like the finite pieces of `pendant_B` §8 (clusters), or like the finite patterns of Theorem V? One page at most.

**Prior work in hand:** §9(b) shows that a beginning with ℓ leaves has at least (w²−1)/(4ℓ) edges: use it before building. `spread_B` §9 is the older barrier. [`SORTING.md`](../../src/blurred/SORTING.md) (Theorem 10: leaves ≤ N/(ln N)^C, longest stretch ≥ N/ln N, all others bounded below; one referee) already lets **one** very long stretch stand beside short ones. Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1) (few leaves, any lengths; not checked by us); Younso (unchecked). [`PENDANT.md`](../../src/blurred/PENDANT.md) §7. Coarse count on paper first, each idea with its verdict; then the proof.

**Ends the attempt:** a count or a tree that shows Theorem 13 is out of reach of beginnings in rows; that is a result too. Runs about a minute, in parallel. Write-up `src/blurred/UNEQUAL.md` with a words table and one picture of a real small tree; status *unrefereed*.
