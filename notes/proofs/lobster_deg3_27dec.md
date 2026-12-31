# Lobsters with at most 3 edges per node: both spine ends on chosen places (reader B)

**Statement D.** *Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other, with n ≥ 22 nodes. Ask for the first spine node on place p of its side and the last one on place q of its side (two different places, if that is the same side), where*
* *the smaller of p, q is at most 4, and*
* *if the smaller is 0, the larger is at least 5.*

*Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) does it, unless the count mod 2 with forcing (§2) excludes the pair, or the lobster is one of these two (letters in §0):*
* *3 1 3 1 3 1 3 (22 nodes) with the places 2 and 4, or 3 and 5;*
* *3 1 3 1 0 1 3 1 3 (25 nodes) with the places 2 and 3.*

*An excluded pair is impossible, and so are these three. The same holds if p and q are both counted from the top of their sides.*

**Why it matters.** This is every lobster with at most 3 edges per node, apart from long bare stretches: a spine node may carry a leaf, a leg of 2 nodes, or a node with two leaves, in any order and at any length, and both ends still stand on chosen places. The count mod 2 is the only obstacle at every size; only two small lobsters stand outside it.

**Method and prior work.** The induction is that of [Statement T](lobster_anyletters_26dec.md) (README §43.1; the same statement without the node with two leaves): take a block off both ends, or cut a piece off one end (Kotzig 1973, Lemma 5), and ask a shorter lobster of the same kind for a pair of the same kind. Nearest results by others: Luiz 2018, Thm 4.4 (α for part of the class, no chosen places); Younso's preprint of November 2026 (graceful for all lobsters with at most 3 edges per node; neither α nor chosen places). No statement placing both spine ends was found in what we have read; Luiz, Campos and Richter 2019 is unread. More in §9.

**Verdict: proof complete, my check passes.** Computer-assisted. New against the first writing: the induction step now starts at 54 nodes instead of 75, and the sizes 41 to 53, which had one program, now have two. By hand: the count mod 2 and which words it can touch (§2), the two tools (§3), the bridge between base and step (§4). By program: finitely many readings of letters (§4) and the sizes 22 to 53 (§5). The status word is for the helm to enter.

![the four things a spine node may carry, and one step of the induction](../../figures/lobster_deg3.png)

First writer: [`DEG3.md`](../../src/lobster/DEG3.md). Referee A: [`lobster_deg3_A.md`](../../tools/meet/referee/lobster_deg3_A.md) (stands with five repairs; where they went is in §8). My check: [`check_lobster_deg3/`](check_lobster_deg3/).

**Repair (31 Dec 2026, [deciding read](../../tools/meet/referee/deciding_D.md)).** The words \"every spine node, the two ends included, carries at most one branch\" were missing from the statement; the letters of §0 always assumed them. Without them it is false at 22 nodes: a first spine node with two branches, each a node with two leaves, then 3 2 2 0 0 2, on places 4 and 5. No tree is lost: run the spine on into one of the two branches.

**Helm note (27 Dec).** A second referee passed this file ([report](../../tools/meet/referee/lobster_deg3_onB.md)); entered as Proved in README §43.4. Its repairs, to be read with the text: §7, machine-only list: add the test of the lists of pieces, the tables to 21 nodes, and "q − g ≥ 5 (tested)"; §10: "at least 26 nodes" can be 22, by the three lines of the report's §4.

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | the spine read from one end: 0 = bare spine node (1 node), 1 = with one leaf (2 nodes), 2 = with a leg of 2 nodes (3 nodes), 3 = with a node that carries two leaves (4 nodes) | 3 1 0: 7 nodes |
| class D | words over 0, 1, 2, 3 without 0 0 0 | 3 1 0 0 2 |
| side, place, top | the two colour classes; a place is a position 0, 1, 2, … on the own side; top = the last place of a side | on a side of 5 nodes the top is place 4 |
| α-labelling | the places fill both sides, and the n − 1 edge sums (place + place) are 0, …, n − 2, once each. Graceful numbers: the place on one side, n − 1 − place on the other; an edge with sum s has length n − 1 − s | path a – b – c: a, c on 0, 1 and b on 0 |
| pair (p, q); met | first spine node on p, last on q; some α-labelling does it | |
| pair of D | one of p, q is at most 4, and it is not "one is 0, the other at most 4"; both places exist, and differ if they are on one side | (0, 5), (1, 2), (3, 17); not (0, 4) |
| two-node, odd node | node with exactly 2 neighbours; with 1 or 3 | the middle of a leg is a two-node |
| excluded | §2 | |
| block; cut; tool | two end pieces x, y of a word x M y, on the lowest places; a word taken apart into x and y; either of them | §3 |
| rest | the shorter word a tool leaves (M, or y) | |
| inner letter | a letter with at least 3 letters before it and 3 after it | the 0 in 1 1 2 0 3 1 1 |
| reading | what has been read from the two ends of a word so far | 3 1 … 0 2 |

## 1. It is enough to treat p ≤ q, p ≤ 4, counted from the bottom

Replacing every place by (size of the side) − 1 − place changes a sum s to n − 2 − s, so an α-labelling stays one. A word may be read from the other end. Both keep "excluded" (§2) and the exceptions. So we count from the bottom and take p ≤ q; then p ≤ 4, and q ≥ 5 if p = 0. Call such a pair of D **normal**.

**Sizes.** *In a word of class D with n ≥ 22 nodes there are at least 6 letters* (a letter has at most 4 nodes), *and a side with a spine end on it has at least 8 nodes* (`check`, by listing all states to 89 nodes; a longer word contains such a word with the same end, and a side only grows).

## 2. The count mod 2, with forcing

**Forcing.** *If the first (or last) spine node is a leaf on place 0, its neighbour is on place 0 of the other side; if that neighbour is a two-node, its other neighbour is on place 1.* The same from the top. *Proof.* The edge with sum 0 joins the two places 0; it is the only edge of the leaf. The edge with sum 1 joins a place 0 to a place 1; it is not at the leaf, so it is at the neighbour, which has one more edge. ∎

*Known* nodes: the two spine ends and the nodes forced by them. They are spine nodes among the first three or the last three letters.

**The count.** *In every α-labelling with sides of A and C nodes the places of all two-nodes add up to (A − 1)(C − 1) mod 2.* *Proof.* Add the n − 1 sums: each node counts its place as often as it has neighbours. Take away the sum of all places. With n = A + C,

> Σ (neighbours − 1) · place = (n − 1)(n − 2)/2 − A(A − 1)/2 − C(C − 1)/2 = (A − 1)(C − 1).   (∗)

Mod 2 only the nodes with 2 neighbours stay. ∎

On one side, the places of the two-nodes have a known sum mod 2 if all two-nodes of that side are known, or if all its odd nodes are known (take them from A(A − 1)/2, the sum of all places). Otherwise nothing is used.

> **Excluded** = on both sides the sum over the two-nodes is known mod 2 in this way, and the total is **not** ≡ (A − 1)(C − 1).

By the count an excluded pair is impossible. Reading backwards changes nothing. Counting from the top: the proof in [T, §2](lobster_anyletters_26dec.md) uses only that all nodes have 1, 2 or 3 neighbours, and holds here word for word.

**Lemma 1 (which words the count can touch).** *If a word of class D with at least 6 letters has an excluded pair, then its inner letters are all 1 or 3, in any order, or they are 0 and 2 in turn.*

*Proof.* What a letter on side c brings, all of it unknown if the letter is inner:

| letter | on side c | on the other side |
|---|---|---|
| 0 | a two-node | nothing |
| 1 | an odd node | an odd node |
| 2 | two odd nodes | a two-node |
| 3 | three odd nodes | an odd node |

In an excluded word no side has unknown nodes of both kinds. Among the first three letters one is not 0. What hangs at it contains a node with 1 edge, which is never known. So on some side all unknown nodes are odd.
* If on both sides all unknown nodes are odd, there is no inner 0 or 2.
* Otherwise some side c has an unknown two-node, so on c all unknown nodes are two-nodes, and on the other side all are odd. An inner 1 or 3 would put an odd node on c. An inner 0 must be on c, an inner 2 on the other side. Neighbouring letters are on different sides, so 0 and 2 alternate. ∎

(No special word is needed for the inner letters 0 0: they would put two-nodes on both sides.)

**Lemma 2 (only the size mod 4 counts).** *Whether (P, Q) is excluded for such a word depends only on its first three and last three letters, on the kind of its inner letters (1 and 3; or 0 and 2, with the side of the 0s), on the side of its last spine node, on A and C mod 4, on P and Q, and on whether P or Q is the top.* *Proof.* The known nodes are among the first and last three letters; those counted from the top have places A − 1, A − 2 or C − 1, C − 2. On a side with all unknown nodes odd, the sum over the two-nodes is over known ones. On a side with only two-nodes unknown, it is A(A − 1)/2 minus the places of the known odd nodes, and A(A − 1)/2 mod 2 depends on A mod 4. ∎

*Which sizes occur.* An inner 1 or 3 adds an odd number of nodes to each side. For 0 and 2 in turn, four more letters add 4 nodes to each side. So for each kind and each number of inner letters mod 2 the sizes mod 4 are a short list: the 4 with the right parity, or 2.

## 3. Two tools

**Tool 1, a block.** *Let w = x M y, all three non-empty. Let x and y together have k nodes, with places such that on each side the lowest places are filled, the k − 2 edges inside x and y have the sums 0, …, k − 3, the first node of x is on p and the last node of y on q. Let the last spine node of x stand a places below the highest used place of its side, and the first spine node of y b places below that of its side. If M has an α-labelling with its ends on (a − 1, b) or on (a, b − 1), then (p, q) is met for w.*

*Proof.* Raise the places of M by the number of nodes of x and y on the same side. Both sides are filled, and the sums inside M become k, …, n − 2. Let u places be used on the side of the last node of x, and k − u on the other side, where M begins. If M begins on P, the joining edge has the sum (u − 1 − a) + (k − u + P) = k − 1 − a + P. In the same way the other one has k − 1 − b + Q. For the two choices of (P, Q) these are k − 2 and k − 1. ∎

**Tool 2, a cut** (Kotzig 1973, Lemma 5; **Classical**). *Let w = x y. Let z be the number of nodes of x on the side of its own last spine node, and g their number on the side of the last spine node of w. If x has an α-labelling with its ends on (p, z − 1 − d) and y one with its ends on (d, q − g), then (p, q) is met for w.*

*Proof.* Keep x, and raise the places of y by the number of nodes of x on the same side. The sums of y become |x|, …, n − 2, and the joining edge has the sum (z − 1 − d) + (|x| − z + d) = |x| − 1. ∎

**Rules for using a tool.** A tool *works* for (w, p, q) if
1. its rest has at least 22 nodes;
2. the pair (P, Q) asked from the rest is a pair of D, in particular two different places if both ends of the rest are on one side, and it is not one of the exceptions;
3. P is not the top of its side: P + 2 is at most the smallest size a side with a spine end can have in a rest of this many nodes or more;
4. (P, Q) is not excluded for the rest;
5. for a cut: the piece x with its pair is in the tables (at most 21 nodes), or D promises it (22 nodes or more; it is shorter than w).

All places exist: P by rule 3; for a block Q ≤ 5; for a cut q − g does because q does, and it is the top exactly if q is. If a tool works, then (p, q) is met for w as soon as D holds for all shorter words with at least 22 nodes.

## 4. The step: every n ≥ 54

**Proposition A (by program).** *Let D hold for all sizes from 22 to n − 1, and n ≥ 54. Then every normal pair that is not excluded is met for every word of n nodes.*

**Why 54.** The blocks used have at most 28 nodes, and 54 = 28 + 26. So a block leaves a rest of at least 26 nodes, too many for an exception. (A cut piece may be longer, to 32 nodes. Where its rest could be an exception, the letters read must rule that out.)

*Proof.* The program reads letters of w from both ends, all ways without 0 0 0. For each reading it lists the tools that satisfy rules 1, 2, 3 and 5; they depend only on the letters read. A branch is closed if one of two things holds.

* **(i) A rest that the count cannot touch.** The letters read put unknown nodes of both kinds on one side of the rest. Then rule 4 holds, whatever the unread letters are.
* **(ii) A rest that it may touch.** At both ends of a rest M at least three of its letters have been read. By Lemma 1 the inner letters of M are of one of three kinds, or (i) holds for M. By Lemma 2 there are then finitely many cases: the kind, the sizes of w mod 4, and whether q is the top. In **each** case either w is excluded itself, or one of the tools listed has a rest that is not excluded, whichever kind its inner letters are.

**The two strands may overlap.** The program does not ask whether the two readings meet inside w. It need not. The letters at the beginning of w and those at the end are what they are, even if some are read twice; a tool takes at most n − 22 nodes away, so its two parts never overlap. One point needs care: a letter read from the front is used in (i) only if it surely lies before the last three letters of the rest (and a letter read from the back only if it surely lies after the first three), for every n ≥ 54. The program counts nodes for this. (Before, a branch was followed until the strands were disjoint. That is why the step began at 75 nodes.) So this is a statement about all n ≥ 54, not about 54 only.

*Large q.* q = 2, …, 29 are run one by one. q = 30 and q = 31 stand for all larger q of the same parity: only cuts are used there, q − g ≥ 5 always holds (tested), so with d ≤ 4 the pair (d, q − g) is a pair of D with two different places. By Lemma 2 only the parity of q and "is it the top" matter for the count. For the other q being the top is tried whenever a side can be that small, from q = 17 on. ∎

**Result.** 286 pairs of places (p, q, same side or not), 215,348,272 readings, **0 open**. At most 73 nodes are read, at most 44 from one end. It takes about half a minute.

## 5. The base: 22 to 53 nodes

**Proposition B (by programs).** *D holds for 22 ≤ n ≤ 53.*

* **22 to 40 nodes:** two programs, the writer's (exact tables to 24 nodes, `drive` and `one` from 25 on) and referee A's (`tabA`, `baseA`, `exactA`: every word, every pair; each pair left by the tools has a labelling tested from the definition or a complete search). I did not run these sizes again.
* **41 to 53 nodes:** the writer's program and **mine**. Referee A's run had not finished these sizes; it is no longer needed for them.

*My reading for one size n.* As in §4, with tools that leave at least 22 nodes, and the sizes mod 4 must add up to n. Branches that stay open are read on until the whole word is known. For a whole word all tools are tried: a cut where both pieces are in the tables or promised by D at a smaller size; a block around a shorter word (tables or D). What is left needs a labelling of its own; it is read from a file and tested from the definition.

| nodes | readings | (word, pair) read whole | of these excluded | by a labelling of its own | open |
|---|---|---|---|---|---|
| 41 | 559,753,035 | 62,271,929 | 1,453 | 257 | 0 |
| 42 | 271,847,032 | 21,324,409 | 640 | 96 | 0 |
| 43 | 193,441,163 | 8,244,873 | 299 | 25 | 0 |
| 44 | 157,484,810 | 2,582,614 | 271 | 6 | 0 |
| 45 | 155,663,473 | 1,384,126 | 107 | 1 | 0 |
| 46 | 155,271,824 | 663,189 | 42 | 1 | 0 |
| 47 | 156,387,471 | 518,522 | 12 | 0 | 0 |
| 48 | 158,656,613 | 357,685 | 1 | 0 | 0 |
| 49 | 165,701,599 | 443,366 | 0 | 0 | 0 |
| 50 | 164,316,427 | 246,500 | 0 | 0 | 0 |
| 51 | 172,411,713 | 254,930 | 0 | 0 | 0 |
| 52 | 173,211,911 | 142,045 | 0 | 0 | 0 |
| 53 | 178,044,538 | 176,688 | 0 | 0 | 0 |

(The excluded pairs in the table are only those met in whole words; the others are closed earlier, by (ii).) All 13 sizes take under 5 minutes.

*My tables to 21 nodes* hold "possible" only: from all labellings of all words to 14 nodes, from single labellings (each tested), and from joining and blocks. What is not in them is treated as not available, so a gap can never do harm.

## 6. The three pairs that are impossible

D does not need this part: it says why the list of exceptions cannot be shortened.

In both words every node of the smaller side B has three edges, so **B carries all edges**. In 3 1 3 1 3 1 3 the sides have 15 and 7 nodes, both ends on the large side. Equation (∗) reads p + q + 2(s + t) = 14 · 6 − 2 · 21 = 42, where s, t are the places of the two inner spine nodes with letter 3: the seven nodes of B have three edges each and give 2 · (0 + … + 6) = 42.
* For (2, 4): s + t = 18. So {s, t} is {5, 13}, {6, 12}, {7, 11} or {8, 10} (4 is taken, 9 + 9 is not allowed).
* For (3, 5): s + t = 17. So {s, t} is {4, 13}, {6, 11}, {7, 10} or {8, 9}.

For 3 1 3 1 0 1 3 1 3 (17 and 8 nodes) with (2, 3): p + q + r + 2(s + t) = 16 · 7 − 2 · 28 = 56, so r + 2(s + t) = 51, with r the bare node in the middle. So r is odd.

What is left is to put 0, …, 6 (or 0, …, 7) on B so that the edges between known nodes get different sums, and then the leaves: the smallest sum still missing must be made by a leaf. [`lone.cpp`](check_lobster_deg3/lone.cpp) runs through this completely, without storing states: 36,597, 21,075 and 1,321,382 positions, no labelling. The same program finds a labelling for **every** other pair of D that is not excluded (25 of 27 for the first word, 65 of 66 for the second). So the exceptions are exactly these. I found no written argument short enough to replace the search; the equation cuts it down to 8 cases for each of the first two pairs.

The words that continue the first exception, 3 1 3 1 3 1 3 1 3 (28 nodes) and so on, are not exceptional: they fall under D.

## 7. Who has computed what

| Fact | Writer ([`deg3/`](../../src/lobster/deg3/)) | Referee A ([`work_deg3_A/`](../../tools/meet/referee/work_deg3_A/)) | Reader B ([`check_lobster_deg3/`](check_lobster_deg3/)) |
|---|---|---|---|
| step, n ≥ 75 | `drive`, `second` | `stepA` | `check` (part of n ≥ 54) |
| step, n ≥ 54 | – | – (the later referee: `stepB`) | `check` |
| base 22 to 24 | tables of `pairs`, `recheck` | `tabA`, `exactA` | – |
| base 25 to 40 | `drive`, `one` | `baseA`, `exactA` | – |
| base 41 to 53 | `drive`, `one` | not finished | `check` |
| 54 to 74 | `drive`, `one` | `baseA` (55 to 74) | `check` (in the step) |
| the three impossible pairs | `one` | `exactA` | `lone` |
| short formula for the count | in `second` | `parF`: 3,387,671 pairs of words | `tests`: 51,876 cases, 12,635 excluded |

**Every size and every part has at least two separate programs.** The step for n ≥ 54 as one statement has two: mine, and since the
last referee's report `stepB`, written from the text without sharing code (306 pairs of places, 0 open;
[`lobster_deg3_onB.md`](../../tools/meet/referee/lobster_deg3_onB.md) §1). When this file was written it had one (mine), but its sizes 54 to 74 are also in the writer's base, and those from 75 on in the writer's and the referee's step.

**What is by hand:** the reduction (§1), the count mod 2, Lemmas 1 and 2 (§2), the two tools (§3), why overlapping strands do no harm and why 54 (§4), the equation for the exceptions (§6). **What stays with the machine:** the finite reading of the step, the base, the smallest sizes of sides, the last search for the exceptions.

**What is not independent.**
* The blocks (604,139, to 28 nodes) and 29,923 cut pieces come from the writer's certificate (`deg3/certificate.gz` in the scratch store). `check` tests each from the definition, and then only uses that it exists.
* The labellings in my second list were found with the writer's search program `one`. Each is tested by `check` from the definition.
* I read `second.cpp` and referee A's `base.h` before writing mine. No code is shared, but the idea to treat an unread middle by its kind and its size mod 4 is the writer's.
* At 41 to 53 nodes `check` uses D at 22 to 40 nodes, which it did not compute.

**Tests** (no step rests on them):

| Test | Result |
|---|---|
| excluded pairs are impossible: all labellings of all words of 6 letters or more, to 13 nodes | 92,596 pairs, 540 excluded, none of them met |
| short formula of Lemma 2 against the count on the whole tree, random words with regular middles | 51,876 cases, 12,635 excluded; 0 differences (first seed) |
| the step again without reading letters: 6,000 whole words of 54 to 101 nodes (most of 54 to 61, where strands overlap; three quarters with a regular middle), every normal pair | 861,802 pairs, 1,514 excluded; a tool works for all others |
| does the check notice errors? two places exchanged in each block | 535,314 spoiled blocks, all refused |
| one block in 400 left out | 49 of the 286 pairs of places reported open |

## 8. The repairs of referee A, and where they are

1. *Large q as the top place:* §4, "Large q": tried from q = 17 on, for every q.
2. *Place 7 on a side of 8 nodes:* rule 3 of §3: the first place asked is never the top. *Two equal places are never asked:* rule 2.
3. *Inner letters 0 0:* covered by Lemma 1, for any number of inner letters.
4. *The rows at 20 and 21 nodes in DEG3 §7 are exact, not upper bounds:* those rows are not used here.
5. *The base had one program:* now two for every size (§7).

New here: the step begins at 54 nodes instead of 75, because overlapping strands do no harm (§4). The base to 53 nodes then suffices; sizes 54 to 74 no longer need one.

## 9. In the literature

* **Existence.** α-labellings for lobsters with letters 0, 1, 2: Luiz, thesis 2018, Thm 4.4, for part of the class; to 36 nodes Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 by computer. README §43.3 decides which lobsters with at most 3 edges per node have an α-labelling, and places no node.
* **Graceful, all lobsters with at most 3 edges per node:** claimed by Younso, *A Finite Certificate for Graceful Labelings of Subcubic Lobsters* ([hexagon 2611.01156](https://hexagonmath.org/2611.01156v1), November 2026; marked by its host as AI-generated and not checked by a person). His rings and our blocks are close relatives. No α, no chosen places.
* **The count** without forcing is Brinkmann et al. 2012, Thm 1.1. **Tool 2** is Kotzig's.
* **Unread:** Luiz, Campos and Richter, [Discrete Appl. Math. 268 (2019) 137–151](https://doi.org/10.1016/j.dam.2019.05.004) (only a snippet of the abstract).
* No statement placing both spine ends was found in the searches recorded in [`literature_inner_25dec.md`](../literature_inner_25dec.md). I made no new search.

## 10. A lead: the ends need not be near the extremes

**Corollary (by hand from D).** *Let w be a word of class D, cut as w = x y, with at least 26 nodes in each piece, and let each piece have among its inner letters both a letter from {0, 2} and a letter from {1, 3}. Let A be the number of nodes of x on the side of its first spine node and g their number on the side of the last spine node of w. Then every pair (p, q) with p ≤ A − 2 and q ≥ g + 1 is met: no restriction near the extremes, and nothing is excluded.*

*Proof.* By Lemma 1 no pair of x or y is excluded. Use Tool 2 with some d in {1, 2, 3, 4}. *The piece y* is asked for (d, q − g): the smaller place is at most 4 and neither is 0, so it is a pair of D if q − g ≠ d. *The piece x* is asked for (p, z − 1 − d). Counted from the top this is (A − 1 − p, d), with A − 1 − p ≥ 1: again a pair of D if A − 1 − p ≠ d. The two conditions rule out at most two of the four values of d. ∎

**22 nodes in each piece are enough** (added 27 Dec 2026 from the second referee's [report](../../tools/meet/referee/lobster_deg3_onB.md) §4, which passed the Corollary; entered as **Proved** in README §43.4). The bound 26 only keeps the exceptions of D away.
* 3 1 3 1 3 1 3 has only the inner letter 1, so it is never a piece here.
* 3 1 3 1 0 1 3 1 3 can be a piece. It is refused only on the places 2 and 3: if the other place asked of it is 2 or 3, it rules out d = 2 and d = 3; otherwise it rules out at most one d, as every other piece does.
* So the two pieces together rule out at most {2, 3} and one more value, and some d in {1, 2, 3, 4} is left. ∎

*What it gives.* Let both ends be on one side, so A = g. If q ≥ p + 5, some cut has p + 2 ≤ A ≤ q − 1: one letter more changes A by at most 3. So all pairs with q ≥ p + 5 are met, as soon as this cut leaves two pieces as above. This is the form of README §43.2, Part 1, now with the letter 3; there q ≥ p + 2 is enough. It fits the referee's Observation at 22 to 24 nodes that only two pairs away from the extremes fail beyond the count. *Open here:* q − p ≤ 4, and pieces with a regular middle.

## 11. Not checked

* The base at 22 to 40 nodes by my own program (§5).
* The writer's and the referee's programs were not run again.
* Whole labellings of long words were not built by me (referee A built 47,355 of 75 to 300 nodes).
* §6 of `DEG3.md` (three bare spine nodes in a row) is not part of D and was not read as a referee.
* No new literature search. Not in Lean.

## 12. Commands

`sh notes/proofs/check_lobster_deg3/run.sh DIR` fetches the certificate (`deg3/certificate.gz`) and my labellings (`deg3/readerB_labels.gz`; 622,290, of which 386 are for words of 41 to 46 nodes) from the scratch store, and runs `check` (step, then base 41 to 53) and `lone`: about 6 minutes on 4 cores. `TESTS=1` runs the tests of §7 too (about 2 minutes more). The labellings were made with `one` (`src/lobster/deg3/`): first the pairs missing in the tables at 15 to 21 nodes, then the pairs left at 41 to 46.
