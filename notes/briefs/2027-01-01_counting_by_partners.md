# Brief: give every labelling of the smaller tree its own partner

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3: a rule for every size. Model: Sonnet (programs and measurement). About two hours.

**The rule.** N(T) = number of graceful labellings. *Every tree T has a leaf y with N(T) ≥ N(T − y).* If true it proves the conjecture: start at one node, N = 1, and it never drops to 0. It is the one rule we have that holds for all trees to 15 nodes with room to spare (best ratio at least 2.0 from 10 nodes on) and **has no step** ([stocktake §3](../rules_stocktake.md), [literature, §5](../exceptions.md), [I2](../fresh_eyes.md)). What failed before was a step from *one given* labelling. Counting does not need that: a labelling may be helped by a partner far from obvious, as long as no two share one.

**The missing step, as a question.** Join a labelling f of T − y to a labelling g of T when g differs from f (numbers from the place where a number is put in moved up by one; or the mirror) at no more than k nodes. What is the smallest k for which every f gets its own g (a matching; Hall's condition)? Call it k(T, y), and k(T) the least over leaves y.

**Do.**
1. *Coarse first:* all trees to 10 nodes, then samples and the tight cases (paths; the trees with the smallest ratio) as far as it goes. Write the expected table before running.
2. Is k(T) bounded, or does it grow with n? Separately for paths, where it is cleanest.
3. Where k is small: look at the partners. Is there a pattern a person can say in a sentence (for example "the end of the longest edge moves")? Try to turn a pattern into an injection for paths, one size up, for all n: this alone would be a result (monotone counts for graceful paths; not found in print in our searches).
4. Other ways to differ, if k grows: differ on a *connected* part of the tree; or on few lengths instead of few nodes; or compare with the sum over several leaves, not one.

**Our hits to read first:** the section on moves at a bounded distance in [target.md, option C](../target.md) (moves needed grew from 2 to 12 inside α-labellings, at most 3 to 12 nodes without that condition); README §§14, 29, 34; [`where adding a leaf gets stuck`](../exceptions.md).

**Ends** if k grows at the rate of the tree (about one more for every two nodes) in every version of 1 and 4, or after two hours.

**Report** `notes/partners.md`, answer first, one picture of a small matching (T − y and T, 5 or 6 nodes) in `figures/partners.png`, program in `src/partners/`.
