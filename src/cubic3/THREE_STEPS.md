# Trees with at most 3 edges per node, within 3 steps of a spine (29 Dec 2026)

**Result (now Proved, computer-assisted: README §43.7, clean proof in [`cubic_three_steps_one_file_B.md`](../../notes/proofs/cubic_three_steps_one_file_B.md); referee A: [report](../../tools/meet/referee/three_steps_onA.md)).** Take a tree with at most 3 edges per node and a path P, from leaf
to leaf, such that every node is within 3 steps of P and **no node of P carries the full two-level fork** (letter `k` below). It has an α-labelling,
at every size, except five small lobsters (8, 9, 10, 10, 12 nodes: in the words of §1, `abee`, `acee`, `acae`, `aceee`, `acbee`) and the parity trees (`ebee`, `ebebebee`, …: 7, 15, 23,
… nodes), which have none.

**With the full fork `k`:** closed later the same day, and **Proved**: [`k/K.md`](k/K.md), README §43.7. What follows was written before.

**Why it matters.** It is an infinite class beyond lobsters with almost every shape allowed, and for it the degree-3 half of Question 6.2, part 1, of
Brinkmann, Crevals, Mélot, Rylands and Steffen (2012) has the answer yes, from 13 nodes on. The question: "Let T be a tree of maximum degree 3 and at least
15 vertices, or maximum degree 4 and at least 26 vertices. Is the parity property for T equivalent to T having positive α-deficit?" It contains the lobster theorem of README §43.3. *Prior work:* nothing stating this was found in a short search (the brief's hits);
Morgan's report TR05-01 (2005), Theorem 3, gives graceful (not α) labellings of some 3-distant trees with a perfect matching; Brinkmann et al. checked all such trees by computer to 36 nodes. Not a full search.

![the eleven letters and one labelled tree](../../figures/cubic3_three_steps.png)

## 1. Words

P runs from leaf to leaf (one such path without a full fork is enough). A node of P other than the ends has at most one
branch; the branch's first node has at most two children; each child has at most two leaves. So a node of P carries one of **eleven** things:

| letter | `e` | `a` | `b` | `c` | `d` | `f` | `g` | `h` | `i` | `j` | `k` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leaves on each child of the branch's first node | (no branch) | (no child) | 0 | 0, 0 | 1 | 2 | 0, 1 | 0, 2 | 1, 1 | 1, 2 | 2, 2 |
| nodes, spine node included | 1 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 8 |

`e a b c` are the lobster letters. The tree is read along P: the first end leaf (the *cap*), then one letter per node, the last being `e` (the other leaf).

**Parity property.** One colour has only nodes with an even number of edges, the other only odd, and a count condition holds ([degree-4 proof](../../notes/proofs/lobster_deg4_one_file_B.md) §3). At most 3 edges then forces the word `(eb)^t e e` with t odd
(a spine node in the leaves' colour must have a branch whose first node has exactly one child, a leaf; the other spine nodes have none). So the three-step
branches add **no** new parity trees. Checked against the definition for every word to 18 nodes ([`parity.py`](parity.py)).

## 2. Labelled stretches and one join

As in [the degree-4 proof](../../notes/proofs/lobster_deg4_one_file_B.md) §1 and §4: an α-labelling is a numbering of each colour 0, 1, … with edge
sums 0 … m−1. A **row** is a labelled stretch of P with the number of its first spine node (p) and how far from the top of its colour its last one is
(q), or the same with the cap in front. A row can be turned round. **Ring join** (Younso, hexagon 2611.01156): a tree ending on place q takes a row
starting at p = q by one new edge. Only this join is used (no spine node has room for two branches). Rows are joined on places 0 to 15.

## 3. All words at once

Reading a word, keep the set of rows that may be part-way through, the parity state, and the node count up to 22. A state is dropped if one already
kept has a subset of its rows, at least as many nodes and the same (or a dead) parity state (antichains: De Wulf, Doyen, Henzinger, Raskin, CAV 2006).
Every state reached accepts its word, unless the tree has at most 22 nodes or is a parity tree. The walk ends; so every word over `eabcdfghij` of a
tree with 23 nodes or more is spelled by rows. Trees of at most 22 nodes are settled by complete search.

## 4. Checks (all from [`run.sh`](run.sh), run from start to end)

| Check | Result |
|---|---|
| Every tree of the whole class (all 11 letters) to 22 nodes, complete search, [`small.cpp`](small.cpp) | 368,386 trees; without an α-labelling: the 5 lobsters and the parity trees of 7 and 15 nodes |
| Rows, each tested from the definition, [`check.py`](check.py) | 4,818,423 rows, 0 wrong |
| [`walk.cpp`](walk.cpp), letters `eabcdfghij` | closed; 3,986,061 states, 0 refused |
| [`indep.cpp`](indep.cpp), a second walk (same author) | closed; 3,986,215 states, 0 refused |
| 1,000 whole trees of 23 to 1,003 nodes built from the rows and tested | 1,000 built, 0 wrong |
| All words over `eabcdfghij` to 22 nodes, spelled by rows or searched (`check.py small`) | 2,327,936 words; the same 7 trees without a labelling |

Rows: scratch store, `cubic3/three_steps_rows_29dec.txt.xz` (SHA-256 unpacked `282ef805c34c95f57945c4e486b1cc751a7f2f96afb52c6c48cbf1c5e66b8a92`).

**Where the rows come from.** The lobster rows are those of README §43.6 restricted to `e a b c` ([`convert.py`](convert.py)); then, letter by letter,
rows for short words with the new letter ([`rows.cpp`](rows.cpp), [`ends.cpp`](ends.cpp)) and a row for each refused word ([`fix.cpp`](fix.cpp),
[`grow.sh`](grow.sh)). Letter sets closed on the way: `eabc` (imported rows), then `d`, `f`, `g`, `h`, `i`, `j` added one at a time, each with 0 refused
after at most four rounds. A fresh search need not find the same rows.

**By hand:** §1 and §2. **By machine only:** the rows, the walk, and the trees of at most 22 nodes.

## 5. The full fork `k` (open when this was written; now closed, see [`k/K.md`](k/K.md))

* 1,500 random words over all 11 letters at 30, 60 and 100 nodes: every one labelled by direct search ([`scan.cpp`](scan.cpp)). All trees to 22 nodes: above.
* The walk over all 11 letters **closes each time but still refuses words**: six rounds with 1,430 to 1,859 refused, not falling. Stopped there.
* The refused words are long (about 40 letters) and in a round nearly all share one beginning (e.g. `aceeekeeceeeekeeeeac…`). Those asked got a row
  once ends of up to 30 letters were allowed, except about one per round that was too long for the search (more than 127 nodes). None was shown impossible.
* The `k` rows are the weak part: 107,876 of the requests for words of up to 5 letters with `k` were left undecided. Next try: harder, backwards
  searches for those rows before any further round.

**A dead end.** Rows made from scratch by asking only for refused words did not close even for the lobster letters (refusals grew each round).

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| spine, cap | the path P the tree is read along; its first leaf | picture |
| letter, word | what one spine node carries; the letters in order | `dkfe` in the picture |
| full fork, `k` | a branch whose first node has two children with two leaves each | last drawing in the top row |
| row, place | a labelled stretch of the spine; how far from the top of its colour the last spine node is | `B 0 b 1 0 0 1` |
| walk, state, refused word | reading all words at once; what is remembered after a beginning; a word no chain of rows spells | |
