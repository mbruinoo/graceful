# Brief: one giant pile, a linear size, v anywhere

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree; with this and two piles the last case is closed. Model: the stronger one (no known route). Up to four hours. Fresh session.

**Aim.** *There is a constant H: if one node p has at least H times as many leaves as the rest of the tree has nodes, then every node v that is no leaf can carry 0, unless the tree is two stars joined at v.* (Say first what the exceptions are when the smaller star is small.) Any part is useful: v next to p with a linear size; v at any distance for a fixed rest; only trees whose rest is long or only whose rest is wide.

**Where it stands.**
* [Theorem Z](../proofs/theoremZ_B.md), **Proved**: v next to p, the rest fixed. [Distance 2 and more](../zero_distance_finish.md), fixed rest, with tables, partly. Do not extend the tables.
* [`zero_giant_piles.md`](../zero_giant_piles.md) §8: why steps with a third pile, or a reflection, are missing here. [`zero_piles_linear.md`](../zero_piles_linear.md) §6, end: what F's Lemma 1 would need.
* [Theorem F](../proofs/few_nonleaves_number_B.md): p on 0, linear size. Everything below is relative to p; a linear size comes from paths with debts.

**The difficulty.** p on 0, v on N or −1, and p takes what is left: so the tree without the pile needs numbers that are, as a set, the lengths of its edges, with v fixed at the end. N is given; F asks for multiples of a high power of 2.

**Ideas to try, or better ones of your own.**
1. Only the way from p to v meets the fixed number. Number that way first with some freedom, everything else is then hung on as in F (pairs x, h−x at any h; halves are the trouble). Which single left-over children must there be? Parity as in [Theorem MP](../proofs/theoremG_B.md) §3.
2. A bit that walks down the numbers, as in "next" of the giant piles page, with only one pile.
3. p not on an end, but v's neighbours paying the longest lengths.
4. Let the rest grow: what does a large rest offer that a fixed one does not (long bare paths; many branch nodes; small piles)? Perhaps large rests are easier, and small ones are Theorem Z's finite list.

**Prior work.** Superdock [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Corollary 5.10 (0 on p; on v for infinitely many sizes); Folz §§9 to 12 as on our page.

**Small cases first** in every test.

**Ends the attempt:** a family outside the exceptions that fails for unboundedly many sizes (report at once).

**Report** `notes/zero_one_pile.md`: result first, picture, Words table, what is left exactly. A fifth for your own lead.
