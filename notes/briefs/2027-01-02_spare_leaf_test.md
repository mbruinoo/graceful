# Brief: break the two spare-leaf rules, and search for them in print

2 Jan 2027 UTC, acting helm. **Live target:** [`notes/spare_leaf.md`](../spare_leaf.md): two inequalities that together prove the conjecture by induction. Model: Sonnet (search for a counterexample; literature). About two hours. Take nothing on trust, the implication included.

**Prior work in our notes:** [one leaf](../one_leaf.md) (existence only, 24 nodes), [gluing](../gluing.md) and [its breaker](../../tools/meet/referee/gluing_A.md) (product without the leaf), [one number fixed](../one_number_fixed.md).

1. **Literature, half an hour first:** inequalities between numbers of graceful labellings of a tree and of its parts; "pendant vertex" and 0; Van Bussel 2004; counting papers.
2. **Your own program**, without reading `src/glue/`. All pairs and all trees one size further than the page.
3. **Where it is tight:** rule 2 near stars: piles of k leaves with up to 5 other nodes, large k, two piles, stars hung two and three times, D(a,b) with the divisor rule failing, all values of n mod 12. Rule 1: one side a single edge or a path of 3 nodes, the other a planted or twice planted star, D(a,b), or near them, to 25 nodes or more with equal leaves counted together. Is the limit 1.03 → 1 reached from above for every k? Get formulas where you can.
4. Random trees to 20 or more nodes.
5. What is the truth far from stars: does the ratio grow, and like what?
6. A fifth for your own lead: for example a stronger and still true form (by where the spare leaf stands: the leaf on number j; only the top number).

**Ends the attempt:** one pair or tree below, confirmed by a second method. Then say which of the two rules survives, and the least weakening that still gives the induction (rule 1 only needs "> 0 when both are > 0", rule 2 the same).

**Report** `tools/meet/referee/spare_leaf_A.md`, verdict first.
