# Brief: the path has the fewest

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Model: Sonnet. About two and a half hours. Start from [the note](../shift_order.md); the counting programs are `src/rules/count.cpp` (all trees to 15) and `src/shiftorder/shift.cpp`.

**P.** *For n ≥ 7, N(T) ≥ N(path on n nodes) for every tree on n nodes* (copies counted separately). It implies the conjecture.

1. *Literature, 30 minutes:* is P in print? Numbers of graceful labellings of trees (Anick 2016; Aldred, Širáň, Širáň 2003; Adamaszek; Whitty, Spence; [Rainbow maps and the number of graceful labelings of trees](https://arxiv.org/abs/2610.34877)), Csikvári's shift and what it is used for. Our hits: [`literature_inner_25dec.md`](../literature_inner_25dec.md) (fewest as drawings: caterpillars), [`rules_stocktake.md`](../rules_stocktake.md) §3.
2. *Kill it:* all trees at 13, 14 and 15 nodes; then the near-path trees (path with one leaf moved inward, two-leaf ends, three long legs) as far as counting goes (known path numbers: OEIS A006967). Is the second-lowest tree always the path with its end leaf moved one in? How does the ratio to the path grow?
3. *Repair the shift rule:* which shifts lower N? One family (two busy nodes at distance 2 or 3)? Find a condition on the shift, or a second move, so that every tree but the path has an allowed predecessor with no larger N. First the shifts that move a single leaf or a bare leg.
4. *A reason:* weaker versions that can be proved. (a) The same inequality for labellings with any numbers, counted by how many lengths repeat (expected number, second moment). (b) For labellings 0..n−1 with at least k different lengths, k from 1 up: from where does the path stop being lowest? (c) A matching from labellings of T′ into those of T across one shift: smallest number of nodes whose numbers change. The [partners](../partners.md) study says local partners fail for one leaf; is a shift different, since n stays?

**Ends** if P fails at some n ≥ 7, or when 2 to 4 have each had their hour. **Report** in `notes/shift_order.md`, answer first, with the picture `figures/path_fewest.png`.
