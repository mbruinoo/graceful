# Brief: one big pile, 0 on a named node: a coarse scan

1 Jan 2027 UTC, acting helm. Beside [0 on every node of large trees](2027-01-01_zero_anywhere_large.md). Model: Sonnet (scan, repairs). About an hour and a half.

1. **Scan.** A tree with a pile of k leaves at p and at most 7 other nodes (p not counted), v any node other than p. For k up to 40 (then 100, 1,000 for a few): can v carry 0? Put the pile last: it takes all numbers left over, and the numbers must match the lengths, so the search is over the few other nodes only. Report every tree for which v fails at some k ≥ 10. Van Bussel's conjecture says: only D(a,b) and bare paths hung at its middle. Write the guess first. A failure outside that list goes to the deputy at once.
2. **From which k on** does everything else work, by size of the rest? How many solutions are there, and is there one pattern that works for all k (v on 0, p on the top number or elsewhere)? List the patterns for rests of 1 to 4 nodes.
3. **Repairs**, half an hour: [`gluing_cases.md`](../gluing_cases.md) as [referee A](../../tools/meet/referee/gluing_rules_A.md) lists (item 4, row 8, credit to Superdock Corollary 5.10), and the same credit in README §60. Leave statuses alone.

**Report** `notes/zero_anywhere_scan.md`, result first, one picture, Words table.
