# Brief: nearly all leaves, several piles, 0 on a named node

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree; the part of the last case nobody has touched. Model: the stronger one (no known route). Up to three hours. Offered first to the writer of [Theorem N](../zero_few_leaves.md), who asked for this case.

**Aim.** *There are C and n₀ so that in every tree with n ≥ n₀ nodes of which at most n/C are no leaves, every node that is no leaf can carry 0, except the middle of a D(a,b) that fails the divisor rule.* Here: everything that one huge pile with a fixed rest does not cover.

**Not yours:** one huge pile, a fixed rest, v at distance 2 or more: [running now](2027-01-02_zero_distance_finish.md). Read its start, [`zero_few_nonleaves.md`](../zero_few_nonleaves.md), for the opening; do not finish its list.

**Start from** [Theorem F](../proofs/few_nonleaves_number_B.md) (0 on a pile; one, two or many piles; size linear in the non-leaves), and Folz §9 to 12 as quoted there.

1. **Two big piles, v not one of them.** First D(a,b) plus one change (a leaf, a leg, a longer way between the piles) with a and b both large: why does one change give back a labelling for every N? That is the heart.
2. **Many piles,** v any node that is no leaf: does Theorem F's start move to v with a start like Theorem N's or M's?
3. **Linear size for one pile:** Folz's paths from marked nodes instead of units.

**Prior work.** Superdock [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) §5.2 and its two-star divisor rule; README §15, §61. Nothing on two piles with a named node in what we have read.

**Ends the attempt:** a family outside the exceptions that fails for unboundedly many sizes (refutes Van Bussel: report at once).

**Report** `notes/zero_many_piles.md` after each item that closes: result first, picture, Words table.
