# Brief: referee A for Theorem T (three or more giant piles)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree, last case. Model: Sonnet (first hostile read). Two to three hours. Fresh session.

**Attack** Theorem T in [`zero_giant_piles.md`](../zero_giant_piles.md), §§2 to 6. (§7, two piles, is not yours.) It uses groups from [Theorem P, §4](../zero_many_piles.md), which has no referee: check what T takes from there.

Weakest first:

1. **§4, the tables.** Is every position of v, q, p, u in a row? Draw up your own list of positions first, without looking. Then each row: numbers against lengths class by class, and the upper row (above P).
2. **Single steps** (§3): a class passes one unit at a time. Do stretches in use ever overlap, upper row and lower row, in the rows with U = P+1 and in the last row of the fork table? With P even?
3. **§5, points 3 and 4:** exchanges of p, u and q. Can the exchange lead back to where one started? W on Q only, with the piles themselves in W.
4. **§6:** each pile, whatever its size, gets exactly its leaves; the one leaf for parity; P even.
5. H depends on k only: where does each free number avoid what?
6. Left-over children on Q taken two at a time; an odd number of them.
7. Smallest cases first: three stars, rests of 3 to 5 nodes, by your own exact search with small piles (N ≤ 24), then your own carrying out of the recipe from the text at large sizes, before opening `three.py`.

For each: sound, mended (with the mend), or broken. **Ends the attempt:** a broken item without a mend, or a counterexample family.

**Report** `tools/meet/referee/theoremT_A.md`: verdict first. A fifth for your own lead.
