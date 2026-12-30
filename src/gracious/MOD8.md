# Every tree modulo 8: long bare paths come off; no theorem yet (30 Dec 2026)

**Result.** For **every** k, long bare paths come off: a smallest tree that is not k-gracious has no 2k nodes of degree 2 in a row (modulo 8: no 16). The same holds for sums modulo k, and for sums in the
other two groups with 8 elements. It does **not** give "every tree is 8-gracious": trees with many branch points are not touched.

![eight new nodes put into an edge, mod 4](../../figures/path_insert.png)

## 1. Lemma A: 2k nodes go into any edge

Take a labelled tree, any edge uv of it, and put 2k new nodes on that edge. The new nodes can be numbered so that they use each remainder twice, and the 2k + 1 new edges have the lengths of the old edge uv
and each remainder twice more. So the bigger tree is labelled whenever the smaller one is. **Status:** written proof below, one reader (the writer); not refereed. Checked from the definition for k = 1..60 and all pairs of
numbers on u, v ([check_path8.py](check_path8.py)).

**Proof.** Write a closed walk of length 2k (a cycle of numbers c1, ..., c2k).

* Differences: 0, 0, 1, −1, 2, −2, ..., k−1, −(k−1). The even places (tops) are i, the odd places (bottoms) −i. Each remainder occurs once as a top and once as a bottom. The lengths are i − (−i) = 2i and
  (i + 1) − (−i) = 2i + 1 for i = 0..k−1, which is 0..2k−1: each remainder twice.
* Sums modulo k: 0, 0, 1, 1, 2, 2, ..., k−1, k−1. The sums are 2i and 2i + 1: each remainder twice.
* Sums in Z₂×Z₄ and in Z₂³: two written cycles of 16 elements (in check_path8.py).

Let x be the number on u. It occurs in the cycle, and for differences it occurs at a place of u's colour. Start the cycle there: x = c1, c2, ..., c2k. Number the new nodes, from u towards v, c2, c3, ..., c2k, c1.
The first 2k new edges are the edges of the cycle. The last new node has the number x and, being 2k steps from u, the colour of u; so the edge from it to v has exactly the length of the old edge uv.
The tree has 2k more nodes and edges, and every remainder is wanted exactly twice more. ∎

Run backwards: in a smallest tree with no labelling, no 2k nodes of degree 2 are consecutive (remove them, label the rest, put them back).

## 2. With 8 nodes instead of 16

Modulo 8, differences: 8 new nodes can be put into the edge uv **exactly when u and v carry different numbers** (all 128 cases searched, check_path8.py; Observation for this k). So 8 consecutive nodes of
degree 2 come off unless the smaller tree's labelling is constant on the whole remaining stretch. We cannot choose that labelling, so this does not lower the 16.
For sums: in Z₂×Z₄ 8 nodes always go in; in Z₈ they never do (the elements of Z₈ do not add to 0); in Z₂³ they fail exactly when u and v carry equal labels.

## 3. A correction to the brief

"Any 15 leaves of one colour contain 8 that can be removed" does **not** follow from Erdős–Ginzburg–Ziv. The 8 leaves to remove must be chosen **before** the rest of the tree is labelled, and the zero sum is a
statement about the numbers on their neighbours **after** it. Removing all 15 and putting 8 back leaves a tree that is not T. What does hold: 8 leaves at **one** node come off (the sum is 8p = 0). So leaves are
bounded per node (at most 7), not in total, and the shapes a smallest failing tree can have are **not** a finite list.

**Shape of a smallest tree that is not 8-gracious**, with what is proved: at most 7 leaves at each node; no 16 nodes of degree 2 in a row; no listed piece; fewer than about 3.1·10⁶ edges (README 46); more than 20
edges (Grannell, Griggs and Holroyd checked those). Binary trees with short paths satisfy the first two at every size.

## 4. A shape that resists small pieces (one program, repairs on)

m copies of "a node with two leaves", all joined at one centre (3m edges). For m ≥ 7 it has **no piece of 8 or of 16 edges at up to three cut nodes** that labels for all numbers on the cut nodes, repairs
included (searched m = 7..16; m = 7 with 8 edges also without a step limit, the rest with a limit of 400,000 steps a labelling, so "none found").

It is still not a hard tree: for m ≥ 8, **8 whole copies are a piece of 24 edges at the centre**, and it labels (check_path8.py, part 4). So the right piece size for this shape is 24, as in the k = 6, 7 lists where pieces reach (k−1)·k edges.
Other shapes of the same kind, same program (m equal branches at one centre; "node with c leaves"):

| branch | m tried | smallest piece size found (at most 3 cut nodes) |
|---|---|---|
| node with 2 leaves | 7–16 | none at 8 or 16; 24 (8 copies) for m ≥ 8 |
| node with 3 leaves | 6–12 | 8 |
| node with 4 leaves | 5–9 | 16 |

A scan of 1,717 trees "m equal branches at one node" (branches of at most 9 edges, 21 to 48 edges) without repairs found 33 with no 8-edge piece at one or two nodes, with branches that are
nodes with 2, 3, 4 or 6 leaves, or two levels deep.

**The obstacle to a theorem for k = 8** is therefore not one shape but the size of the pieces: reader B's covering argument for k = 6, 7 would have to be redone with pieces up to 56 edges, and the 58 failing
8-edge pieces ([tables_k8.txt](tables_k8.txt), 23 of them not stars) each replaced by larger ones. Not attempted. Lemma A is a new kind of cut for that argument: it disposes of every long spine at once.

## 5. Not done, not claimed

* No theorem for k = 8, for Z₈, Z₂×Z₄ or Z₂³. Nothing run on the piece side for sums.
* Lemma A: the literature was not searched for it; it may well be known (path reductions are common in cordial-labelling papers).
* Unverified claim elsewhere, not run or relied on: a GitHub issue (the-omega-institute/trureturing 43918) claims Z₈ for sums by computer.
* Own lead, not reached: the same cycle idea for other removable shapes (a chain of equal small branches along a path).

## Words

| word | meaning | example |
|---|---|---|
| k-gracious | numbers mod k on the nodes, used as often as in 0..m; lengths (top minus bottom) as often as in 1..m | the picture, k = 4 |
| piece | branches cut off at up to three nodes that can always be put back | 8 leaves at one node |
| repair | the node next to a cut is renumbered too | README 45 |
| bare path | nodes of degree 2 in a row | the 8 yellow nodes |
