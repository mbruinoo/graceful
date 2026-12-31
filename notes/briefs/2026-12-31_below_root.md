# Brief: stretches shorter than √N (branch nodes inside the fan)

31 Dec 2026, acting helm. Model: the stronger one, the session that wrote [`weave_B.md`](../proofs/weave_B.md) and [`spread_B.md`](../proofs/spread_B.md); no known route, and it holds the whole construction.

**Target served.** Large trees between [Theorem V](../proofs/vanishing_B.md) (many leaves, bounded degree) and [Theorem 11](../proofs/spread_B.md) (every stretch at least C·√N). A tree of bounded degree with all stretches about ℓ has about N/ℓ leaves; Theorem V reaches ℓ up to n^c, Theorem 11 starts at √N. **The gap is n^c < ℓ < √N.** Closing any part of it from above counts.

**Missing step.** The fan of width w has about w²/2 edges and grows by one number per row; in it no stretch is controlled, so N must exceed m².

**Aim.** Every tree of degree at most Δ (or any degree) with all stretches at least N^(1/2−ε), or at best N^ε or C·log N, has an α-labelling or is graceful.

**Ideas.**
1. *Branch nodes in the fan:* the fan's rows grow anyway; a branch node with d = 3 adds one strand. Rows that grow by using branch nodes instead of arcs' turning nodes: the tree itself is laid out from a centre, width equal to the number of strands at distance t. The stretches then must end at prescribed rows: exchange rows inside a growing fan.
2. *A wider first row:* begin with something of width w and few edges (a block built by another theorem; the leaves of T, or a random start as in [`vanishing_B.md`](../proofs/vanishing_B.md) §§2–6, whose first lengths go to many short paths).
3. *Both ends:* the same at the other fan, or no α: let the shortest lengths be done by the exact finish of Theorem V (waiting leaves), so the second fan disappears.
4. *Recursion:* a part of the tree with fewer stretches in the narrow rows, more stretches joined as the width grows: widths 3^k, 3^(k+1), … and only the stretches needed at that width. This looks to me like the most direct: the condition would become local (a stretch that starts at width w must be about w long).
5. The wall in [`WEAVE_POWER.md`](../../src/blurred/WEAVE_POWER.md) §2: some row has at least n/(diameter+1) nodes. What does it say for balanced trees?

**First, twenty minutes coarse:** which of these survives a count of edges, strands and rows for the balanced binary tree with stretches of length ℓ = N^0.4? Write the expected result before the actual one. Then go deep on one.

**Ends the attempt:** a count that forbids stretches below c·√N for every construction in rows (then write it down; it is worth having), or two of the ideas failing for the same reason.

**Prior work.** That of `spread_B.md`. Nearly graceful for bounded degree: Adamaszek, Allen, Grosu, Hladký 2016. Harmonious, all large trees of bounded degree: Müyesser, Pokrovskiy 2025 (they too must treat trees with few leaves by long bare paths: look at how, §§ on bare paths). Younso claims all large trees; unchecked, take nothing.

**Write** `src/blurred/BELOW_ROOT.md`, status *unrefereed* or *ideas*, with one small picture of a real example. Runs of about a minute.
