# Guests: trees with α-labellings on a long lobster stretch (reader B)

**Theorem.** Take a lobster stretch of [spine](../../GLOSSARY.md#spine) nodes, and let some spine nodes belong to other
trees: any trees with an [α-labelling](../../GLOSSARY.md#alpha-labelling), joined at any of their nodes, of any degree.
If the ordinary spine between these *guests* is long enough (67 nodes for guests of at most 11 nodes), the whole tree has
an α-labelling, with both spine ends on places chosen within 4 of the ends of their sides (Theorem 1), or with the far end
almost anywhere in the last run (Theorem 2). The junction theorem of [README §43.8](../../README.md#438-spines-that-branch-any-number-of-times-one-heavy-stretch-at-each-junction)
holds with guests on its stretches (Theorem 3).

![the pieces stacked, with one run cut in two, and one real tree of 30 nodes stacked that way](../../figures/guests_B.png)

*Example.* Take any tree on 10 nodes that has an α-labelling, say a star with 9 leaves. Hang five copies, each by any of
its nodes, on a lobster spine: each copy's node is a spine node, and between two copies, before the first and after the
last there are at least 67 nodes of ordinary spine with its leaves and legs, with no three bare spine nodes in a row and
*rich* (Words). The tree has an α-labelling.

**Method and prior work.** Pieces are labelled by Statement D (README §43.4) and stacked by the joining rule of Kotzig
1973 (Lemma 5). Nearest results: Kotzig's Theorem 6 (a long enough path added to any tree gives an α-labelling), and
Barrientos and Minion 2016 (α-trees of matching sizes joined). A statement of the form above was not found in what we have
read; Barrientos 2020 on α-graphs with pendent paths (EJGTA) is unread. No new search by me.

**Reader B's check: passed** (29 Dec 2026, §6). Computer-assisted only through Statement D. **Status: Proved** (Theorems 1 to 3; README §43.11;
set by the helm, 30 Dec 2026; §7 is a lead, not refereed). First writer
[`GUESTS.md`](../../src/lobster/GUESTS.md) (first part; its second and third parts are not covered here), referee A
[`guests_A.md`](../../tools/meet/referee/guests_A.md), whose repair is carried (§2: "tight" does not depend on the
reading direction). This page needs no other page except the input quoted in §1.

## 0. Words

| handle | plain meaning | small example |
|---|---|---|
| letter | what an ordinary spine node carries: 0 nothing (1 node), 1 a leaf (2), 2 a leg of 2 nodes (3), 3 a node with two leaves (4) | 3 1 0: 7 nodes |
| rich | no three 0s in a row, and no 8 letters in a row that are all 1 or 3, or that are 0 and 2 in turn | 0 1 3 2 is rich |
| run | consecutive ordinary spine nodes with what they carry, rich | |
| guest X, its node u | a tree with an α-labelling; X meets the spine only in u, and u carries no letter | a star hung by a leaf |
| M, n₁ | M = the most nodes in a guest; n₁ = max(67, 3M + 16), which is 67 for M ≤ 17 | M = 30: n₁ = 106 |
| stretch | runs and guests in turn along the spine, A0, u₁, A1, …, u_k, A_k, every run with at least n₁ nodes | |
| [side](../../GLOSSARY.md#side), place, depth | colour the nodes in two colours, ends of every edge differing; a side is one colour; places 0, 1, 2, … on a side; depth = (size of side) − 1 − place | side of 5: place 1 is depth 3 |
| turned inside out | every place x replaced by (size of side) − 1 − x: places and depths change over | |
| π, δ | place and depth of u in the chosen α-labelling of its guest, turned if needed so π ≤ δ | u on place 1 of 4: π = 1, δ = 2 |
| deep guest | π ≥ 5; needs u's side to have at least 11 nodes | |
| tight pair | two neighbouring guests on a stretch, both with δ ≥ 5 and at least one deep | impossible if guests have ≤ 11 nodes |
| junction, chosen stretch s(u), outweighed branch B(u) | a spine node with three spine neighbours; one of its three stretches; one of its other two sides | §5 |

**α-labelling in places.** Places on the two sides, each side using 0, 1, … once each, such that the n − 1 edge sums
(place + place) are 0, 1, …, n − 2, once each. (With sides of k and n − k nodes, label place x on the first side k − 1 − x
and place y on the other k + y: labels 0 … n − 1, the edge of sum s has length s + 1, and every edge joins a label below k
to one of at least k.) Turned inside out, a sum s becomes n − 2 − s, so it is still an α-labelling. Which side is called
first does not matter.

## 1. Input and tools

**Statement D** (README §43.4, **Proved**, computer-assisted), in the form used here.

> A run with at least 67 nodes (rich, at most 3 edges per node) has an α-labelling with its two spine ends on any two
> places, both counted from the bottom or both from the top of their sides, the smaller at most 4 and, if the smaller is
> 0, the larger at least 5 (and different places if the ends are on one side).

D excludes some pairs by a count mod 2; its Lemma 1
([`lobster_deg3_27dec.md`](lobster_deg3_27dec.md) §2) says a word with at least 6 letters has an excluded pair only if its
inner letters (at least 3 letters before and after) are all 1 or 3, or are 0 and 2 in turn. A rich run of 67 nodes has at
least 17 letters, so none is excluded, and it is neither of D's two exceptional lobsters (22 and 25 nodes).

**Sizes.** A run of n nodes has at least (n − 1)/3 nodes on each side (every node has at most 3 edges and every edge
touches the side). So a run of n₁ ≥ 3M + 16 nodes has at least **M + 5** on each side. A piece of a rich run is rich.

**Stacking** (Kotzig 1973, Lemma 5, **Classical**; proved here). Cut a tree into *blocks* 1, …, k (disjoint sets of nodes,
each inducing a subtree), each with its own α-labelling in places. Raise the places of block i, on each side, by the number
of nodes of that side in blocks before i. Each side is filled from 0, and with N_i the number of nodes before block i the
sums inside block i are N_i, …, N_i + |block i| − 2. Missing are N_2 − 1, …, N_k − 1, as many as the edges between blocks.
So we get an α-labelling if those edges take these sums once each. Let an edge join x (depth δ in its block i) and y (place
π in its block j > i).
* j = i + 1: the sum is N_i + |block i| − 1 − δ + π = N_j − 1 + π − δ: right **if π = δ**.
* j = i + 2: with β the nodes of block i + 1 on the side of x, the sum is N_j − 1 + π − δ − β: right **if π = δ + β**.

Places in the lowest block stay; depths in the highest block stay.

## 2. Guests

Each guest X_i gets one α-labelling, turned so that u_i is on place π_i with π_i ≤ δ_i. It may be turned back at will, so
u_i can be put on place π_i (depth δ_i) or on place δ_i (depth π_i). If X_i has at most M nodes then π_i + δ_i ≤ M − 2
(for M ≥ 2; both are 0 for a single node), so π_i, δ_i ≤ M.

Two neighbouring guests are a **tight pair** if both have δ ≥ 5 and at least one has π ≥ 5. The definition reads the same
from either end of the stretch. **Hypothesis on a stretch:** between the two guests of a tight pair the run has at least
2n₁ + 3 nodes. Guests of at most 11 nodes are never deep (π ≥ 5 needs π + δ ≥ 10, a side of 11), so never tight.

## 3. Theorem 1: both ends low

**Theorem 1.** A stretch satisfying the hypothesis has, for every p and e in {0, …, 4}, an α-labelling with the first spine
node on place p and the last at depth e.

*Proof.* If k = 0 this is D (place p from the bottom; the last node at depth e, so its place is at least 5 as the side has
at least 22 nodes). Otherwise take the blocks A0, X1, A1, …, X_k, A_k, and put u_i on place π_i. By §1 the two edges at
u_i need: the last spine node of A_{i−1} at depth π_i, and the first of A_i on place δ_i. So each run is asked only for its
two ends:

| run | first end | last end | why D gives it |
|---|---|---|---|
| A0 | place p | depth π₁ | from the bottom: p ≤ 4, the other at least 5 |
| A_i, π_{i+1} ≤ 4 | place δ_i | depth π_{i+1} | from the top: π_{i+1} ≤ 4, the other at least 5 |
| A_i, δ_i ≤ 4 | place δ_i | depth π_{i+1} | from the bottom: δ_i ≤ 4, the other at least 5 |
| A_k | place δ_k | depth e | from the top: e ≤ 4, the other at least 5 |

"The other at least 5": a number π or δ counted from the far end of a side of at least M + 5 nodes is at least
M + 4 − (M − 2) ≥ 5. So the two places also differ when on one side.

The only case left is an inner run with δ_i ≥ 5 and π_{i+1} ≥ 5. Then δ_{i+1} ≥ π_{i+1} ≥ 5, so X_i, X_{i+1} are a tight
pair and the run has at least 2n₁ + 3 nodes. Cut it between two letters into b (the shortest beginning with at least n₁
nodes, so at most n₁ + 3) and a (the rest, at least n₁). Ask b for (place δ_i, depth 1) and a for (place 1,
depth π_{i+1}). Both are pairs of D (from the top, resp. bottom, one number is 1 and the other at least 5). The edge from b
to a joins neighbouring blocks, depth 1 = place 1. ∎

## 4. Theorem 2: the far end high

**Theorem 2.** Let the stretch satisfy the hypothesis, and cut its last run A_k between letters as b a, each with at least
n₁ nodes. Let q be a place on the side of the last spine node z, and G the number of nodes on that side outside a. Then for
every p ≤ 4 and every q ≥ G + 1 there is an α-labelling with the first spine node on place p and z on place q.

*Proof.* Let d be 1 or 2, different from q − G. By Theorem 1 (the stretch with A_k replaced by b; the guests and the other
runs are unchanged, and b has at least n₁ nodes) there is an α-labelling of everything but a with the first spine node on
place p and the last node of b at depth d. By D label a with its first node on place d and z on place q − G: the smaller is
at most 4, neither is 0, and they differ. Stack a on top. The joining edge has depth d = place d, and z lands on
G + (q − G) = q. ∎

## 5. Theorem 3: junctions

**The trees.** T has a subtree, the spine. A node of the spine is *ordinary* (it carries a letter), a *guest node* u (the
rest of its guest hangs there), or a *junction* (three spine neighbours, carries nothing). A stretch is a maximal path of
non-junction spine nodes; it ends at two junctions, or a junction and a spine end. Every stretch is a stretch as in Words,
satisfying the hypothesis of §2 (so it starts and ends with a run); M is over all guests. Node counts include guests' nodes.

**Theorem 3.** Suppose there is at least one junction and each junction u can be given a chosen stretch s(u) (one of its
three) and an outweighed branch B(u) (on one of its other two sides) such that:
* a stretch chosen by one junction u begins, at u, with a run of at least 3·|B(u)| + 2n₁ + 50 nodes;
* a stretch chosen by both its junctions u, v does so at both ends, and has at least 3·(|B(u)| + |B(v)|) + 3n₁ + 100 nodes.

Then T has an α-labelling, so it is graceful.

*Proof.*

**5.1 A root.** *Some spine end lies in no B(u).* Let C(u) = T − B(u), a subtree containing u. If C(u) and C(v) are
disjoint (u ≠ v), then B(u) ∪ B(v) = T, so v ∈ B(u) and u ∈ B(v). s(u) is not on the side of B(u), hence not on the side of
v: it lies inside B(v), and so does u. So |B(v)| > |s(u)| > |B(u)|. Likewise |B(u)| > |B(v)|. So the C(u) meet two by two,
hence have a common subtree I (Helly property of subtrees). I contains spine nodes: a node of I off the spine hangs at a
spine node through which it reaches every junction. A spine node w of I lacks in I a spine neighbour y only if y ∈ B(u),
w ∉ B(u), that is w = u and y is its neighbour towards B(u). So a junction in I keeps two spine neighbours in I, and any
other spine node of I keeps all of its own. Take a leaf (or the only node) of the subtree of spine nodes of I: it has at
most one spine neighbour in I, so it is not a junction, so it has at most one spine neighbour in T: a spine end. ∎

Root T at such a spine end r. For every junction u, B(u) is a child branch, and s(u) is its parent stretch (**case (a)**)
or the child stretch of its other child (**case (b)**).

**5.2 A stretch chosen at both ends.** Let s run from u (nearer r) to v. Cut it: the upper piece is the shortest beginning
from u with at least 3·|B(u)| + 44 nodes (so at most 3·|B(u)| + 47). It lies in the run at u. The lower piece is the rest.
It is a stretch: its first run keeps at least 2n₁ + 3 of that run (if s has guests; if not, it is a single run of at least
3·|B(v)| + 3n₁ + 53), and it has at v the run of at least 3·|B(v)| + 2n₁ + 50.

**5.3 The induction.** For a junction u let R be its parent stretch, or, if that was cut, its lower piece. We prove, from
the leaves of the rooted tree upwards:
* **(P)** for every e ∈ {0, …, 4}, R with everything below u has an α-labelling with the upper end of R at depth e;
* **(Q)** in case (b), u with everything below it (R removed) has an α-labelling with u on a place d ≤ 4, d not depending
  on anything above u.

*A child branch not chosen by u* has an α-labelling with its node next to u at any depth f ≤ 4. If it is a single stretch
to a spine end: Theorem 1, read from the spine end (put the spine end on place 0, the node next to u at depth f). If it
goes to a junction w: (P) for w (its R is this whole stretch, which is not cut since u did not choose it).

*The bottom block.* Let B = B(u) with root b (its node next to u), S a chosen or upper piece starting next to u, and U the
node u with the first letter of S. Its spine node x has depth 0 and the labelling of U is:

| first letter | places: u — spine node · branch node · leaves | u on place d | u at depth |
|---|---|---|---|
| 0 | 0 — 0 | 0 | 0 |
| 1 | 0 — 0 · 1 | 0 | 1 |
| 2 | 1 — 1 · 0 · 0 | 1 | 0 |
| 3 | 1 — 2 · 0 · 0, 1 | 1 | 0 |

Let **A** be S without its first letter, a its first spine node, and β the number of nodes of B on the side of x (β ≤ |B|).
Blocks, low to high: **U, B, A**, with edges u–b and x–a (which skips B). By §1 they need: b on place p where p ≤ 1 is the
depth of u (B labelled with b at depth p and turned inside out), and **a on place β** (x has depth 0).

*Labelling A with a on place β and its far end at depth f ≤ 4.*
* If A has no guest: D. It needs a to have depth at least 5, that is, its side to have at least β + 6 nodes. A has at
  least 3·|B| + 40 nodes (S is at least 3·|B| + 44), so at least |B| + 13 on each side. And A has at least 67, since B
  contains a whole stretch.
* If A has guests: then S was not cut and its run at u has at least 3·|B| + 2n₁ + 50 nodes, so the first run of A has at
  least 3·|B| + 2n₁ + 46. Read A from its far end; its last run is that first run, cut as b a with a the shortest end
  containing the node a with at least max(n₁, 3β + 10) nodes (at most 3 more). What remains for b is at least n₁. So a has
  at least β + 3 nodes on the side of the node a. Theorem 2 with p = f and q = (size of that side in A) − 1 − β applies:
  q ≥ G + 1 because a has at least β + 2 nodes of that side. Turn the labelling inside out: the far end (place f) is at
  depth f, and a is on place β.

**Case (a):** s(u) = R, S = R read from u; its far end is the upper end of R. Let T′ be the other child branch. Blocks
**T′, U, B, A**: T′ has its node next to u at depth d (the place of u), and A is asked for a on place β and the upper end
at depth e. A is highest, so the end keeps depth e. This is (P).

**Case (b):** s(u) is a child stretch; S is it, or its upper piece if cut. Let Y be what lies beyond S, and d_A the depth
asked of A's far end:

| beyond S | Y | d_A |
|---|---|---|
| S reaches a spine end | none | 1 |
| S was cut: the lower piece and the junction w below it | (P) for w with e = 1, turned inside out: the upper end of the lower piece on place 1 | 1 |
| junction w with s(w) ≠ S (so w is in case (b)) | (Q) for w: w on place d(w) ≤ 4 | d(w) |

Blocks **U, B, A, Y**; A to Y joins neighbours, depth d_A = place in Y. So u with everything below is labelled with u on
place d (U is lowest), and d depends on the first letter of S only: **(Q)**. For **(P)** put one more block R below U:
by Theorem 1, read from its upper end, R has its upper end on place e and its end next to u at depth d. The edge to u joins
neighbouring blocks, depth d = place d. The upper end stays on place e; turn everything inside out. ∎ (5.3)

**5.4** At r a stretch runs down to a first junction u₀; only u₀ can have chosen it, so it is not cut, and (P) for u₀
labels all of T. ∎

## 6. Reader B's check

**Passed.** `sh notes/proofs/check_guests_B/run.sh` (about 12 minutes on 4 cores).
[`check.cpp`](check_guests_B/check.cpp) is written from this page; I did not build on the writer's or referee A's programs.
It builds whole trees with random guests (random trees of any degree up to 17 nodes with α-labellings found by search,
caterpillars to 40; u often the deepest node) and random rich runs at or near the least lengths, follows §3 to §5, and
tests each whole tree from the definition (every node one place, labels 0 … n − 1, lengths 1 … n − 1, α, the chosen ends).

| mode (seed) | trees right, of trees built | nodes |
|---|---|---|
| Theorem 1, up to 6 guests (1); up to 20 (6) | 400 of 400; 40 of 40 | 137 to 4,187 |
| Theorem 2, up to 6 guests (2) | 400 of 400 | 229 to 2,241 |
| Theorem 3, up to 3, 6, 12 junctions (4, 5, 7) | 200 of 200; 80 of 80; 10 of 10 | 520 to 78,046 |
| §7, up to 10 guests (3) | 400 of 400 | 136 to 2,642 |

The Theorem 3 runs include: case (a) 212 junctions, case (b) 461; beyond S nothing 328 times, a junction by (Q) 94,
**a stretch chosen twice 39**; A labelled by Theorem 2 (guests on the chosen stretch) 418 times, by D 255. Trees whose
compounding sizes passed the size cap (stretch 60,000, tree 150,000) were not built (9).

**Controls.** Each must be refused, and is: two places of one side exchanged (100 trees each for Theorems 1 and 2, 40
junction trees); one guest turned inside out in place (100 each; guests with π = δ are passed over, since turning those
keeps u's place and leaves a valid labelling); one joining edge moved to another node (100 each).

**Not independent.** The runs are labelled by `label()` of [`lib.h`](check_lobster_every_B/lib.h) (reader B of another
page); each result goes into a whole tree tested from the definition, so it can only fail to find one (none did).
Statement D itself was not rerun.

**Machine and hand.** Machine-only: Statement D (with its Lemma 1). Everything else is written above; the only finite table
is the four rows of §5.3, checkable on sight.

## 7. Lead (not refereed): only deep guests can clash

Turning a guest changes which of its two edges gets the small number, and §3 has not used that. Weaker hypothesis, same
conclusions for Theorems 1 and 2:

> Between any two **consecutive deep guests** (no deep guest between) there is either a run of at least 2n₁ + 3 nodes or a
> guest with δ ≤ 4.

*Proof.* Orient a guest with π ≤ 4 < δ so that its low number π faces right (its right run is asked for place π) if the
next deep guest to its right comes before any long run (≥ 2n₁ + 3) and any guest with δ ≤ 4; otherwise let it face left.
Take an inner run that is not long, between X and X′. If one has δ ≤ 4 it supplies the low number. If X is deep, X′ is not,
and no deep guest comes to the right of X′ before a long run or a δ ≤ 4 guest, so X′ faces left. ✓ If X′ is deep, X faces
right. ✓ If neither is deep and X faces left, then X′ faces left too. ✓ So every run that is not long has a low number at
one end, and D applies as in §3; a long run with two high numbers is cut as before. ∎

Consequences, if it stands: **one deep guest, of any size, never needs a long run**, and neither does any number of
non-deep guests of any depth; the hypothesis of §2 is the special case. The check's `lead1` mode builds exactly this
hypothesis (400 trees right). It should go to a referee before it is used.
