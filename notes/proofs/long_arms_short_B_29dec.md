# A short start for the arms, and end junctions with no condition on their arms (reader B)

**Score: the smallest arm allowed at a junction.**

| where | before | after | read by |
|---|---|---|---|
| exempt end junction of a spine tree (§7) | one arm of 160 nodes, not beginning 0 0 | 85 nodes, or colours unbalanced | referee A, this page |
| the same | | **75 nodes, the same as every stretch; nothing else asked** | referee A (second pass), this page |
| three arms at one node (§4) | two [long arms](long_arms_B_29dec.md), 57 nodes or more each, and 26 | one arm with 26 good nodes after its first 8 letters, and 26, 26 | referee A, this page |
| the same | | after its first **6** letters (arms from 34 nodes) | referee A (second pass), this page |

The trees get an [α-labelling](../../GLOSSARY.md#alpha-labelling), so they are graceful.

**Reader B's check: passed** (29 Dec 2026, §9) for the statements referee A read and for the sharper ones. **The sharper
ones (6 letters; 75 with no condition) are mine;** a second pass of referee A found that both stand
([report](../../tools/meet/referee/long_arms_short_B_A.md)). **Status: Proved** (README §43.8 and §43.9; set by the helm, 29 Dec 2026). Computer-assisted: §10.

First writers: [`LONG_ARMS_SHORT.md`](../../src/lobster/LONG_ARMS_SHORT.md),
[`LONG_ARMS_4_ENDS.md`](../../src/lobster/LONG_ARMS_4_ENDS.md). Referee A:
[`long_arms_short_A.md`](../../tools/meet/referee/long_arms_short_A.md). Rests on README §43.4, on
[`long_arms_4_B_29dec.md`](long_arms_4_B_29dec.md) ("[4B]", README §43.8) and on
[`long_arms_B_29dec.md`](long_arms_B_29dec.md) ("[B]", README §43.9).

## 0. Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, letter, stretch | a lobster written along its spine: 0 = bare spine node (1 node), 1 = with a leaf (2), 2 = with a leg of 2 nodes (3), 3 = with a node that carries two leaves (4); never 0 0 0 | 3 1 0: 7 nodes |
| inner letters | those with at least 3 letters before and 3 after | 1 1 1 **2 1** 1 1 1 |
| open | the inner letters are not all 1 or 3, and are not 0 and 2 in turn | 1 1 1 2 1 1 1 1 (2 and 1 inside); a comb of 1s is not |
| good stretch | open, with at least 26 nodes | |
| rich | no 8 letters in a row that are all 1 or 3, or 0 and 2 in turn | |
| arm X | a stretch hanging at a node u, read from u outwards | |
| good tail after k | X without its first k letters is a good stretch | |
| colour | colour the tree in two colours, u colour 0, so that every edge joins two colours | |
| o(X), r(Y) | nodes of X of u's colour; nodes of Y of the colour of its first node | arm "1": o = 1, r = 1 |
| place, depth, inside out | places 0, 1, 2, … on each colour; depth = size of the colour − 1 − place; inside out swaps them | colour of 5: place 1 is depth 3 |
| offers depth e (place e) | a rooted tree has an α-labelling with its root on depth e; inside out, the same as place e | |
| start P, rest X′ | the first letters of X, as a table lists them; the other letters, first node b | start 0 2 1 |

## 1. Inputs

**Statement D** (README §43.4, **Proved**, computer-assisted). A lobster with at most 3 edges per node, no three bare
spine nodes in a row and n ≥ 22 nodes: the first spine node can be put on place p of its colour and the last on place q of
its colour (different places if one colour), where min(p, q) ≤ 4 and, if the min is 0, the max is at least 5; unless the
count mod 2 excludes the pair, or the lobster is one of two words of 22 and 25 nodes. The same with p and q both counted
from the top. **Lemma 1** ([`lobster_deg3_27dec.md`](lobster_deg3_27dec.md) §2): a word of at least 6 letters with an
excluded pair has inner letters all 1 or 3, or 0 and 2 in turn.

**Stacking** ([4B] §3, [B] §2). Label the parts alone, give them consecutive places on both colours, lowest first. An edge
from x in one part to y in the next part is right if *place of y = depth of x*; an edge that skips one part M if
*place of y = depth of x + (nodes of M of x's colour)*. With one edge for each neighbouring pair or skip, filling every gap
once, the whole is an α-labelling. The lowest part keeps its places, the highest its depths.

## 2. Three facts about good stretches (by hand)

1. **No pair is excluded** (Lemma 1; 26 nodes excludes the two exceptional words).
2. **Open passes upwards and ignores direction.** The inner letters of a word read backwards are the same letters. If Z
   is a prefix or suffix of W, the inner letters of Z are a run among those of W; if all of W's were 1 or 3, or 0 and 2 in
   turn, so were Z's. So a word with a good prefix or suffix (and no 0 0 0) is good.
3. **Colours and one free end.** At most 3 edges per node, so n − 1 ≤ 3 × (the smaller colour): each colour of a good
   stretch has at least 9 nodes. And **the first node can be put on any place t**: ask for the far end on the top place of
   its colour if t ≤ 4; else on place 0 if t is within 4 of the top; else on place 1. Each is a request of D.

(Fact 2 is referee A's "direction-free" condition. It admits more than the writers' "mixed" and repairs Theorem 3′.)

## 3. Two tables of starts (by computer), and the meeting of three parts

U is the node u followed by a start P; x is its last spine node.

* **Table A** ([`table_A.txt`](check_long_arms_short_B/table_A.txt), 608 rows). Every word of 8 letters without 0 0 0
  begins with a start of the table. u is on **place 4**, x at a depth δ ≤ 3.
* **Table B** ([`table_B.txt`](check_long_arms_short_B/table_B.txt), 210 rows). Every word of **6** letters without 0 0 0
  begins with a start of the table. u is on a place **c ∈ {1, 4}**, x at a depth δ ≤ 5, and c ≥ 1 + w, where w is 0 if
  the first letter is 0 and 1 otherwise.

In both, U has an α-labelling as stated. (Table B was first found as [B] §9's lead; both are found again here from
nothing by [`tables.cpp`](check_long_arms_short_B/tables.cpp).)

**Meeting.** u is joined to the root g of G, to the first node of an arm X and to the root t of Y. Take the row of X's
start (from A or B), with its c and δ (c = 4 for A). Suppose X has at least c nodes of u's colour.

**Order II**, if o(X) ≤ r(Y) + c − 1. Parts, low to high: G, U, X′, Y. Asked: g on depth c, b on place δ, t on place
o(X) − c.

| edge | needs | holds |
|---|---|---|
| g – u | depth of g = place of u | c = c |
| x – b | depth of x = place of b | δ = δ |
| u – t (skips X′) | place of t = depth of u + nodes of X′ of u's colour | (k − c) + (o(X) − k) = o(X) − c, k the nodes of P of u's colour |

The place o(X) − c lies in 0 … r(Y) − 1.

**Order I**, if o(X) ≥ r(Y) + c. U is u with the **first letter** of X only (the four hand pieces of [B] §4: u on place
d ∈ {0, 1}, at depth p ∈ {0, 1}, x on depth 0), A the rest of X, a its first node. Parts: G, U, Y, A. Asked: g on depth
d, t on place p, a on place r(Y). The edges g – u and u – t join neighbours; x – a skips Y, and x has the colour of t, so
it needs place of a = 0 + r(Y). a has u's colour, and A has o(X) − w ≥ r(Y) + c − w ≥ r(Y) + 1 nodes of it, so the place
exists. ∎

The whole keeps the places of G and the depths of the last part.

## 4. Theorem A (three arms)

**Theorem A.** Let G offer depths 0, 1 and 4 at g. Let X have a good tail after 6 letters and let Y be a good stretch.
Join u to g and to the first nodes of X and Y. The tree has an α-labelling.

*Proof.* Meet with Table B; c ∈ {1, 4} and d ∈ {0, 1}, so G offers what is asked. X′ and A contain the tail, so are good
(fact 2); Y is good. By fact 3, b goes on place δ ≤ 5, t and a on any place; X has at least 9 ≥ c nodes of each colour. ∎

A good stretch offers every depth at an end (fact 3). So **three good stretches at one node, one with a good tail after
6 letters**, give an α-labelled tree. The smallest such X: 6 letters of 8 nodes and a tail of 26, 34 nodes.
(The writers and referee A have this with 8 letters; that follows.)

## 5. Theorem B

**Theorem B.** Let R be a good stretch, X have a good tail after 8 letters, Y be a good stretch, and o(X) ≤ r(Y) + 3.
Join u to the first nodes of R, X and Y. Then the other end y of R can be put on every place from 0 to K = (nodes of R of
y's colour) − 6, so on every such depth. K ≥ 3; if R has at least 29 nodes, K ≥ 4.

*Proof.* Order II with Table A (c = 4) and G = R. The first node of R is on depth 4 and y on any place q ≤ K: counted from
the top the two are 4 and at least 5, a request of D. b goes on place δ, t on place o(X) − 4 (fact 3). R is lowest, so y
keeps place q. Each colour has at least (n − 1)/3 nodes: 9 for n = 26, 10 for n = 29. ∎

## 6. Theorem C (arms that branch)

**Class M.** A good stretch, rooted at an end; or the join of Theorem B of X, Y in M with a good stretch R, rooted at y,
where: X's **top stretch** read from X's root (X itself, or its R read backwards) has a good tail after 8 letters; and with
t = o(X) − 4, d = r(Y) − 1 − t we have t ≥ 0, d ≥ 0, and (t ≤ K_Y or d ≤ K_Y). K_Y is the K of Y's top stretch, unlimited
if Y is a single stretch. (o and r count all nodes of X and of Y.)

**Theorem C.** A tree of M built by a join has an α-labelling with its root on every place 0 … K.

*Proof.* Induction on the number of nodes; order II with Table A and G = R as in Theorem B. It needs X′ to offer place δ
and Y to offer place t. **Y:** a single stretch offers any place; a joined Y offers place t if t ≤ K_Y, and depth d if
d ≤ K_Y, which inside out is place r(Y) − 1 − d = t. **X′:** if X is a stretch, X′ is good and fact 3 applies. If X is the
join of X₁, Y₁ with R_X, then X′ is the join of the same X₁, Y₁ with R_X shortened by the start. The shortened stretch,
*read from X's root*, contains the good tail, so it is good; goodness ignores direction, so it is a good R read from its
junction. The conditions on X₁, Y₁ do not involve R_X. So X′ is in M, and its K is at least 9 − 6 = 3 ≥ δ. ∎

## 7. Theorem D (spine trees with exempt end junctions)

An **end junction** u has two **arms** X, Y, stretches running to spine ends; R is its third stretch.

**Theorem D.** Let T be a tree as in [4B] (at most 3 edges per node, every stretch rich with at least 75 nodes, at least
one junction), E a set of end junctions, W the other junctions, such that:

2. each w in W is given a chosen stretch s(w) and an outweighed branch B(w) on another of its sides, and every stretch s
   chosen by some w has nodes(s) ≥ sum of (nodes(B(w)) + 22);
3. if the R of some u in E is chosen by the junction w at its other end, then nodes(R) ≥ nodes(B(w)) + 100;
4. if E has two or more junctions, some spine end lies in no B(w) and on no arm of a junction of E.

Then T has an α-labelling. **The writers' condition 1, on the length of the arms at u in E, is gone.** (The numbering is
theirs.)

**Lemma (by hand).** *A rich word of at least 75 nodes has at least 20 letters.* With 19 letters or fewer: if there are at
least 16, the first 8 and the next 8 each contain a letter 0 or 2 (at most 3 nodes), so there are at most
17·4 + 2·3 = 74 nodes; 15 letters or fewer give at most 60. ∎ ([`count.py`](check_long_arms_short_B/count.py): at 19
letters the most is exactly 74.)

**Proof of D.**
*Root.* For w in W let C(w) be T without B(w); for u in E let C(u) be T without the two arms of u. These subtrees meet two
by two: two C(w) as in [4B] §4.1; two C(u) contain both junctions; and if C(u), C(w) were disjoint, B(w), X and Y would be
all of T, but s(w) is not in B(w) and is neither arm (w ≠ u). So (Helly) they have a common part I. A spine node z of I
loses a spine neighbour only through its own C(z): one at a junction of W, two at a junction of E (it keeps the one on R),
none otherwise. So I has at least two spine nodes, hence two ends, each a spine end or a junction of E. With one junction
in E, one end is a spine end; with more, condition 4 gives one. Root T at it. At u in E the arms are its child stretches
and R is its parent stretch.

*Cuts.* A stretch chosen from both ends is cut as in [4B] §4.2. If the parent w of u in E chose R, cut R the same way: the
upper piece is the shortest beginning, read from w, with at least nodes(B(w)) + 22 nodes. It has at most
nodes(B(w)) + 25, so by condition 3 the lower piece has at least 75.

*Induction*, [4B] §4.3 with its statements (P) and (Q). At junctions of W nothing changes. (Q) is asked of a junction v
only when its parent stretch was chosen from above and not cut; for v in E the extra cut excludes this. So only (P) for u in
E is left: *for every e ≤ 4, the tree of R (whole or lower piece), u, X, Y has an α-labelling with the upper end of R at
depth e.*

*(P) at u.* Meet with Table B, G = R, c and δ from the row of X's start. R is rich with at least 75 nodes, so its end next
to u can be at depth c or d (both in {0, 1, 4}) with its upper end on place e, at depth at least 5: a request of D
([4B] §4.3). X has at least 20 letters (Lemma), so X′ has at least 14 letters and at least 75 − 24 = 51 nodes. Its inner
letters include 8 in a row of X, so D excludes no pair; each colour has at least 17 nodes, so b can go on place δ ≤ 5 as in
fact 3. A = X without its first letter is rich with at least 71 nodes; Y is rich with at least 75. So t and a go on any
place. X has at least 17 ≥ c nodes of each colour. Order II or I of §3 applies. R is lowest, so its upper end keeps place
e; turn the whole inside out. ∎

*Example.* One junction with three arms of 75 nodes, or a spine whose end junctions carry equal arms of 75: nothing is
asked of those arms beyond what [4B] asks of every stretch.

## 8. What this leaves

* Balanced junctions that are not end junctions; two exempt junctions that block every root (condition 4); stretches under
  75 nodes or not rich; bare paths.
* In Theorems B and C the bound 8 and o(X) ≤ r(Y) + 3 are Table A's. With Table B they would read 6 letters and
  o(X) ≤ r(Y) + c − 1, c depending on X; not taken.
* A lead, **not checked**: [4B] §7 lowers 75 to 61 in Theorem 4. In Theorem D a 61-node arm may have only 16 letters,
  10 after a start of 6, under the 14 used for X′; a shorter table or a closer look at those arms would be needed.

## 9. Reader B's check

**Passed.** `sh notes/proofs/check_long_arms_short_B/run.sh`. [`tables.cpp`](check_long_arms_short_B/tables.cpp) finds both
tables again; [`check.py`](check_long_arms_short_B/check.py) tests every row from the definition and that each word of 8
(table A) and of 6 letters (table B) has a start, builds whole trees by §§3–7, and tests each from the definition (every
node one place, labels 0 … n − 1, lengths 1 … n − 1, α; for §7 also that the tree is the intended one).

One run of the script (about 10 minutes, 4 cores); no tree failed and the labeller never gave up.

| what | labellings right | nodes | to note |
|---|---|---|---|
| §4 Theorem A, two seeds | 1,200 | 88 to 1,381 | orders I 723, II 477; smallest X 34 nodes |
| §5 Theorem B, every far place 0 … K | 1,218 | 98 to 293 | starts of 3 to 8 letters |
| §6 Theorem C, heights to 4 | 400 | 99 to 2,441 | Y asked by place 169 times, by depth 101 |
| §7 Theorem D, 1 to 12 junctions | 1,000 | 226 to 23,362 | 1,593 exempt junctions, 1,092 by order II with X under 85 nodes; exempt arms from 75 nodes, 572 beginning 0 0 |

**Controls that must fail.** (1) The far end of the skipping edge of order II aimed one place off (`BREAK=1`): no tree that uses order II is
accepted. (2) Two places of one colour exchanged in a right labelling
([`damage.py`](check_long_arms_short_B/damage.py); never two leaves on one node, whose exchange changes nothing): 20 of 20 refused.

**Limits of the check.** Long pieces are labelled by `label()` of
[`lib.h`](check_lobster_every_B/lib.h) (another page's reader B), so that part is not independent; a wrong piece could not
pass the whole-tree test. I read the writers' `trees.py`, the head of their `ends.py` and referee A's report before writing;
the program here is new. Statement D was not rerun. No search of the smallest covered trees. Not in Lean; no new literature
search.

## 10. What a machine still carries

**Statement D**, and **the two tables** (608 and 210 rows, each checkable by hand; that every word has a start is a walk
through at most 4⁸ words). Everything else is written above. **Tried by hand:** the hand pieces of [B] §4 alone have u on
place 0 or 1; orders I and II with them cover every pair of arms except o(X) − r(Y) ∈ {0, 1} (which values depend on the
first letter). Those balanced cases need u on a place of 2 or more, which is what the tables supply.

## 11. Credit

Kotzig 1973, Lemma 5 (the joining rule, **Classical**), stacked as in [B] and [4B]; long pieces by §43.4. The start and the
end junctions are the two first writers'; the direction-free condition is referee A's; table B and its use are [B] §9 (from
referee A of the second page). New on this page: table B used at end junctions, with the 20-letter lemma, which removes
condition 1; 6 letters in Theorem A.
