# Every place of every node, for a wider class of caterpillars

**Theorem U.** *Let T be a [caterpillar](../../GLOSSARY.md#caterpillar) with n ≥ 16 nodes and at most 3 edges per node. Walk along the inner path (all nodes that are not leaves) and mark its nodes with exactly two neighbours, the two ends of the inner path aside. Suppose*

1. *no three marked nodes follow each other directly, and*
2. *the two sides of T can be named E and O so that in **every** stretch of the inner path the marked nodes on O outnumber those on E by at most 1.*

*Then in [α-labellings](../../GLOSSARY.md#alpha-labelling) of T every node v takes every place of its side, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

![in the class and not in the class](../../figures/catpos_wide.png)

[The same-side theorem](THEOREM.md) (**Proved**, 24 Dec 2026) is the case "no marked node on O" (condition 1 is then automatic). Now marked nodes may lie on both sides, and there may be any number of them on O, as long as they never pile up there.

**Corollary 1.** *Every node of T can get the number 0 in a graceful labelling (T is 0-rotatable).* A further case of Conjecture 2 of Luiz, Campos and Richter 2020. For the tree with one leaf at every inner spine node and two at the ends of the inner path (one per even size) this is Chung and Hwang 1981 (**Classical**), and their labellings are α-labellings in every case tried ([notes](../../notes/pdf_batch5_24dec.md)). In the word of Makadia, Karavadiya and Kaneria 2019, the trees of the class are *universal α-graceful*.
**Corollary 2.** *Take two trees of this kind and join any node of one to any node of the other by an edge. The new tree has an α-labelling.*
(Both follow as in [THEOREM.md](THEOREM.md).)

**Status.** **The argument is complete, with a computer-checked base, and referee A lets it stand ([report](../../tools/meet/referee/wide_A.md), own programs for Lemma 2 and the base 31 to 64); reader B is at work, so it is not marked Proved yet** (24 Dec 2026). By hand: joining two pieces (Lemma 1). By hand from 104 nodes on, by computer for all sizes from 65: that a cut always exists (Lemma 2; [hand proof](LEMMA2.md), 24 Dec, not yet read by anyone else), the base from 31 to 64 nodes with nothing open (§4), and 16 to 30 nodes (§5). Literature: the searches recorded in THEOREM.md found no statement on every place; Cahit 2002, read 24 Dec by the helm, treats diameter less than 5 only, no overlap; nearest known result: Chung and Hwang 1981 (the same number of leaves at every inner spine node; place 0; details in THEOREM.md). No new search was made for this class, and nothing is claimed as new.

**At 15 nodes** one place is missing: word 0101100110, spine node of step 8, place 3 of 0 … 6 (impossible, complete search). At 14 nodes 6 of 79 words miss a place.

## Words

| Handle | Plain meaning |
|---|---|
| word, step, side, place, depth, inside out, x, y, z, u, P, Q, R_x … | as in [THEOREM.md §1](THEOREM.md). 1 = spine node with one leaf, 0 = bare spine node; w = x\\|y; z = last node of x on side P, u = first node of y on side Q; R = side of v; R_x = number of nodes of x on side R |
| interior 0 | a letter 0 that is not the first or last letter |
| class U | words with no 000, for which a side E exists such that in every stretch of the interior (#0 on O) − (#0 on E) ≤ 1. A stretch of a word in U is in U |
| two-node | node with exactly two neighbours: the interior 0s, and an end letter 1 |
| wish | for the first and for the last spine node: a parity, and either "not on the first 5 places" or "not on the last 5" |
| demand | v on place t, and a wish for the first and for the last spine node (none for the spine node of v's own step) |
| x is *free* | x has an interior 0 (z is not interior in x). y is *free*: y has an interior 0 other than v |
| tight | the four shapes of §1 |

T gives a word of U: start (and end) with 1 where the end of the inner path has one leaf, with 0 1 where it has two. The interior 0s are the marked nodes, and 000 does not occur.

## 1. Which demands are excluded

**Balance rule mod 2** ([THEOREM.md §1](THEOREM.md)): the sum of the places of all two-nodes has a parity that depends only on the sizes of the sides.

**Tight shapes.** All interior 0s of w form one run of r ≤ 2 letters beside v, at an end of the word (here the left one, a = first letter, then the run, then only 1s, then the last letter b):

| shape | word | v | on place 0 this forces | unless the first spine node is wished |
|---|---|---|---|---|
| A | 1 0^r 1 … 1 b, r = 0, 1, 2 | leaf of step 1 | step 1 on 0, the run on 1, 1 | (no wish there) |
| B | 0 0^r 1 … 1 b, r = 1, 2 | node of step 1 | the run on 0, 1 | (no wish there) |
| C | a 1 0^r 1 … 1 b, r = 1, 2 | leaf of step 2 | the run on 1, 1 | r = 1: odd, not last 5. r = 2: not last 5 |
| D | a 0 0 1 … 1 b | node of step 2 | the next 0 on 0 | even, not last 5 |

(Look at the sums 0, 1, 2 in turn: a leaf on 0 has its neighbour on 0, a sum 1 must then be an edge 0 – 1 at that neighbour, and so on; the wish in the last column is the one that lets the first spine node take that sum instead.) The same at the right end, and for the last place, by turning inside out.

**A demand is excluded** if the places of *all* two-nodes are known mod 2 (from t, from the wishes, and from the forced run when a tight pair stands on its first or last place) and their sum has the wrong parity. All other demands are **allowed**.

Two remarks. (i) In shape B with b = 0 nothing is excluded: the zigzag labelling has its end on place 0, so its parities are right. (ii) If a word has no two-node at all, nothing is excluded, as it has some α-labelling. The table was compared with a plain search over the sums 0 to 5 ([`tight.py`](tight.py)): 41,976 demands at 31 and 32 nodes, no difference. (The proof uses only that every *allowed* demand is met.)

**Claim J(w, v).** *Every allowed demand of (w, v) is met by an α-labelling.* **For every word of U with n ≥ 31 nodes and every v, J(w, v) holds.**

*From the claim to the theorem.* v on t with some allowed wishes is needed. If v is not the only two-node, there is another two-node: an end letter 1, whose wish we choose, or an interior 0. If all other two-nodes are interior 0s and none is outside a forced run, choose the wish of the last column (C, D); in A and B with an end letter 1 at the far end choose its parity; with a far end 0, remark (i) covers B, and in A the end node itself is a two-node whose place is the zigzag's. If v is the only two-node, the balance rule fixes the parity of t. ∎ (16 to 30 nodes: §5.)

## 2. One cut

**Lemma 1.** *Let w = x|y be cut after step c, v at a step ≥ c + 2, at least 7 nodes on each side in each piece, J(x, z) and J(y, v) true, and*

* **U1** R_x ≤ R_y.
* **U2** Q_y − P_x ≤ 5; or = 6, if x and y are both free and (y, v) is not tight.
* **U3** x is free, or z has a leaf, or the first letter is 0.
* **U4** y is free, or u has a leaf, or the last letter is 0 and v is not an interior 0.
* **U5** (x, z) is not tight, except shape B with first letter 0. (y, v) is not tight at the end of u. If (y, v) is tight at the far end, then u has a leaf, and x is free or R_y ≥ R_x + 2. ("Tight" here means the shape alone, whatever the wishes are.)

*Then J(w, v). The mirror image holds too.*

*Proof.* Take an allowed demand; turning inside out if needed, t ≥ R_x (U1). Ask y for v on t − R_x, for u "not on the last 5" with a parity π, and for the last spine node the same wish as in w (parity shifted). It returns u on a place d ≤ Q_y − 6. Ask x for z at depth d and for the first spine node the same wish as in w. If d ≤ P_x − 1 both exist and join to a labelling of w ([joining rule](THEOREM.md)); "not on the first 5" for the last spine node and "not on the last 5" for the first are free, as the other piece has at least 7 nodes on that side.
*d ≤ P_x − 1:* clear if Q_y − P_x ≤ 5. If it is 6, choose π so that Q_y − 6 has the other parity; both pieces are free and not tight, so every π is allowed.
*A choice of π for which both demands are allowed.* If x is free, every π is allowed in x. If x is not free and z is bare, the first letter is 0, x has no two-node, and again every π is allowed (remark (ii)). If x is not free and z has a leaf, z is a two-node of x and all others are known: exactly one π is allowed in x. The same for y when (y, v) is not tight. So the only case to look at is *exactly one π in x and exactly one in y*. Then z and u have leaves, the two-nodes of w are those of x and y other than z and u, all of them are known, and the demand on w is allowed, so their sum is right. The sums of x and y add up to that of w plus (place of u) + (depth of z), which is even, up to a constant that is the same for all fillings; as in [THEOREM.md §3](THEOREM.md), case 2, the π allowed in y is the π allowed in x.
*(y, v) tight at the far end.* If v is on its far extreme place in y, it is on that place in w. The forced run is the same in both, since the letters and the wish there are the same. If x is free, take the π (u is a two-node of y) that makes the sum right in y. If x is not free and z has a leaf, w is tight in the same shape, and the last argument applies with the forced places counted as known. If x is not free and z is bare, then x = 0 1 … 1 0 by U3; it has no two-node, every π is allowed in x, and we take the π that makes the sum right in y. (This last case was missing; found by referee A.) If v is on the other extreme place, t = R_x; turn the demand on w inside out: v is then asked on R_y − 1 − R_x of y, which is not extreme if R_y ≥ R_x + 2. If only "x is free" is given, take the π that makes the sum right in y (if y's sum is known at all). ∎

## 3. Why a cut exists

Let z be on E and u on O, and take the last such cut with R_x ≤ R_y. One step further to the right adds at most 2 to R_x − R_y, two steps at most 4, so R_y − R_x ≤ 3. Every step puts one node on its own side and, if it has a leaf, one on the other. So for each piece: (nodes on O) − (nodes on E) = (0s on O) − (0s on E), end letters included. In the interior of w this is at most 1 by the class, and the end letter of w adds at most 1. If v is on E, Q_y − P_x = O_y − E_x = (R_y − R_x) + (O_y − E_y); if v is on O, it is (R_y − R_x) + (O_x − E_x). Either way at most 3 + 2 = 5: **U1 and U2 hold for the cut nearest the balance point.** That is the whole reason for the margin 5, and in general a surplus of β needs the margin β + 4.

U3, U4, U5 can fail only if one of the pieces has almost no interior 0. Then the neighbouring cuts have to be tried.

**Lemma 2.** *Let w be in U with n ≥ 65 nodes. For every v there is a cut, or a cut of the mirror image, that meets U1 to U5, with |R_x − R_y| ≤ 5 and no piece on the list of §4.*

*Proof (finite check, two programs).* **(a) Without looking at the size of the pieces.** U1 to U5 depend only on the 16 letters around the balance point, on R_x − R_y there, and on these facts about the two far parts: the end letter, whether there is an interior 0, the surplus (#0 on O) − (#0 on E), and, if v is there, whether v is bare, whether there are other 0s, and whether it is tight. [`window.cpp`](window.cpp) runs through all combinations: 11,722 windows, 1,692,785,934 states, **none without a cut**, |R_x − R_y| ≤ 5 always. (Surpluses below −14 behave like −14.) The far parts have at least 3 letters for n ≥ 63: if there are at most 11 letters left of the balance point, R_x ≤ 11, R_y ≤ 13, and n ≤ 22 + 3·13 + 1 = 62.
**(b) Small pieces.** J is available for pieces with at least 31 nodes, and for those of 18 to 30 nodes that are not on the list of §4. A piece with at most 30 nodes and |R_x − R_y| ≤ 5 leaves few possibilities; [`small.cpp`](small.cpp) writes that piece out in full (and 9 letters more), keeps the other side abstract, and asks for a cut with y ≥ 31 nodes: from 70 nodes on there always is one. For 65 to 69 nodes, 35,860 written-out beginnings are left; [`cuts.cpp`](cuts.cpp) goes through all their completions (7,453,116 words, 488,818,191 pairs): **none without a cut** ([log](tables/wide_65.txt)). ∎

**From 104 nodes on there is now a proof by hand: [LEMMA2.md](LEMMA2.md)** (allowing |R_x − R_y| ≤ 8). With it the window check (a) is needed only for 65 to 103 nodes. The way of naming the four nearest cuts follows reader B's proof for the same-side class ([`sameside_24dec.md`](../../notes/proofs/sameside_24dec.md)).

*Dead end, kept:* if 000 is allowed at an end of the word, the words 0 0 0 1 … (v = step 2) are the only ones without a cut, for all sizes. As trees they are 1 0 1 …, so nothing is lost by leaving them out.

## 4. The base: 31 to 64 nodes

| nodes | program | result |
|---|---|---|
| 16 to 24 | [`unify.cpp`](unify.cpp), tables to 15 nodes, one join, search | only a list of the pairs not settled |
| 25 to 34 | the same, tables to 24 nodes | pairs not settled: 538, 209, 114, 46, 10, 9 at 25 to 30 nodes, **0 at 31 to 34** (at 34: 66,463 words, 581,224,772 demands) |
| 35 to 64 | [`cuts.cpp`](cuts.cpp) (pairs with a cut by U1–U5), then [`mid.cpp`](mid.cpp) (demand by demand through every cut, then search); [`wide_base.sh`](wide_base.sh) | **0 open** at every size (5 and 8 pairs at 37 and 38 nodes needed a longer search). At 64 nodes: 698,873,423 words, all but 14 pairs have a cut by U1–U5, and those 14 are met demand by demand ([cuts](tables/wide_cuts.txt), [the rest](tables/wide_mid.txt)). Search is needed up to 58 nodes; from 59 on cuts alone are enough |

"Not settled" means impossible or not found; these pairs form the list of §3 and are never used. The runs to 38 nodes also allow 000 at the ends. Every labelling found by search is checked from the definition when it is found.

**Second look.** The rule U1–U5 was tested literally, demand by demand, with [`mid.cpp`](mid.cpp) (it takes the demands of w one at a time and looks for a cut whose two demands are allowed): 2,926 random words of 66 to 72 nodes, 109,037,238 demands, none left. (A first version of that test left some; the fault was in the test, which skipped pieces with 7 to 10 nodes on a side.)

## 5. 16 to 30 nodes

[`places.cpp`](places.cpp): every word of U, every node, every place, by search alone: nothing missing but the parity exception, search complete ([log](tables/wide_places.txt)).

## 6. What is still to do

* Two readers; a base program that is independent of `unify` / `mid` (both use reader B's [search routine](../../notes/proofs/check_sameside/search.h) for the last step).
* A reader for the hand proof of Lemma 2 ([LEMMA2.md](LEMMA2.md)).
* Surplus 2 with margin 6 is the next step of the same argument: only the base is missing. Condition 1 (three marked nodes in a row) is not used in §3 except through the tight shapes.
