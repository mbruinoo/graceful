# Brief: referee A for two giant piles (Theorem TP)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for the nodes that are not leaves, every large tree. Model: Sonnet (first hostile read). Three hours. Fresh session.

**Attack** [`zero_two_piles.md`](../zero_two_piles.md), §§3 to 7: the statement there called Theorem U (name from now on: Theorem TP). Only a fixed rest is claimed.

Weakest first:

1. **The list (§6): is every tree with two piles and every v in exactly one row?** Draw up your own list of positions and of what may hang where, before reading theirs. Then the "else" rows: what do they really contain?
2. **Lemma S** (§5): the speeds; the half of the tuner; the order of choices; a deep child of the pile on 1; exact values and the swap of one leaf in (b); w the parent of the tuner in (a).
3. **§4, P odd:** the signs by hand, each again from nothing; case 2, which piece decides; the constants in case 1 A with j = 3.
4. **§3:** "only constants can meet constants"; the rule for the ends; nodes that count as one.
5. C3 with P odd; F5 (§7, piles on 0 and 2); F6 with k = 0, in particular the last sub-case, which no run ever met: build a tree for it or show there is none.
6. Parity of F1 to F4 and E4.
7. Exact search at small sizes: two piles from 3 leaves up, rests of 3 to 6 nodes, every v: only D(a,b) may fail.

Your own program that carries out the list from the text, **no random retries**, smallest rests first, before opening theirs.

For each: sound, mended (with the mend), or broken. **Ends the attempt:** a broken item without a mend, or a counterexample family.

**Report** `tools/meet/referee/theoremTP_A.md`: verdict first. A fifth for your own lead (the rows with steps at a size linear in the rest would be worth most, §9 and §10 there).

Units share a machine: stop only processes you started, by process id.
