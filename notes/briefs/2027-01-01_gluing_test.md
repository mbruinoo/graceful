# Brief: try to break the gluing inequality

1 Jan 2027 UTC, acting helm. Serves [`notes/gluing.md`](../gluing.md). Model: Sonnet (referee, programs, search). About an hour and a half.

1. **Referee the implication** ("Why it would be enough") line by line, small cases included: which trees have only exceptional roots? the star with one leaf in D(a,b); planted exceptions; the inequality when a factor is 0. Repair if needed.
2. **Break it at larger sizes.** Own program. Most likely places: parts close to the exceptions (root at a leaf of a star; D(a,b); planted ones) glued to very small trees or to each other; stars of stars; sizes where the number of edges is prime or n is 1 or 2 mod 4. Exact counts for such families to 18 to 22 nodes; random pairs at 14 to 18. One genuine failure with a nonzero count, or a zero outside D(a,b), ends the candidate.
3. *If nothing breaks,* how does the least ratio of glued count to product behave by size of the smaller part? Is the product the right bound, or does a cleaner, larger one hold (for instance times a binomial number)?
4. **Literature, half an hour:** Chung and Hwang, *Rotatable graceful graphs*, Ars Combinatoria 11 (1981); Van Bussel's thesis and 2002 paper; "one-point union", "vertex amalgamation", "rooted product" with graceful; any count of labellings with 0 fixed.

**Report** `tools/meet/referee/gluing_A.md`, verdict first.
