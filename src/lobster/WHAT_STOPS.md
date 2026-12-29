# What stops §43.10 from reaching all trees with at most 3 edges per node

**Found.** (1) The top junction needs nothing: three large branches of **any relative sizes** join at one node, because no
stretch is inserted there and nothing has to move. (2) With small branches, knowing where each root can stand is not
enough to build the junction: joining them as whole blocks reaches at most 2^(k+2) places of the junction's root (k plain
nodes above the junction), though the junction itself has almost every place. (3) Of the hypotheses, one is needed in
part: without "no long run of bare node, leg of 2, bare node, leg of 2" the statement is **false** at sizes as large as
we like. The others are limits of the method, as far as the evidence goes.

**Status:** (1) **Proved** (README §43.10, the top node; cite [reader B's file](../../notes/proofs/top_junction_B_29dec.md)); computer-assisted through Statement D like §43.10; (2) the census is an
**Observation** (complete, to 18 nodes); the bound 2^(k+2) is argued below; (3) the counterexample is argued below (the
count is the balance rule, README §41; mod 2 it is Brinkmann et al. 2012, **Classical**).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, rough labelling, root on top | as in [`long_arms_8_B_29dec.md`](../../notes/proofs/long_arms_8_B_29dec.md) §0 and §2 | |
| root place | the root's position among the nodes of its own colour, counted from the bottom | path a b c with root a: a can be on place 0 or 1 |
| slot set | all root places that some α-labelling of the branch allows (README §41) | path of 3 nodes, root at the end: both places |
| whole block | a branch labelled on its own and put into the joined labelling unchanged | |

## 1. The top junction takes any three branches

**Statement.** Take three branches N₁, N₂, N₃ as in §43.10 (single stretches or joins of height at most H ≥ 1), each
satisfying its conditions inside, with ℓ the fewest nodes on any end stretch of the three and condition 4 read with
2^(H+1) for 2^H; and suppose there is a number w, at least the nodes of every parent stretch, with
2^(H+1) (320 e + 1200) ≤ w ≤ ℓ/(100·8^H) (automatic if one of the three is a junction). Join their roots to one node u. Then the tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling).
**No condition compares the three branches.** (§43.10 asks one of the three stretches at the top to be short.)

![the top junction](../../figures/what_stops_top.png)

*Corrected 29 Dec after [referee A](../../tools/meet/referee/what_stops_A.md):* the condition on w was missing. Without it the statement **fails** for
three single stretches: the spider with three legs of 2 nodes (7 nodes) has no α-labelling.

**Why.** Let P be the smallest branch, F₂ and F₃ the others. Take P with its root on top at t (rough labelling), put u
just above the root's block, F₃'s line below P's and F₂'s above, with their roots free. u has no width, so every edge of P
keeps its gap halfway: no free end moves. The two new gaps need the root of F₃ at x₃ = |F₃| − t in its own line and the
root of F₂ at x₂ = |P| − t. Both lie inside their branches for every t strictly between 0 and |P|. The holes are small:
P misses at most β(P) values of t, a free root misses at most c(F) places, and by §2.5 and §2.3 of the proof file
β + c(F₂) + c(F₃) is at most about 0.3 ℓ, less than |P| ≥ ℓ. So a good t exists. The rounding (§3 there) needs a
new count (referee A): at most 10.5·2^H − 5 blocks, and 8K + 2E + 20 ≤ 2^H (30 e + 90) ≤ μ still holds. The edge A–u is pinned–pinned between neighbours, each piece still has at most one free end. ∎

**Checks** ([`stops/top3.py`](stops/top3.py), using reader B's code of §43.10 for the rule inside the branches and the
rounding): `python3 top3.py rough 300 SEED` for seeds 1, 2, 3: 900 triples of branches at the theorem's sizes, largest
up to 8,818 times the smallest, every gap re-checked, 0 failures. `python3 top3.py real N SEED`: whole trees (at sizes
smaller than the theorem asks, as in §43.10's check), labelled, stacked and tested from the definition: with N = 4 and seeds 1, 2, 3, 12 trees right (97,374 to 394,492 nodes,
largest branch up to 10.8 times the smallest), 0 wrong. Control (`real 2 3 control`, one free end moved by one place): 2 of
2 wrong. The program needs the piece oracle of `notes/proofs/check_long_arms_8_B` (compile `oracle.cpp`, set `ORACLE`,
`ulimit -s unlimited`).

## 2. Small branches: where the root can stand, and why that is not enough

**The exact state carries nothing but the root.** A real small branch has no slack: an α-labelling uses every edge
length once, so a gap that an arc crosses cannot be widened without relabelling. The best exact property is the slot set.

**Which branches have a full set** (every branch with at most 3 edges per node, the edge above the root counted;
[`src/slots/sets.cpp`](../slots/sets.cpp), `BAL=1 DEG=3 ./sets 1 18`):

| nodes | branches | every place | exactly what [balance](../../GLOSSARY.md#balance-rule) allows, not every place | fewer than balance allows, some | none |
|---|---|---|---|---|---|
| 8 | 46 | 31 | 0 | 12 | 3 |
| 10 | 207 | 154 | 2 | 46 | 5 |
| 12 | 983 | 891 | 0 | 89 | 3 |
| 15 | 10,905 | 10,783 | 22 | 95 | 5 (balance allows none) |
| 16 | 24,631 | 24,556 | 0 | 75 | 0 |
| 18 | 127,912 | 127,865 | 3 | 44 | 0 |

Since no branch of 16, 17 or 18 nodes has an empty set, **every tree with at most 3 edges per node on 16 to 18 nodes has
an α-labelling** (root it at a leaf). Observation.

**Joining them.** Take two branches X, Y, a junction u and k = 0 to 3 plain nodes above it. Join by the exact rule
(Kotzig 1973, Lemma 5, several blocks): X and Y whole, u and each plain node a block of its own, every order of blocks.

![share of the junction's root places reached](../../figures/what_stops_small.png)

[`stops/junction.py`](stops/junction.py), all X, Y with a junction of at most 17 nodes. At 17 nodes it reaches 34% (k = 0),
40%, 50%, 53% (k = 3) of the places the junction has; for k = 0, 1,949 of 31,380 junctions get none at all.

**Why (all sizes).** The root's place is the number of nodes of its colour in the blocks below it. That set of blocks is
a subset of the other k + 2 blocks, so there are **at most 2^(k+2) places**, however large X and Y are. A junction of n
nodes has about n/2. So no property of small branches that keeps them whole can reproduce itself. A branch has to be
**cut**, with both ends of each piece on chosen places. That is Statement D (§43.4), and it needs 22 nodes. So in the
present method the smallest branch at a junction is set by the pieces, and the next step down is Statement D for short
pieces (or a table of them), not a better property of the branch.

## 3. The hypotheses, one by one

| Hypothesis of §43.10 | Verdict | Where it enters, and what would replace it |
|---|---|---|
| Balance (bigger ≤ 2.9 × smaller) | **limit** | §2.5: the two "small branch first" rows end at 2S + w, the other two start at B − S + 2w. For B > 3S there is a hole of width B − 3S − w. A third way of placing the small branch, or §43.8's heavy stretch |
| Short parent stretches (≤ ℓ/(100·8^H)) | **limit** | §2.5: holes grow by 8 per level. Theorem 2 already removes the 8^H for lopsided branches; [page eleven](LONG_ARMS_11.md) partly for nearly equal |
| Shrinking upward (8 times) | **limit** | §2.3: a free root needs the stretches above to be small against its own. Filling a junction branch's free-root set from its whole root stretch would weaken it |
| Large sizes: K losses (cuts), 8K + 2E + 20 (margin), 22 (Statement D) | **limit** | §3: each is a rounding cost. Counting lengths per colour removes E; cutting inside a letter is not possible, so K stays |
| No three bare spine nodes | **limit** | enters only through Statement D and the colour count of §3. Needs D for bare paths |
| 15-letter condition, the half "all 1 and 3" | **limit** | enters through Statement D's excluded pairs: a piece of letters 1 and 3 fixes the parity of its end places. Ask the rough rows for places of that parity |
| 15-letter condition, the half "0 and 2 in turn" | **needed** (in some form) | counterexample below, at sizes as large as we like |
| Colour evenness (e) | **limit** | §3: D_x − D_y is replaced by the bound E. A rough model with two lengths per block would carry it exactly |
| At most 3 edges per node | **needed** as a bound of some kind (trees of diameter 4 that are not caterpillars have none, at every size: Rosa 1967); 4 instead of 3: **limit** of the table (§43.6 treats lobsters) | junctions of three, and Statement D |
| One short stretch at the top | **gone** (§1) | |

"Limit" means: we know no counterexample to the *conclusion* without it. Every tree with at most 3 edges per node on 16
to 18 nodes has an α-labelling (§2); the trees without one that we know are small (the five of §43.7, at most 12 nodes)
or excluded by the count mod 2.

**The counterexample.** Take any tree C in which every node has 1 or 3 edges, and put a new node in the middle of every
edge. Colour the old nodes black and the new white. If C has a nodes then a is even, there are a − 1 white nodes, and in
an α-labelling the edge sums of places are 0, …, n − 2, so the sum over all nodes of (edges − 1) × place is
(a − 1)(a − 2), an even number. The black nodes contribute 0 or 2 times a place; the white ones contribute their places,
which are 0, …, a − 2 once each, sum (a − 1)(a − 2)/2. That is odd when **a is a multiple of 4**. So there is no
α-labelling. ∎

![the smallest, on 7 nodes, and the next](../../figures/what_stops_parity.png)

With C made of long combs joined at junctions, these are trees of exactly the shape of §43.10, with branch sizes as we like,
heights and short parents, colour-even stretches, and stretches that read 2 0 2 0 … So condition 3 cannot simply be
dropped. It can be weakened (one stretch of another kind probably breaks the parity); we have not done that.

## 4. The zigzag trap (§32) and short parent stretches

§32 forbids a step that keeps the smaller tree's labelling, opens slots, and adds a leaf or pair. The rule of §43.10 adds
a whole branch F and a stretch of w nodes, and moves free ends by w; in the real tree the piece with a moved end is
labelled **again** (Statement D), which §32 lists as not ruled out. This does not depend on w: at w = 1, 2 or 3 the step
is still a relabelling. The trap would apply only to a step that moves no end at all **and** adds a bounded number of
nodes. §1 has steps that move nothing (w = 0), but there the added branches are unbounded. (§43.10 itself never has
parents of 1 to 3 nodes: condition 4 asks for 1,200 · 2^H or more.)

## 5. Nearly equal and lopsided junctions

§1 shows that at the top neither matters. Lower down, lopsidedness is the hole of §3's first row, and nearly equal
branches are [page eleven](LONG_ARMS_11.md). **A lead, not checked:** at a junction with *no* parent stretch nothing
moves either, but its root cannot then be made free, so it can only be the first branch P. Junction next to junction
could be allowed where the sibling branch has a parent stretch; the two missing rows of §2.5 then have to be found.

## 6. Not done

No referee, no Lean. §1's whole trees are smaller than the theorem asks. No attempt on four steps from a path. No
literature search beyond our notes.
