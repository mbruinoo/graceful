# Referee A, second pass: reader B's sharper statements (`long_arms_short_B_29dec.md` §4 and §7)

## Expected weak places (written before attacking)
1. Table B: a 6-letter word with no start, or a row with x on an impossible depth; c >= 1 + w.
2. §4 order I: place r(Y) in A may not exist; order II: place o(X) - c outside Y.
3. §7: an arm of 75 nodes with only 20 letters, so X' has 14 letters and exactly 8 inner ones: parity exclusion.
4. The Lemma "75 nodes means 20 letters", and "each side has at least 17".
5. Root argument and the extra cut of R at an exempt junction (read by referee A before; only re-read).

## Verdicts

1. **§4, three arms, good tail after 6 letters (arms from 34 nodes): stands.**
2. **§7, exempt end junction with no condition on its arms (arms from 75 nodes): stands.**

No gap and no counterexample. Both remain computer-assisted through Statement D and table B.

## By hand
- **§3, both orders.** Every joining edge holds and the three gaps are each filled once. Order II puts t on place
  o(X) - c, which is in 0 .. r(Y) - 1. Order I puts a on place r(Y), and A has at least o(X) - w >= r(Y) + 1 nodes of
  that colour (w <= 1, c >= 1 + w).
- **§4.** X' and A contain the tail, in the same direction, so they are good (fact 2). "Stretch" already bans 0 0 0 in
  the whole of X, which table B and X' both need (§0).
- **Fact 3.** The three choices of the far place are requests of D for every t. Good means >= 26 nodes, so the two
  words of 22 and 25 nodes do not occur, and open words have no parity exclusion (Lemma 1).
- **§7.** A rich word of 75 nodes has 20 letters, so X' has >= 14 letters, hence 8 inner letters in a row of X, and
  >= 51 nodes, hence >= 17 of each colour. R's request (near end at depth c or d, far end on place e <= 4) is one of D.
- **§7, root and cut.** Re-read: (Q) is never asked of an exempt junction; the lower piece of a cut R has >= 75 nodes.

## By program (`work_long_arms_short_A2/`, `sh run.sh`; written new, the author's programs not run)
The labeller for long pieces is new too (search for short pieces, stacked by Kotzig's rule). Every finished tree is
tested from the definition, against the tree built from the words.

| what | result |
|---|---|
| table B rebuilt from nothing | 3,888 words of 6 letters, none without a start; 210 starts, c in {1, 4}, depth <= 5 |
| the author's 210 rows, read as data | all right, and they begin every word |
| counts (all rich words, by dynamic programming) | most nodes at 19 letters: 74; so 75 nodes need 20 letters |
| §4 whole trees, arms at or just above the smallest sizes | 1,240 right, 0 wrong; 87 to 129 nodes; both orders; over half the X begin 0 0 |
| §7, the tree R + u + X + Y with all three at 75 nodes or just above, far end of R on each depth 0 to 4 | 400 right, 0 wrong; 226 to 249 nodes; both orders |
| control 1: the far end of the skipping edge one place off (both orders) | 100 of 100 and 60 of 60 refused (93 and 56 by the tester, the rest by an assertion before it) |
| control 2: two places of one colour exchanged | 30 of 30 refused |

**Not checked.** Statement D itself. Whole trees with several junctions and a cut R (read by hand only; referee A's first
report and reader B's run cover them). The labeller often fails on random long pieces; no request made by the trees
above was left unlabelled.
