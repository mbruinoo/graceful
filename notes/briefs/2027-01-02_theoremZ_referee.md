# Brief: referee A for Theorem Z (0 next to one very large pile)

2 Jan 2027 UTC, acting helm. Target: [0 on every node of every large tree](2027-01-01_zero_anywhere_large.md). Model: Sonnet (attack by program and by hand on a written argument). About an hour and a half.

Read [`notes/zero_anywhere.md`](../zero_anywhere.md), sections 1 to 4 and 7. Do not open `src/glue/zero_large/` until your own program has run.

1. **The reduction.** §1 (leaves of v first: is the largest number still free each time, and is N's remainder allowed to change?); Lemma 1; Lemma 2's list of kernels: is it complete? Attack the chain step hardest: "what is left is not bad", U at a node with other children, two bad classes at once, a unit that can be taken in two ways. Is the induction applied to numbers that are *large and free*, as the units need, and is u's number large when a unit is put back below a small node (§4's t)?
2. **Every row of §7**: lengths are the numbers as sets, by your own program with exact fractions: whole for some remainder class of y, x for every remainder of N, all strictly between 0 and N, no two linear forms identical, with room of a fixed share of N.
3. **§4**: B1's parity argument, cases 1 and 2 (k = 2, many children, small t, children of f and f′), and "the remaining children are paired" when a parent's number is small.
4. **The whole statement**: your own search for trees outside the writer's ranges; the constant must not depend on b. The corollary.
5. **Prior work**, twenty minutes: Van Bussel 2004; "0-rotatable" with many pendant vertices; Superdock's Corollary 5.10.
6. A fifth for your own lead.

**Ends the attempt:** a tree off the list that fails for all large b in one remainder class.

**Report** `tools/meet/referee/theoremZ_A.md`: verdict first; what must be repaired; what stays machine-only.
