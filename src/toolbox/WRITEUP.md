# All tools on the table at once (30 Dec 2026, the author's question)

**Found.** Joining rules combined build more than the same rules used apart, and the rules reach well past their starting bricks: from every labelling of trees up to 9 nodes, rules alone (no search) build all trees of 10 to 12 nodes,
all but one of 13, and 97.7% at 16. The share falls with size for every brick size tried (5 to 9). **Observation**, one program; for bricks up to 6 nodes every derived fact at 7 to 10 nodes was compared with a full search: none false.

![shares, and the one tree left at 13 nodes](../../figures/toolbox.png)

| bricks up to | 12 | 13 | 14 | 15 | 16 nodes (all together; in brackets the tools used apart, results pooled) |
|---|---|---|---|---|---|
| 5 | 96.0 (88.0) | 89.1 (76.7) | 79.1 (62.1) | 68.1 (49.3) | |
| 6 | 97.5 (93.8) | 92.9 (86.2) | 85.8 (75.3) | 77.2 (64.3) | |
| 7 | 99.6 (99.5) | 97.8 (96.8) | 93.9 (90.6) | 87.9 (82.4) | 80.4 (73.4) |
| 8 | 100 (100) | 99.6 (99.4) | 98.3 (97.4) | 95.4 (93.3) | 90.6 (87.4) |
| 9 | 100 (100) | 99.9 (99.9) | 99.8 (99.7) | 99.3 (99.0) | 97.7 (97.2) |

The rules (Kotzig's joining; copies: Stanton and Zarnke, Koh, Rogers and Tan; known families) are listed with credits at the top of [`all_at_once.py`](all_at_once.py). Left out: our own page theorems (large sizes only), star slicing, slides.

**Expected first:** together clearly better, share still shrinking. Both held; the size of the joining rule's share was not expected.
**No threshold seen:** each extra brick node moves the falling part of the curve out by about one to one and a half nodes, steadily.

**Next (corrected the same day).** The first version asked for the trees that cannot be built even from all smaller ones. To 15 nodes there are none: a leaf can carry 0 whenever its neighbour can in the smaller tree. What is left is putting 0 on a node with no leaf next to it: see
[which edges can be the longest](../zeronode/WRITEUP.md).

Run: `python3 src/toolbox/all_at_once.py 7 14` (seconds), `... 9 16` (under 2 minutes); picture `python3 src/figs/toolbox.py`.
