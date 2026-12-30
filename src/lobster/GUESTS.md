# Guests: any small tree with an α-labelling can sit on a long stretch

**Status of this first part: Proved** (computer-assisted through Statement D; README §43.11; the text to cite is
[reader B's file](../../notes/proofs/guests_B_29dec.md), whose definition of a tight pair replaces the one below).

**Result.** Take a long piece of lobster
and let some spine nodes belong to other trees: **any** trees that have an α-labelling, joined at **any** of their
nodes, of any degree. If enough ordinary spine stands between these *guests*, the whole tree has an α-labelling, with
the two spine ends on chosen places. Guests of at most 10 nodes need 67 nodes of ordinary spine between them. The same
argument carries the junction theorem of README §43.8 over to stretches with guests.

![two guests on a stretch, and the order in which the pieces are stacked](../../figures/guests.png)

*Example.* Take any tree on 10 nodes that has an α-labelling, say a star with 9 leaves. String five copies, hanging by
any node, on a lobster spine with 67 or more nodes between neighbours and before and after. The tree has an α-labelling.

## Words

| word | meaning | example |
|---|---|---|
| letter | what an ordinary spine node carries: 0 nothing, 1 a leaf, 2 a leg of 2 nodes, 3 a node with two leaves | 2 1 1: 7 nodes |
| run | consecutive ordinary spine nodes with what they carry; here always with no three 0s in a row, no 8 letters in a row that are all 1 or 3 or are 0 and 2 in turn ([mixed](../../README.md#438-spines-that-branch-any-number-of-times-one-heavy-stretch-at-each-junction)), and at least n₁ nodes | A0 in the picture |
| guest X, its node u | a tree with an α-labelling, one of whose nodes is a spine node; u carries no letter | the orange trees |
| M | the most nodes in a guest | 5 in the picture |
| n₁ | max(67, 3M + 16); it is 67 for M ≤ 17 | |
| [side](../../GLOSSARY.md#side), place, depth | colour the nodes in two colours, ends of an edge differing; places 0, 1, 2, … on a side; depth = (size of side) − 1 − place | |
| π, δ | the place and the depth of u in the labelling of its guest, turned (place ↔ depth) if needed so that π ≤ δ | u on place 1 of 4: π = 1, δ = 2 |
| tight pair | two guests next to each other on the stretch with δ > 4 for the first and π > 4 for the second | impossible if guests have at most 10 nodes |

## The two inputs

* **Statement D** (README §43.4, **Proved**, computer-assisted). A run of at least 67 nodes can be labelled with its two
  spine ends on any two places, counted both from the bottom or both from the top, the smaller at most 4 and, if it is
  0, the larger at least 5 (different places if on one side). Mixed runs of this size have no excluded pairs and are
  not the two exceptions.
* **Stacking** (Kotzig 1973, Lemma 5; **Classical**; proved in
  [`long_arms_4_B_29dec.md`](../../notes/proofs/long_arms_4_B_29dec.md) §3). Label the pieces of a path alone, then give
  them the places in order, piece after piece, on each side. The result is an α-labelling if, at each joining edge,
  the depth of the node in the lower piece equals the place of the node in the upper one.

A run of n nodes has at least (n − 4)/3 nodes on each side, so a run of n₁ nodes has at least M + 4.

## Theorem 1: any number of guests

Let the stretch be A0, u₁, A1, u₂, …, u_k, Ak, with guest X_i at u_i and A0, …, Ak runs; between the two guests of a
tight pair the run has at least 2n₁ + 3 nodes. **Then for every p and e from 0 to 4 there is an α-labelling with the
first spine node on place p and the last spine node at depth e.**

*Proof.* Stack A0, X1, A1, X2, …, Ak. Give X_i its labelling with u_i on place π_i ≤ δ_i (an α-labelling turned
inside out is one). The rule asks: the last node of A(i−1) at depth π_i, and the first node of A_i on place δ_i. So
each run is asked for its two ends alone:

| run | first end | last end | why D gives it |
|---|---|---|---|
| A0 | place p | depth π₁ | from the bottom: p ≤ 4, and the other is at least 5 |
| A_i, π(i+1) ≤ 4 | place δ_i | depth π(i+1) | from the top: π ≤ 4, and the other is at least 5 |
| A_i, δ_i ≤ 4 | place δ_i | depth π(i+1) | from the bottom |
| Ak | place δ_k | depth e | from the top: e ≤ 4 |

"At least 5": π ≤ δ ≤ M − 2 and a side has at least M + 4 nodes. A run between the guests of a tight pair is cut into
two runs b, a of at least n₁ nodes each (letters have at most 4 nodes): ask b for (place δ_i, depth 1) and a for (place
1, depth π(i+1)); both are pairs of D, and the joining edge has depth 1 = place 1. ∎

Guests with at most 9 nodes on u's side have π ≤ 4, so they never form a tight pair.

## Theorem 2: the far end anywhere in the last run

If moreover Ak has at least 2n₁ + 3 nodes, cut it as Ak = b a (both at least n₁). **Then every p ≤ 4 can be combined with
every place q of the last spine node with q ≥ G + 1**, where G is the number of nodes on q's side outside a.

*Proof.* As above, with b asked for (place δ_k, depth d) and a for (place d, place q − G), where d is 1 or 2, not equal
to q − G if the two ends of a are on one side. Both are pairs of D: the smaller number is at most 4 and neither is 0. ∎

## The junction theorem of §43.8 with guests

**Statement.** README §43.8, where stretches may carry guests: every stretch is made of runs and guests as in Theorem 1;
a stretch chosen by a junction u, with outweighed branch B(u), **begins at u with at least 3·|B(u)| + 2n₁ + 50 nodes
free of guests**; a stretch chosen from both its ends has that at both ends and at least 3·(|B(u)| + |B(v)|) + 3n₁ + 100
nodes. Node counts include the guests' nodes. Then the tree has an α-labelling.

**Changes to [`long_arms_4_B_29dec.md`](../../notes/proofs/long_arms_4_B_29dec.md) §4.** Everything not listed stands.

* §4.1 (finding a root) uses only that a chosen stretch outweighs its branch by 22 nodes. ✓
* §4.2 (cutting a stretch chosen twice): take as upper piece the shortest beginning from u with at least
  3·|B(u)| + 44 nodes. It lies in the guest-free part, and the lower piece still begins at the cut with n₁ guest-free
  nodes and has v's guest-free part at its other end.
* §4.3, every piece asked only for two ends at opposite rims (a child stretch alone; R in (b)): Theorem 1 instead of D.
* §4.3, the choice of m: **always m = 1**, so U is u and one letter, δ = 0, and β = the number of nodes of B(u) on the
  side of U's last spine node (β ≤ |B(u)|). "Room in A" is replaced by the next line.
* §4.3, A (the rest of S) is asked for its near end a on place β and its far end within 4 of a rim. Read A from the far
  end and turn it inside out: this is Theorem 2 with q the depth β, and it applies if the part of A's first run that
  plays the role of "a" has at least β + 2 nodes on a's side. A part of max(n₁, 3β + 10) nodes has; with b (n₁ nodes)
  and U's letter this is within the 3·|B(u)| + 2n₁ + 50 asked. If A has no guest, D applies as before.

So (P) and (Q) go through unchanged, and §4.4 concludes. ∎

## The score

* **Which branches:** any tree with an α-labelling, hung by any node, any degree: all caterpillars (Classical), the
  trees of §43.7 but five, every tree our theorems make, and every tree with at most 3 edges per node on 16 to 18 nodes
  (Observation, [`WHAT_STOPS.md`](WHAT_STOPS.md) §2).
* **How far apart:** 67 nodes of lobster for guests of at most 10 nodes; for larger ones 67 to 137 up to 17 nodes, and
  about 3M to 6M beyond.
* **Not covered:** a far end among places below a guest (needed by the free points of §43.10's rough labellings, so
  **[`long_arms_8_B`](../../notes/proofs/long_arms_8_B_29dec.md) and `long_arms_12_B` are not extended**); guests near a
  junction of §43.8; guests with no α-labelling; closer guests (the second question of the brief was not studied; D
  itself starts at 22 nodes, so 67 is what this short proof asks, not a measured limit).
* **A lead, not checked.** With one guest and both ends low, order the pieces so that the run before the guest is split
  into three and its top part skips the others; every piece is still a pair of D. It reaches far ends below the guest
  except in a band of places whose width I have not bounded.

## Checks

`sh src/lobster/guests/run.sh` (about 20 minutes, no single command over 4). Each tree is built from random runs and random guests with an
α-labelling, and the labelling is tested on the whole tree from the definition; the runs are labelled by direct search.

* `check.cpp`, Theorems 1 and 2: about 1,200 trees, guests of 1 to 17 nodes, up to 8 guests, to 888 nodes: **0 wrong**.
* `junction.cpp`, one junction of §43.8 in case (a), guests on the chosen and the side stretch (the branch B kept
  guest-free): 32 trees to 688 nodes, **0 wrong**. Case (b) and the doubly chosen stretch were not built.
* **Controls** (one joining edge moved): 50 of 50 wrong.

## Nearest work

Kotzig 1973, Lemma 5 (the joining used here) and Theorem 6 (a long enough path added to any tree gives an α-labelling).
Barrientos and Minion 2016 join α-labelled trees of matching sizes. A paper on pendent paths that may be replaced by
equivalent α-trees ([EJGTA](https://ejgta.org/index.php/ejgta/article/view/1036)) was seen only in a search summary and
**not read**. A statement of the form above was not found in that one search or in our notes.

## Second part: the far end on any place does not follow from this step

**Fails (as a method): the three-piece stacking R1, a, R2 does not put the last spine node on every place when the stretch has
guests.** So the three theorems of README §43.10 are **not** obtained with guests here. Nothing below says that such labellings
do not exist.

![the three blocks and the two edges](../../figures/guests_second.png)

Setting (the helm's): first spine node on place p ≤ 4, last on a place x. R1 is the first c nodes, a the last, guest-free
piece, R2 what lies between. A node on place p ≤ 4 must be in the lowest block (every higher block starts above the nodes of
that colour below it), so R1 is lowest.

1. **Order R1, R2, a.** Then x is at least the nodes of x's colour in R1 and R2 together: the high far ends, which Theorem 2
   already gives.
2. **Order R1, a, R2: which edge takes which boundary is forced.** The two edge sums left over are |R1| − 1 (at R1 | a) and
   |R1| + |a| − 1 (at a | R2). The edge a–R2 joins two nodes of different colours that both lie above R1, so its sum is at
   least |R1|. It takes the upper one. The edge R1–R2 therefore takes |R1| − 1. If the R1 end is at depth δ, the R2 end at
   place e, and β is the number of nodes of a on the colour of the R1 end, its sum is |R1| − 1 − δ + e + β. So **δ = e + β**.
   This is the brief's case (i). Case (ii), the edge R1–R2 on the upper boundary, cannot happen.
3. **What R2 is then asked for.** Its first spine node on place e, its last on the place d equal to the depth of a's first
   node. Both are counted from the bottom. Statement D on a lets x = (R1's nodes of that colour) + y move freely only if d ≤ 4;
   if instead y is within 4 of a rim of a, d is free and x is set by the choice of c.
   * e ≤ 4 and d ≤ 4: both ends low. Theorem 1 supplies one end at each rim, and a chain of blocks has only one lowest
     block. So R2 must be guest-free. Then every guest is in R1, x is at least the side of everything up to the last guest,
     and this is again Theorem 2's range.
   * e or d large: R2 is the same problem again. e = δ − β, and δ needs R1 to end in a guest-free run with more than δ
     nodes of that colour. We tried repeating with either number as the free one: the free number at the next level is
     smaller than at this one (by at least the guest part of that level's first block), and the first one is bounded by
     the length of a run between guests. So only a bounded number of guests gets passed. This is not a proof that no
     arrangement of blocks works.

So the windows argument (choose c away from the guests) is not where it breaks. It breaks because R2 carries guests and needs
both ends at the same rim. A program that stacked the pieces with δ small and e large (the edge sums as in the rough sketch)
built trees with repeated edge sums, which is how this was found.

**Lead, not checked.** Cut a long guest-free run into **two** pieces and use each with one end free, as
[long_arms_8_B](../../notes/proofs/long_arms_8_B_29dec.md) §2 does. Guest blocks only climb the line; such pairs could bring
the path back down. That is a rough labelling with many blocks, not one step.

## Third part: a tip on every end stretch

**Result (**Proved**, computer-assisted, 30 Dec 2026, with the size condition of the lemma read as g ≤ f − 6m; clean proof: [`tips_B_29dec.md`](../../notes/proofs/tips_B_29dec.md)).** The three theorems of README §43.10, and the top node over them,
stay true when **every end stretch ends in a tip**: a tree G joined by one of its nodes to the far end of the stretch, where

* G has an α-labelling with the joining node within 4 of an end of the numbers of its colour (place or depth π ≤ 4);
* the two colours of G differ in number by at most d;
* G has at most 9/10 as many nodes as the stretch it hangs on.

G need not be a lobster. It may be a lobster stretch with guests (Theorem 1 gives π ≤ 4), if its colours differ by at most d.
Changes to the theorems: "nodes of a branch" counts the tips; "end stretch of ℓ nodes" means the stretch without its tip;
every parent stretch (and the top theorem's w) has at least 2^H (480e + 40d + 1600) nodes, and twice 2^H (800e + 60d + 2500)
for the top node. Everything else is as before.

![the four arrangements](../../figures/guests_tip.png)

The same four on one real tree of 18 nodes, in the same colours (left the tree, right the linear diagram;
[`tip_example.py`](../figs/tip_example.py)). The sizes are far below the theorem's; only the order of the pieces is meant.

![one tree, cut and stacked in four ways](../../figures/guests_tip_example.png)

### Words

| handle | plain meaning | example |
|---|---|---|
| F | the end stretch without its tip, f nodes | the last 100,000 spine nodes and their leaves |
| G, tip | the tree hung on F's far end, g nodes | any path, or a star joined at its centre |
| composite | F together with G | |
| p0, p1, p2 | F cut in up to three, from the root end | |
| margin m | how far inside its block a free end must be ([8B] §2) | under 1.4 times the longest parent stretch |

### The one new lemma

[8B] is [long_arms_8_B](../../notes/proofs/long_arms_8_B_29dec.md). Its junction rule, and those of
[long_arms_12_B](../../notes/proofs/long_arms_12_B_29dec.md) and
[top_junction_B](../../notes/proofs/top_junction_B_29dec.md), use an end stretch only through two sets: the places where its
root can be on top, and where a free root can be. So it is enough that the composite, of size s = f + g, has the same sets as
a single end stretch of that size.

**Lemma.** If g ≤ f − 8m, the composite has a rough labelling with (a)–(d) and root on top at every t in [m, s − m] and at
t = s, and with root free at every x in [m, s − m].

In the tables a piece's *first* end is toward the root, its *last* toward the tip. B = pinned on the bottom rim, T = on the
top rim, F = free. Blocks are listed from the bottom of the line. p0 holds the root on its top.

| | blocks | sizes | p0 first, last | p1 first, last | p2 first, last | G's node | root at |
|---|---|---|---|---|---|---|---|
| I | p0 p1 G | p0 = t, p1 = f − t | T, B | F, T | | bottom | t in [m, (f−m)/2] |
| II | p0 p1 p2 G | p0 = t, p1 = m, p2 = f−t−m | T, F | T, B | F, T | bottom | t in [2m, f−3m] |
| III | G p2 p0 p1 | p0 = m, p2 = c, p1 = f−m−c | T, B | F, B | F, B | top | g+c+m, in [g+3m, g+f−2m] |
| IV | p2 G p0 p1 | p1 = r ≤ 3m, p0 = a, p2 = f−r−a | T, F | T, B | F, T | bottom | g+f−r, in [g+f−3m, g+f−m] |
| top | G p0 | p0 = f | T, B | | | top | s |
| free, G above | p0 G | p0 = f | F, T | | | bottom | x in [m, f−m] |
| free, G below | G p0 | p0 = f | F, B | | | top | g+x, in [g+m, g+f−m] |

In IV take a = the larger of g + m and r + m. The cut edges are p0–p1, p1–p2 and (last piece)–G. Their boundaries, each with
the two points halfway round it:

* I: p0|p1 (p1 free at 2t); p1|G (both pinned).
* II: p0|p1 (p0 free at t − m); p1|p2 (p2 free at t + 2m); p2|G (both pinned).
* III: p0|p1 (p1 free m above it); p2|p0 takes p1–p2 (p2 free m below it); G|p2 (both pinned).
* IV: p0|p1 (p0 free r below it); G|p0 takes p1–p2 (p2 free at distance a − g below G); p2|G (both pinned).

(a): the only edges over the boundary above the root's block have a free end. (b): an edge with two pinned ends joins two
neighbouring blocks: the junction rule's argument for old pinned–pinned edges asks only that they be neighbours. (c): no
piece has two free ends; two pinned ends of a piece are at opposite rims. (d): free points are at least m inside and pieces
at least m long. The root-on-top ranges of I–IV and "top" together cover [m, s − m] and s since g + 3m ≤ f − 3m. The two
free rows cover [m, s − m] since g ≤ f − 2m. ∎

So the composite loses no more than a single stretch does, and the rules on the sizes go through with the composite's size.

### From rough to real

[8B] §3, with three changes.

1. **The edge F–G** has two pinned ends in neighbouring blocks. Its sum is right exactly when the depth of its end in the
   lower block equals the place of its end in the upper one. Take both equal to π, the place of G's joining node (turn G
   inside out if it has to be π deep).
2. **F's last piece** is asked for place or depth π instead of 0 or 1. π ≤ 4, and its other end is pinned at the opposite rim
   or free (q ≥ 8, c ≥ 7), so counted from the same side it is at least 5. Statement D applies as before.
3. **G is not cut**, so it adds no rounding error, but an edge that skips it feels its colour difference. Blocks K ≤ 6·2^H
   (each end now up to three pieces and G), E ≤ 6·2^H (2e+1) + 2^H d, so 8K + 2E + 20 ≤ 2^H (24e + 2d + 80) ≤ μ by the
   new bound on parent stretches. For the top node, three branches: K ≤ 18·2^H + 1 and the same count with the second bound. ∎

The size bound: m < 1.4 W and W ≤ ℓ/400 at worst, so 8m < 0.03 f, and g ≤ 0.9 f is enough.

**What the colour bound d is for.** It is what this argument needs, not a known limit. A tip with a large colour difference
shifts the free places by about that much.

### Check

[`fit.cpp`](guests/fit.cpp): `./fit HEIGHT COUNT SEED [control]` builds whole trees of height 1 or 2 with a tip on every end
stretch (random α-trees of 1–17 nodes, or lobster words of 30–101 nodes), by these arrangements and the junction rule, at
small sizes (margins 28 nodes, not the theorem's sizes), and tests the labelling from the definition. A draw whose free end
falls outside its block is dropped. `AR=0…3` forces arrangement I–IV, `BIG=1` a long tip on the second branch.
Height 1: over 150 trees of 204–594 nodes, every one of I–IV among them, 0 wrong. Height 2: 9 trees of 377–510 nodes, 0 wrong.
Control at height 1 (one joining edge moved): 40 of 40 wrong; the height-2 control ran out of time and gave nothing. IV is hit rarely at these sizes (2 trees).
