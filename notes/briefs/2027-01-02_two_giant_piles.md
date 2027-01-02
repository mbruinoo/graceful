# Brief: two giant piles, a proof

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree. Model: the stronger one (a list that always works has no proof yet). Up to four hours. Fresh session.

**Where it stands.** [`zero_giant_piles.md`](../zero_giant_piles.md) §7: sixteen rows label every case met (102,144 exhaustive, 4,998 of 5,000 random), and the row "next" (piles on 0 and 1, one tuner) explains why D(a,b) stands alone. Not proved: that some row always fits, with the right parity. Older, partial: [Theorem P](../zero_many_piles.md).

**Aim.** *Two giant piles, each at least H times the rest: every node v that is no leaf can carry 0, unless the tree is D(a,b) and v its middle.* First for a fixed rest (H may depend on it), then H a constant.

**How, in this order.**
1. Fewer rows, not more. Which positions does "next" or a cousin (piles on 0 and d, d small) settle alone? Could one pile always stand on 0 and the other on 1 with the way between them walked by the bit? The writer's words: every size comes up, without any class mod P.
2. Parity: with a node of W off the ways it is easy. Without one, W lies on the ways and the piles: list these by hand, smallest first; free shift, or exchange of the two piles.
3. What is left by 1 and 2: the rows with P free, each with its parity.
4. Linear size: a long branch at a pile without halving (x, g−x, g−2x).

**Prior work.** Superdock [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) §5.2; Folz as on [our page](../proofs/few_nonleaves_number_B.md); [Theorem Z](../proofs/theoremZ_B.md) for the exceptions.

**Small cases first** in every test, both piles from 2 leaves up.

**Ends the attempt:** a family outside D(a,b) that fails for unboundedly many sizes (report at once).

**Report** `notes/zero_two_piles.md`: result first, picture, Words table, each row by hand. A fifth for your own lead.
