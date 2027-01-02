# Brief: many piles, and a linear size, with 0 on a named node

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree, last case. Model: the stronger one (no known route). Up to three hours. Fresh session.

**Aim.** *There are C and n₀: in every tree with n ≥ n₀ nodes of which at most n/C are no leaves, every node that is no leaf can carry 0, but for the middle of a D(a,b) that fails the divisor rule.*

**Why this order.** Two results exist for a *fixed* rest: [one pile](../proofs/theoremZ_B.md) (next to it, Proved; [further away](../zero_few_nonleaves.md), in work) and [two piles](../zero_many_piles.md) (partly, no referee). Both sizes depend on the rest in no useful way, so neither closes the case. What closes it is a proof that works with the rest growing in step: Theorem F's.

1. Read [Theorem F](../proofs/few_nonleaves_number_B.md) (0 on a pile; one, two or many piles; size linear). Map it: where is "0 on the pile" used, and what does each later step need of the start? One table, as in the other two cases ([M §1](../zero_middle_case.md), [N](../zero_few_leaves.md)).
2. **Many piles with v any node that is no leaf.** Most trees of this case have many piles; does a start at v with one or two piles near the ends feed the same machine? Parity is the usual trouble: the [free-shift lemma](../zero_middle_repair.md) may help.
3. **One or two piles, linear size.** The table of groups in [two piles §4](../zero_many_piles.md) works at any node and any number; Folz's paths start at any marked node. Together?
4. The close positions of two piles ([§7 there](../zero_many_piles.md)), only if 2 or 3 needs them.

The fixed-rest results may serve as the base where the rest is bounded.

**Ends the attempt:** a family outside the exceptions that fails for unboundedly many sizes; or a step of Theorem F that cannot hold with v off the pile (say which).

**Report** `notes/zero_piles_linear.md` after item 1 and after each item that closes: result first, picture, Words table.
