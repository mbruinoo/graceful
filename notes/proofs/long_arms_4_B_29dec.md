# Trees whose junctions each have one heavy stretch have α-labellings (reader B)

**Theorem.** *Let T be a tree of the kind described in §1 (a branching [spine](../../GLOSSARY.md#spine) with lobster
stretches), with at least one junction, every stretch rich and with at least 75 nodes. Suppose each junction u can be
given a **chosen stretch** s(u) (one of its three) and an **outweighed branch** B(u) (on one of its other two sides) so
that every stretch s satisfies*

> **nodes(s) ≥ sum of ( nodes(B(u)) + 22 ), over the junctions u with s(u) = s** *(none, one or both of its ends).*

*Then T has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful.*

In words: a stretch chosen at one end has at least 22 nodes more than the branch it outweighs there; a stretch chosen at
both ends has at least as many nodes as the two outweighed branches together, plus 44. The chosen stretch may point in
any direction, independently at each junction. There is no condition on colours and no limit on the number of
junctions.

**What stays open.** *Balanced* junctions (every stretch there is less than 22 nodes bigger than each of the other two
branches; equal arms everywhere, for example); two junctions that can only share a stretch too short for both; stretches
with fewer than 75 nodes or not rich; legs that are bare paths.

**Method and prior work.** Pieces are labelled by Statement D (README §43.4) and stacked by the joining rule of Kotzig
1973. Trees with α-labellings and many long arms are in print when the arms match in size (Barrientos and Minion 2016;
Barrientos 2025); here the lengths are free ([literature note](../literature_long_arms_29dec.md)). No new search by me.

**Reader B's check: passed** (29 Dec 2026; details in §6). Computer-assisted only through Statement D. **Status: Proved** (README §43.8; referee A stood, reader B passed, the helm read this
page line by line and ran its program on 150 further trees).

First writer: [`LONG_ARMS_4.md`](../../src/lobster/LONG_ARMS_4.md). Referee A:
[`long_arms_4_onA.md`](../../tools/meet/referee/long_arms_4_onA.md). This page needs no other page except the two inputs
quoted in §2.

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter | a piece of spine with what hangs on it, read from one end: 0 = bare spine node (1 node), 1 = with a leaf (2), 2 = with a leg of 2 nodes (3), 3 = with a node that carries two leaves (4) | 3 1 0: 7 nodes |
| junction | a spine node with three neighbours on the spine | |
| stretch | the piece of spine, with its hairs, from a junction to the next junction or to a spine end; a word | |
| branch at u | a component of T with u removed; its size is its number of nodes | three at every junction |
| rich | no three 0s in a row, and no 8 letters in a row that are all 1 or 3, or 0 and 2 in turn | |
| side, place, depth | colour the nodes in two colours so that every edge joins two colours; a side is one colour; places 0, 1, 2, … on a side; depth = (size of the side) − 1 − place | side of 5 nodes: place 1 is depth 3 |
| turned inside out | every place x replaced by (size of its side) − 1 − x; place and depth change over | |
| chosen stretch s(u), outweighed branch B(u) | see the Theorem | s(u) the arm of 300 nodes, B(u) the arm of 100 |

**α-labelling in places.** Places on two sides, each side using 0, 1, …, once each, such that the n − 1 edge sums
(place + place) are 0, 1, …, n − 2, once each. (With sides of k and n − k nodes, label place x on the first side
k − 1 − x and place y on the other k + y: labels 0, …, n − 1, the edge of sum s has length s + 1, and every edge joins a
label below k to one of at least k. So the labelling is graceful, and an α-labelling.) Turned inside out, a sum s
becomes n − 2 − s, so it stays an α-labelling.

## 1. The trees

T has at most 3 edges per node. It has a subtree, the **spine**, such that: every node off the spine belongs to a hair
hanging at a spine node with at most two spine neighbours, and that hair makes the node's letter 1, 2 or 3 (a spine node
with nothing is 0). A junction has three spine neighbours, so it carries nothing. A **stretch** is a maximal path of
non-junction spine nodes; it ends at two junctions, or at one junction and a **spine end** (a spine node with one spine
neighbour). If some choice of spine makes T satisfy the conditions of the Theorem, the Theorem applies.

*Example.* An H: two junctions joined by a stretch of 80 nodes, each with two arms of 300 and 100 nodes. Each junction
chooses its long arm, outweighs the short one (300 ≥ 100 + 22). All stretches have at least 75 nodes; if rich, the H has
an α-labelling.

## 2. Inputs

**Statement D** (README §43.4, **Proved**, computer-assisted), quoted:

> Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other, with n ≥ 22
> nodes. Colour the nodes in two colours so that every edge joins two different colours; a side is the nodes of one colour,
> and a place is a position 0, 1, 2, … on a side. Ask for the first spine node on place p of its side and the last on
> place q of its side (different places, if the same side), where the smaller of p, q is at most 4 and, if the smaller is 0,
> the larger is at least 5. Then some α-labelling does it, unless the count mod 2 of the proof file (§2) excludes the pair,
> or the lobster is 3 1 3 1 3 1 3 (22 nodes) with the places 2 and 4 or 3 and 5, or 3 1 3 1 0 1 3 1 3 (25 nodes) with the
> places 2 and 3. An excluded pair is impossible, and so are those three. The same holds with p and q both counted from the
> top of their sides.

**Which pairs are excluded** ([`lobster_deg3_27dec.md`](lobster_deg3_27dec.md) §2, Lemma 1, part of the Proved
Statement D; it is where the forcing of places beside an end leaf is used), quoted:

> **Lemma 1 (which words the count can touch).** *If a word of class D with at least 6 letters has an excluded pair,
> then its inner letters are all 1 or 3, in any order, or they are 0 and 2 in turn.*

Class D = words over 0, 1, 2, 3 without 0 0 0; inner letter = one with at least 3 letters before it and 3 after it.

**Consequence for rich pieces.** A rich word with at least 14 letters has at least 8 inner letters; 8 of them in a row
are neither all 1/3 nor 0 and 2 in turn. So **no pair is excluded**. A rich word of at least 67 nodes has at least 17
letters; it also is not one of the two exceptional lobsters. So for every rich piece of at least 67 nodes, D gives every
pair in which the two places, **counted from the same end of their sides**, have the smaller at most 4 and the larger at
least 5. All requests below are of this form. Such a piece has at least 22 nodes on each side (the n − 1 edges are at
most 3 times the size of a side).

**The classical Helly property.** Subtrees of a tree that meet two by two have a common node.

(Joining pieces is Kotzig 1973, Lemma 5, **Classical**, as we have it in README §43.5: if A has an α-labelling with x at
depth d and B an α-labelling with y on place d, then A and B joined by the edge xy have an α-labelling. §3 proves the
form used here, so nothing rests on the quotation.)

## 3. Stacking

Let T be a tree cut into **blocks** 1, 2, …, k (disjoint sets of nodes, each inducing a subtree, together all of T), each
with its own α-labelling in places, the colours being those of T. Raise the places of block i, on each side, by the
number of nodes of that colour in blocks before i. Each side is now filled from 0, and with N_i = number of nodes in
blocks before i, the sums inside block i are N_i, …, N_i + |block i| − 2. The sums missing are exactly N_2 − 1, …,
N_k − 1, as many as there are edges between blocks. So the result is an α-labelling of T if the edges between blocks take
these, once each.

Let an edge join x in block i and y in block j > i, with y on place π in its own block and x at depth δ in its own block.
* **j = i + 1:** the sum is (N_i + |block i| − 1 − δ) + π = N_j − 1 + π − δ. So it is N_j − 1 **if π = δ**.
* **j = i + 2:** let β be the number of nodes of block i + 1 on the colour of x. The sum is N_{i+1} − 1 − δ + (nodes of
  block i + 1 on the other colour) + π = N_j − 1 + π − δ − β. So it is N_j − 1 **if π = δ + β**.

Places in the lowest block do not change; depths in the highest block do not change.

## 4. The proof

### 4.1 A root

Suppose the condition holds. Then for every junction u, B(u) is on a different side of u from s(u), and s(u) has at
least nodes(B(u)) + 22 nodes. **Claim: some spine end lies in no B(u).**

Let C(u) be T without B(u); it is a subtree containing u. Suppose C(u) and C(v) are disjoint, u ≠ v, that is,
B(u) ∪ B(v) is all of T. Then v is in B(u) and u in B(v). The stretch s(u) is not on the side of B(u), so not on the
side of v: it lies outside B(u), hence inside B(v), and B(v) also contains u. So nodes(B(v)) > nodes(s(u)) >
nodes(B(u)). The same for v gives nodes(B(u)) > nodes(s(v)) > nodes(B(v)). Contradiction. So the C(u) meet two by two
and, by Helly, have a common part I, a subtree.

Restrict to the spine. A node w of I loses a spine neighbour y only if y lies in some B(u) and w does not, that is, only
if w = u and y is the one neighbour of u towards B(u). So only junctions lose a neighbour, and only one. Hence I has more
than one spine node, and a node of I with only one neighbour in I is not a junction, has lost nothing, and so is a spine
end of T. ∎

Root T at such a spine end r. For every junction u the side of u towards r is not B(u). So **B(u) is one of the two
child branches of u**, and s(u) is either the parent stretch of u or the child stretch of its other child branch. Call
these **case (a)** (parent) and **case (b)** (child).

### 4.2 Cutting a stretch chosen at both ends

Let s run from u (nearer r) down to v, with s(u) = s(v) = s. Then u is in case (b), v in case (a). Cut s between two
letters: the **upper piece** is the shortest beginning of s, read from u, with at least nodes(B(u)) + 22 nodes. A letter
has at most 4 nodes, so it has at most nodes(B(u)) + 25, and the **lower piece** has at least
nodes(s) − nodes(B(u)) − 25 ≥ nodes(B(v)) + 19 nodes. Both are rich. Every B(u) contains a whole stretch, so has at
least 75 nodes; the upper piece has at least 97 and the lower at least 94.

### 4.3 The induction

For a junction u let **R** be its parent stretch, or, if that was cut, its lower piece. R is rich, has at least 75 nodes,
and in case (a) at least nodes(B(u)) + 18. We prove, from the bottom of the rooted tree upwards:

* **(P)** for every e in {0, …, 4}, the tree made of R and everything below u has an α-labelling with the upper end of R
  (the end farthest from u) at depth e;
* **(Q)** in case (b), the tree made of u and everything below it (R removed) has an α-labelling with u on a place d ≤ 4,
  where d does not depend on anything above u.

**A child branch** of u is a child stretch, either alone (to a spine end) or followed by a junction w and everything
below. *If its first stretch is not the chosen stretch s(u)*, it has an α-labelling with its node next to u at any depth e ≤ 4: alone,
by D (the other end on depth 5); with w, by (P) for w, whose R is this whole stretch (it was not cut, since u did not
choose it).

**Sizes of blocks.** Let B = B(u), with root b (its node next to u). Let S be a rich piece starting next to u with
**nodes(S) ≥ nodes(B) + 18**. Colour u with 0, so b and the first node of S have colour 1. Let β1, β0 be the numbers of
nodes of B of colours 1 and 0, and σ0, σ1 those of S. Let **m = 1 if σ0 ≥ β1 + 7, else m = 2**. Let U be u followed by
the first m letters of S, x the last spine node of U, **A** the rest of S, and a the first spine node of A. The table of
§5 gives an α-labelling of U with u on place d ≤ 4, u at depth p ≤ 4, x at depth δ, where δ = 0 if m = 1 and δ ≤ 2 if
m = 2. Note that A has at least 67 nodes (U's letters have at most 8).

**Room in A.** Let β be the number of nodes of B on the colour of x (β1 if m = 1, β0 if m = 2). We show that the side of
a in A has at least δ + β + 6 nodes, so that place δ + β in A is at depth at least 5.
* m = 1: a has colour 0. The first letter of S has at most one node of colour 0. So a's side has at least σ0 − 1 ≥
  β1 + 6 = β + 6, and δ = 0.
* m = 2: a has colour 1. Now σ0 ≤ β1 + 6 and σ0 + σ1 ≥ β0 + β1 + 18, so σ1 ≥ β0 + 12. The first two letters have at
  most 4 nodes of colour 1 (3 at the first spine node, which has colour 1, and 1 at the second). So a's side has at least
  σ1 − 4 ≥ β0 + 8 = β + 8 ≥ δ + β + 6.

**The blocks** U, B, A, taken in this order, with three edges u–b, x–a (skipping B) and possibly edges to a block below U
or above A. By §3 the two shown need: **u at depth p and b on place p** (B turned inside out from a labelling with b at
depth p, which exists as B is not chosen), and **x at depth δ and a on place δ + β**.

**Case (a):** s(u) = R. Take S = R (nodes(R) ≥ nodes(B) + 18). Let T' be the other child branch, t its node next to u.
Blocks, low to high: **T' , U, B, A**. T' has t at depth d (child branch, not chosen), so the edge t–u is right (§3:
depth of t = place of u). The upper end of R is the last spine node of A. Label A by D with a on place δ + β (depth ≥ 5)
and the last spine node at depth e ≤ 4. A is highest, so the end keeps depth e. This is (P). ∎ (a)

**Case (b):** s(u) is a child stretch. Let S be that stretch, or its upper piece if it was cut; in both cases
nodes(S) ≥ nodes(B) + 22 ≥ nodes(B) + 18. Let **Y** be what lies beyond S, labelled as follows.

| what lies beyond S | Y and its labelling | depth d_A asked of the last spine node of A |
|---|---|---|
| nothing (S reaches a spine end) | no block | 1 (free) |
| the lower piece and junction w below it (S was cut) | (P) for w with e = 1, turned inside out: upper end of the lower piece on place 1 | 1 |
| junction w with s(w) ≠ S (S not cut, w in case (b)) | (Q) for w: w on place d(w) ≤ 4 | d(w) |

Label A by D with a on place δ + β (depth ≥ 5) and its last spine node at depth d_A ≤ 4. Blocks **U, B, A, Y**: the edge
from A to Y joins neighbours, and needs depth of the last node of A = place of the node of Y, which holds by the table.
So the tree of u and everything below is α-labelled with u on place d (U is lowest): **(Q)**, and d is fixed by S and m,
so by u's subtree alone.

For **(P)** put one more block **R** below U. R has at least 75 nodes and is rich. Label it by D with its end next to u
at depth d ≤ 4 and its upper end on place e ≤ 4, that is, at depth at least 5 (its side has at least 22 nodes). The edge
to u joins neighbouring blocks, depth d = place d. ✓ The upper end of R is in the lowest block, so it keeps place e. Turn
the whole labelling inside out: it is at depth e. ∎ (b)

### 4.4 Conclusion

At the root r there is a stretch from r down to a first junction u0 (there is at least one junction). It was chosen at
most by u0, so it was not cut, and (P) for u0 labels all of T, with r at depth e ≤ 4. So T has an α-labelling. ∎

## 5. The small table (by hand: each row can be checked on sight)

U is a bare node u followed by the first m letters of S (m = 1: 4 words; m = 2: 16 words). Each row lists the places:
first u's, then for each letter the group **spine node · branch node · leaves** (for letter 1 the second entry is the
leaf; for letter 2 the middle node then the end of the leg; for letter 3 the branch node then its two leaves). To check a
row: colour u with 0 and alternate; each colour's places are 0, 1, 2, …; the edge sums are 0, …, n − 2. The column δ is the
depth of the last spine node; p is the depth of u.

| letters | d | p | δ | places |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 — 0 |
| 00 | 0 | 1 | 0 | 0 — 0 — 1 |
| 01 | 0 | 1 | 0 | 0 — 0 — 1·1 |
| 02 | 0 | 2 | 1 | 0 — 0 — 1·1·2 |
| 03 | 3 | 0 | 1 | 3 — 1 — 2·0·0,1 |
| 1 | 0 | 1 | 0 | 0 — 0·1 |
| 10 | 0 | 2 | 0 | 0 — 0·1 — 2 |
| 11 | 0 | 2 | 0 | 0 — 0·1 — 2·1 |
| 12 | 0 | 3 | 1 | 0 — 0·1 — 2·1·3 |
| 13 | 0 | 4 | 2 | 0 — 0·1 — 2·1·3,4 |
| 2 | 1 | 0 | 0 | 1 — 1·0·0 |
| 20 | 1 | 1 | 0 | 1 — 1·0·0 — 2 |
| 21 | 1 | 1 | 0 | 1 — 1·0·0 — 2·2 |
| 22 | 0 | 3 | 0 | 0 — 0·1·1 — 3·2·2 |
| 23 | 2 | 2 | 0 | 2 — 0·0·1 — 4·2·1,3 |
| 3 | 1 | 0 | 0 | 1 — 2·0·0,1 |
| 30 | 1 | 1 | 0 | 1 — 2·0·0,1 — 2 |
| 31 | 1 | 1 | 0 | 1 — 2·0·0,1 — 2·3 |
| 32 | 1 | 2 | 1 | 1 — 2·0·0,1 — 2·3·3 |
| 33 | 0 | 4 | 0 | 0 — 0·1·1,2 — 4·3·2,3 |

For the first letter alone (m = 1): d = 0, 0, 1, 1 and p = 0, 1, 0, 0 for the letters 0, 1, 2, 3.

*Example, row 2:* u–s–m–e (s the spine node with a leg of 2). Sides {u, m}: places 1, 0; {s, e}: places 1, 0. Sums
u + s = 2, s + m = 1, m + e = 0. ✓

**Machine-only:** nothing in this page beyond Statement D (and its Lemma 1). Everything else is written above, and the
table is 20 rows that a person can check.

## 6. Reader B's check

**Passed.** `sh notes/proofs/check_long_arms_4_B/run.sh` (about 8 minutes).
[`check.cpp`](check_long_arms_4_B/check.cpp) was written from §1 to §5 of this page; I did not open the first writer's
program or referee A's. It reads the table of §5 from this file and tests its 20 rows. It makes random trees with
lengths at or near the limits, finds all spine ends lying in no B(u) and roots at a random one (§4.1), cuts (§4.2),
chooses m and stacks exactly as in §4.3, and tests each whole tree from the definition: every node one place, labels
0, …, n − 1, lengths 1, …, n − 1, α, and the root end at the depth asked.

| seed, shape | trees | junctions | nodes |
|---|---|---|---|
| 11, random | 400 | 1 to 6 | 248 to 6,854 |
| 12, random | 200 | 1 to 12 | 248 to 32,117 |
| 13, a row of junctions | 100 | 1 to 23 | 248 to 79,792 |
| 14, a row, free arms outweighed | 200 | 1 to 30 | 248 to 6,179 |
| 15, same | 40 | 25 to 30 | 5,007 to 6,294 |
| 16, random | 40 | 11 to 30 | 4,042 to 99,847 |

All right: 980 trees. Both cases, cut stretches, all three kinds of Y, m = 1 and m = 2 occur many times. With two
places exchanged the tester refuses (10 of 10). Trees whose compounding sizes passed the size cap were skipped.

**Not independent.** The long pieces are labelled by `label()` of
[`lib.h`](check_lobster_every_B/lib.h) (reader B of another page); each result goes into a whole tree tested from the
definition, so it can only fail to find one (0 failures). Statement D itself was not rerun.

## 7. A lead (not refereed): 75 can be 61

The bound 75 is used only to keep A rich with at least 14 letters. With stretches of at least 61 nodes, A has at least
53 nodes, so at least 14 letters and at least 17 nodes on each side; R has at least 61 nodes; D and §4 apply as
written. Nothing else in §4 changes. The same program with 75 replaced by 61 (its asserts lowered to match): 800 trees,
1 to 30 junctions, 206 to 6,216 nodes, all right, all 20 table rows used. I leave the Theorem at 75.
