# Receipts: what each cut star hands back

**Found.** (1) *What can be handed back obeys one simple law.* For stars with one leaf (8, 12, 13 nodes, two programs' counts; 9 to 11, one) and two leaves (10 to 13), a
receipt occurs in some solution of some tree **exactly when no single length it leaves unpaid is blocked**. (2) *The strongest rule so far for the whole slicing.*
Every tree on 6 to 14 nodes has a solution and an order of slicing in which, at every cut, the star's edges all point one way along the line, its leaves
have consecutive numbers, and the lengths left in the rest form at most two blocks. Both are **Observations**.

The question, "what exactly does each star hand back, and keep a running tab", is the author's (30 Dec 2026).

![the running tab on the author's 8-node example](../../figures/star_tab.png)

## Words

| handle | plain meaning | example above, first cut |
|---|---|---|
| receipt | the star's centre, its leaves' numbers, the lengths of its edges (the joining edge included), and the number of the node it hung on | centre 0, leaf 6, lengths 6 and 7, hung on 7 |
| blocked length | a length that is still owed and that no two numbers of the rest are apart | keep 0-3 as the star, hung on 5: length 7 needs 0 and 7, and 0 is gone |
| one-way star | leaves and joint all above the centre, or all below | 0 is below 6 and 7 |

## The data

[`tables/`](tables/), gzipped CSV, every graceful labelling up to the mirror image, every end star of every longest path.
* `receipts_nN.csv.gz` (8 to 11 nodes; 14,197 rows at 10): rest of the tree read from the joint, leaves, centre, joint, star's leaf numbers, lengths paid, number of solutions.
* `trees_nN.csv.gz` (8 to 13): per tree, solutions, slices, and how often each of 12 features occurs (per slice, and "at some end").
* `hist_n13.csv`: how often each length, centre and joint occurs. Rebuild, or 12 nodes: `./tally 12 out` (seconds).

## 1. The law

| nodes | leaves | legal receipts | not blocked | occur | occur though blocked |
|---|---|---|---|---|---|
| 8 | 1 | 312 | 164 | 164 | 0 |
| 12 | 1 | 1,260 | 852 | 852 | 0 |
| 13 | 1 | 1,644 | 1,152 | 1,152 | 0 |
| 8 | 2 | 660 | 170 | 140 | 0 |
| 12 | 2 | 5,130 | 2,558 | 2,558 | 0 |
| 13 | 2 | 7,500 | 4,038 | 4,038 | 0 |
| 12 | 3 | 11,680 | 3,804 | 3,738 | 0 |
| 13 | 3 | 19,480 | 7,364 | 7,328 | 0 |

"Blocked receipts never occur" is immediate. The other direction is what was measured ([`law.py`](law.py)). It says that *some* rest can owe each such receipt, not that every rest can:
one given rest can use about half of the legal one-leaf receipts at 12 nodes (median 48%; 13% at 8 nodes), so the freedom grows with size.

## 2. What is common, against chance

| feature of the receipt, 13 nodes | share of all receipts | worst tree: share of solutions with it at some end | note |
|---|---|---|---|
| one-way star | 77% | 87% | a random one-leaf star is one-way 70% of the time, so this is near chance |
| holds the number 0 or 12 (then it pays the longest length) | 13% | 6% (45% at 8 nodes) | falls |
| rest is graceful by itself | 1.3% | 0.1% (7% at 8 nodes) | falls fast |

End stars pay the longest length 3 to 5 times as often as a random star would (10% against 3%, one leaf; 36% against 7%, three leaves). Bigger stars
have their centre near an end of the line: on an end number in 10%, 21%, 36% of cases for 1, 2, 3 leaves.
No feature that says *where* the star sits keeps a steady share in the worst tree.

## 3. The rule for the whole slicing

`./oneway N`: exceptions at 14 nodes (all 3,159 trees): one-way 0; one-way with consecutive leaves 0; these with the rest's lengths in at most two blocks **0**; with one block instead of two, first exceptions at 10 nodes.
"One-way" at every node of the tree at once is the *near α-labelling* of El-Zanati, Kenig and Vanden Eynden (2000), who conjecture that every tree has one; Grannell, Griggs and Holroyd (2001) checked every tree to 20 nodes (both via
[arXiv:2603.05662](https://arxiv.org/abs/2603.05662), Conjecture 1 and Remark 3.8; the 2001 paper is [read](../../notes/papers_read_9_gracious.md) and says 20 edges, so 21 nodes). So "one-way" alone has no exception to 21 nodes. Every near α-labelling is one-way at every cut; the additions here are the consecutive leaves and the two blocks. Not found in what we have read.
