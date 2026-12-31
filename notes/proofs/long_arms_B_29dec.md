# Trees with long arms have α-labellings (reader B, one file)

**Result.** Take long lobster stretches and join them three at a time, under the rules of §1. The tree has an
[α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful. In particular **three long arms at one node may
have any lengths**, arms may branch again to any depth, any graceful tree may be hung on, and these trees are not within
any fixed distance of a [spine](../../GLOSSARY.md#spine).

**Status: Proved** (README §43.9; both referees stood, reader B passed, the helm read §§2 to 6 line by line). §9 is a lead and is not included.

**Reader B's check: passed** (29 Dec 2026). Command: `sh notes/proofs/check_long_arms_B/run.sh`; counts in §7. Computer-assisted through Statement D only.

![one join with a real labelling](../../figures/long_arms_graft.png)

*One join on 33 nodes (smaller than the theorem asks; found by search).*

## 0. Words and named inputs

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, letter | a lobster written along its spine from one end: 0 = bare spine node, 1 = spine node with a leaf, 2 = with a leg of 2 nodes, 3 = with a node that carries two leaves; **no three 0s in a row** | 3 1 0 has 4 + 2 + 1 = 7 nodes |
| own, other | the nodes a letter adds to the colour of its spine node, and to the other colour: 0 → (1, 0), 1 → (1, 1), 2 → (2, 1), 3 → (3, 1) | letter 3: spine node and two leaves; one node between |
| colours | colour the tree in two colours so that every edge joins two different colours | |
| α-labelling, place | on each colour the nodes get **places** 0, 1, 2, …, each once, so that the n − 1 edge sums (place + place) are 0, …, n − 2, each once. (Places on one colour as numbers, n − 1 − place on the other, is then a graceful labelling.) | path a b c: a, c on 0, 1 and b on 0; sums 0, 1 |
| depth | (number of nodes of that colour) − 1 − place | |
| inside out | replace every place by its depth; sums s become n − 2 − s, so it is again an α-labelling | |
| offers e | a rooted tree (T, t) offers e if some α-labelling has t on depth e. Inside out, this is the same as: some α-labelling has t on place e | |
| mixed | the letters from the sixth to the fifth from the end are not all 1s and 3s, and are not 0 and 2 in turn. (A window of fewer than 2 letters is never mixed.) A stretch read from the other end is another reading | 1 1 1 1 1 **1 2** 1 1 1 1 |
| block | a part of the tree that takes a run of consecutive places on each colour | |
| r(Z), o(Z) | for a part Z hung at a node u: the number of its nodes of the colour of its node next to u, and of the other colour | one node with a leaf: r = 1, o = 1 |

**Input 1, Statement D** (README §43.4, **Proved**, computer-assisted), quoted:

> Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other, with n ≥ 22
> nodes. Ask for the first spine node on place p of its side and the last one on place q of its side (two different places,
> if that is the same side), where the smaller of p, q is at most 4, and, if the smaller is 0, the larger is at least 5.
> Then some α-labelling does it, unless the count mod 2 with forcing (§2) excludes the pair, or the lobster is one of these
> two: 3 1 3 1 3 1 3 (22 nodes) with the places 2 and 4, or 3 and 5; 3 1 3 1 0 1 3 1 3 (25 nodes) with the places 2
> and 3. An excluded pair is impossible, and so are these three. The same holds if p and q are both counted from the top
> of their sides.

(A side is a colour.) Every piece given to D below has at least 26 nodes, so the two exceptions never occur.

**Input 2, the forcing lemma** (Lemma 1 of [`lobster_deg3_27dec.md`](lobster_deg3_27dec.md) §2, part of Statement D;
proved there by hand), quoted:

> If a word of class D with at least 6 letters has an excluded pair, then its inner letters are all 1 or 3, in any order, or
> they are 0 and 2 in turn.

A *word of class D* is a stretch; an *inner letter* has at least 3 letters before it and 3 after it.

**Input 3, the joining rule** (Kotzig 1973, Lemma 5, p. 273; **Classical**). In README's words: if the depth sets of x′
and x″ meet, the graph with the new edge x′x″ has an α-labelling. §2 proves the form used here from the definition.

## 1. The theorem

**Long arm.** A stretch X, read from its first letter, is a *long arm* if it can be cut into a **start** and a **rest**:
* the start has an even number of letters, at least 12, and at least 25 nodes, and the stretch "0 start" (a bare node put
  in front) is mixed (so in particular the start does not begin 0 0);
* the rest has at least 32 nodes and is mixed.

**The class K\*.** Each member is a tree with a root and a set of depths it is sure to offer.

| rule | tree | root | offers |
|---|---|---|---|
| **S** (stretch) | a stretch with at least 26 nodes, mixed when read from at least one end | the first or the last spine node | every place of its colour |
| **G** (graft) | a new node u joined to the roots of T and B and to the first spine node of a stretch Z, where T offers 0 and 1, B offers 0, 1, 2, 3, 4, Z is mixed read from u, has at least 44 nodes, and **nodes(Z) ≥ nodes(B) + 18** (the 44 is automatic when B has 26) | the last spine node of Z | 0, 1, 2, 3, 4 |
| **H** (hung meeting) | a mixed stretch R with at least 32 nodes; a new node u joined to the first spine node of R, to the root of X and to the root of Y, where **X is headed** and **Y offers t or r(Y) − 1 − t**, with t = o(X) − 4 and 0 ≤ t ≤ r(Y) − 1 | the last spine node of R | 0, 1, …, (nodes of R on the root's colour) − 6 |

*X is headed* if it is a long arm rooted at its first spine node, or is made by rule H with a stretch R which, **read from
the root**, is a long arm.

| final join (no root afterwards) | what it asks |
|---|---|
| **F** (three at one node) | u joined to the root of G and to the first spine nodes of X and Y, where G offers 0, 1 and 4, and X, Y are long arms |

> **Theorem.** Every tree made by S, G, H or F has an α-labelling, and every rooted one offers the depths listed.

A rule only looks at the depths its parts offer, so any tree from any rule (or any other tree known to offer those depths)
can be a part. **To decide whether a given tree is in the class**, try each node with three neighbours as u and each way of
naming the three parts; the conditions are counts of nodes and letters. There are finitely many tries.

**When is an arm long?** A sufficient condition by hand: at least 96 nodes, not beginning 0 0, and no three letters in a
row all 1/3, or 0 and 2 in turn. Take as start the fewest letters that are even in number, at least 12, with at least 25
nodes. A letter has at most 4 nodes, so the start has at most 48 (12 letters have at most 48; adding two letters to fewer
than 25 gives at most 32). So the rest has at least 48 nodes and at least 12 letters; its window has at least 3 letters,
so it is mixed. The window of "0 start" has at least 4 letters. A run of 1s with a single 2 is **not** long at any length.

## 2. The two tools

**Blocks.** Cut a tree into parts B₁, …, B_k, each a tree with its own α-labelling, joined by k − 1 edges. Give the parts
consecutive places on each colour, B₁ lowest. Let N_i = |B₁| + … + |B_i|. The part B_i is raised by N_{i−1} in total on the
two colours, so its inner sums are exactly N_{i−1}, …, N_i − 2. The sums still missing are N₁ − 1, …, N_{k−1} − 1, one
for each joining edge.

**The edge rule.** Let a joining edge go from x in B_i to y in B_j (i < j), and let x have depth δ in B_i. Its sum is
N_i − 1 − δ + (place of y in B_j) + (nodes of B_{i+1} … B_{j−1} of y's colour). So:
* **neighbouring blocks** (j = i + 1): the sum is N_i − 1 when **place of y = depth of x**;
* **skipping one block** M (j = i + 2): the sum is N_{i+1} − 1 = N_i + |M| − 1 when **place of y = depth of x + (nodes of
  M of x's colour)**.

If every joining edge gets a different missing sum, the whole is an α-labelling. The lowest block keeps its places, the
highest keeps its depths. With k = 2 this is Kotzig's rule. ∎

**Side bound** (by hand). *A stretch with n nodes has at least (n − 4)/3 nodes of each colour; with n ≥ 26 at least 8,
and with n ≥ 32 at least 10.* Fix a colour C. Cut the letters into pairs of neighbours from the start, perhaps one letter
left over. In a pair one letter a has its spine node on C and the other, b, has not. The C-nodes number own(a) + other(b),
the rest other(a) + own(b). Now 2·own(b) − other(b) is 2, 1, 3, 5 for b = 0, 1, 2, 3, and 2·other(a) − own(a) is
−1, 1, 0, −1 for a = 0, 1, 2, 3; on the other side of the pair the same two lists serve with the roles exchanged. So
2·(nodes not C) ≥ (nodes C) and 2·(nodes C) ≥ (nodes not C) in every pair. Hence the paired letters have at least a
third of their nodes on C, and the left-over letter has at most 4 nodes. So C has at least (n − 4)/3 nodes: 8 for
n ≥ 26 (22/3, rounded up), 10 for n ≥ 32 (28/3, rounded up). ∎

**Mixed is never excluded.** A stretch with 26 or more nodes has at least 7 letters. Its letters 6 to fifth from the end
are inner letters, also after its first one or two letters are removed. Mixedness of a window passes to any longer window.
So by Input 2 a mixed stretch, and a mixed stretch without its first one or two letters, has no excluded pair. Exclusion
belongs to the tree, so reading it from the other end changes nothing.

## 3. Rule S

Let t be an end of a mixed stretch with at least 26 nodes, c the nodes of its colour, and q a place, 0 ≤ q ≤ c − 1. Ask D
for the other end on place 5 if q ≤ 4, on place 4 if q ≥ 5, and for t on q. The place 5 or 4 exists (side bound: each
colour has 8 or more). The smaller number is at most 4; if it is 0 the other is 5; the two places differ. No exclusion, no
exception. ∎

## 4. The small pieces, by hand

Let U be a bare node u followed by the first m letters of a stretch, and x the last spine node of U (u is colour 0).

**m = 1.** Four trees; in each x has depth 0.

| letter | tree | places | sums | u on place d | u at depth p |
|---|---|---|---|---|---|
| 0 | u – x | u 0, x 0 | 0 | 0 | 0 |
| 1 | u – x – l | u 0, l 1, x 0 | u x = 0, x l = 1 | 0 | 1 |
| 2 | u – x – y – z | u 1, y 0, x 1, z 0 | 2, 1, 0 | 1 | 0 |
| 3 | u – x – c, c with leaves k, l | u 1, c 0, x 2, k 0, l 1 | u x = 3, x c = 2, c k = 0, c l = 1 | 1 | 0 |

**One letter alone**, spine node on **place 0**: letter 0 is one node. Letter 1: x 0, leaf 0. Letter 2: path x – y – z
with x 0, y 0, z 1 (sums 0, 1). Letter 3: x – c – {k, l} with c 0, x 0, k 1, l 2 (sums 0, 1, 2). In each, x has depth
own − 1 in {0, 0, 1, 2}.

**m = 2**, letters a b. Take the m = 1 piece of a as the lower block and the letter b alone as the upper block. The joining
edge needs place of the new x = depth of the old x = 0. ✓ Then u keeps its place d ∈ {0, 1}; its depth grows by the
upper block's nodes of u's colour, which is own(b) since the two spine nodes u and x are two steps apart: p = p(a) +
own(b) ≤ 1 + 3 = 4; and the new x has depth δ = own(b) − 1 ≤ 2. ∎

So **for m = 1:** d ≤ 1, p ≤ 1, δ = 0; **for m = 2:** d ≤ 1, p ≤ 4, δ ≤ 2.

## 5. Proof of the theorem

Induction on the number of nodes. S is §3. Colour u with 0, so the neighbours of u have colour 1.

### 5.1 Order I: blocks T, U, Y′, A

Here u is joined to the root of T, to the root of a second part Y′, and to a stretch Z. U is u with the first m letters of
Z, A is Z without them, a the first spine node of A. The blocks are T, U, Y′, A, lowest first. By the edge rule, with
d, p, δ from §4:

| edge | rule | need |
|---|---|---|
| root of T – u | neighbours | T offers depth d (its root gets depth d = place of u) |
| u – root of Y′ | neighbours | Y′ has its root on place p (it offers p) |
| x – a | skips Y′ | a on place δ + β, where β = nodes of Y′ on x's colour |

The sums are then complete, and the far end of Z, in the highest block, keeps the depth it has in A.

### 5.2 Rule G

Y′ = B, and let e ∈ {0, …, 4} be asked of the far end of Z. Let β₁, β₀ be the nodes of B on the colour of its root and
on the other; σ₀, σ₁ the nodes of Z of colour 0 and 1. Take **m = 1 if σ₀ ≥ β₁ + 7, else m = 2**.

* T offers d ∈ {0, 1}; B offers p ≤ 4.
* m = 1: x has colour 1, so β = β₁, δ = 0, and a has colour 0. The first letter of Z has at most 1 node of colour 0. So
  a's colour has at least σ₀ − 1 ≥ β₁ + 6 nodes of A, and a on place β₁ is at depth at least 5.
* m = 2: x has colour 0, so β = β₀, δ ≤ 2, and a has colour 1. The first two letters have at most 3 + 1 = 4 nodes of
  colour 1. Since σ₀ ≤ β₁ + 6 and σ₀ + σ₁ ≥ β₀ + β₁ + 18, σ₁ ≥ β₀ + 12. So a's colour has at least β₀ + 8 nodes of A,
  and a on place δ + β₀ ≤ β₀ + 2 is at depth at least 5.
* A has at least nodes(Z) − 8 ≥ 36 nodes, and is a mixed stretch without one or two letters, so it is never excluded.
* D, counted from the top: a at depth ≥ 5, the far end at depth e ≤ 4. The smaller is e ≤ 4, the larger is at least 5,
  and they differ.

So the tree has an α-labelling with the new root on depth e. ∎

### 5.3 Order II: blocks G, U, X′, Y

Here u is joined to the root g of G, to the root of a headed X and to the root t of Y. Cut X at the end of its start: U is u
with the start, x the last spine node of the start, X′ what remains of X, rooted at the next spine node b. Let w be the
start's nodes of colour 0. Let t₀ = o(X) − 4 with 0 ≤ t₀ ≤ r(Y) − 1.

* U is the stretch "0 start": mixed, at least 26 nodes, ends u and x. It has w + 1 nodes of colour 0, at least 8 by the
  side bound, so w ≥ 7. The start has an even number of letters, so x has colour 0 and b colour 1.
* Ask D for **u on place 4 and x at depth 1**, counted from the top: the depths w − 4 ≥ 3 and 1. The smaller is 1, and they
  differ.
* **X′ offers place 1.** If X is a long arm, X′ is its rest: rule S. If X is made by H from R, X₁, Y₁, then X′ is made by H
  from the rest of R (mixed, ≥ 32 nodes) and the same X₁, Y₁; its conditions do not involve R. Its root is b. By induction it offers
  places 0 to K′ with K′ = (nodes of the rest of R on b's colour) − 6 ≥ 10 − 6 ≥ 1 (side bound).
* G offers depth 4. Y has a labelling with t on place t₀ (below).

| edge | rule | needs | holds |
|---|---|---|---|
| g – u | neighbours | depth of g = place of u | 4 = 4 |
| x – b | neighbours | depth of x = place of b | 1 = 1 |
| u – t | skips X′ | place of t = depth of u + nodes of X′ of u's colour | (w − 4) + (o(X) − w) = o(X) − 4 = t₀ |

So the tree has an α-labelling. ∎

*On "Y offers t₀ or r(Y) − 1 − t₀".* Y offers a number e means: some α-labelling has its root on depth e, and by turning
inside out some α-labelling has it on place e. So if Y offers t₀ use the place form; if Y offers r(Y) − 1 − t₀ use the
depth form, since depth r(Y) − 1 − t₀ is place t₀.

### 5.4 Rule H

Order II with G = R: g is the first spine node of R. Let c be the nodes of R on the colour of its last spine node y, and q
a place, 0 ≤ q ≤ c − 6. Ask D, counted from the top, for g at depth 4 and y at depth c − 1 − q ≥ 5. Smaller 4, different;
R has ≥ 32 nodes and is mixed. So R offers this. R is the lowest block, so y keeps place q in the whole tree, and inside out
it has depth q. Since c ≥ 10, the offer contains 0 to 4. ∎

### 5.5 Rule F

Let X, Y be long arms. Both joins below have G in the lowest block.

**If o(X) ≤ r(Y) + 3:** order II. G offers 4. Y is a mixed stretch of at least 26 nodes (its window contains the window of
its rest), so by rule S it offers every place; t₀ = o(X) − 4 lies in 0 … r(Y) − 1. X is headed. ∎

**If o(X) ≥ r(Y) + 4:** order I with Z = X, Y′ = Y, m = 1. G offers d ∈ {0, 1}; Y offers p ∈ {0, 1} (rule S). δ = 0 and
β = r(Y), so a goes on place r(Y). A = X without its first letter contains X's rest, so it is mixed and has ≥ 32 nodes.
a's colour is colour 0, and A has at least o(X) − 1 ≥ r(Y) + 3 nodes of it, so a is at depth at least 2. Ask D, from the
top, for a at that depth and the far end at depth 1: smaller 1, different. ∎

The two cases cover everything. So no condition on sizes is left in F.

## 6. Corollaries

1. **Three long arms at one node, any lengths.** In F take G a third arm (a long arm, or only a mixed stretch of 26 or
   more nodes), rooted at its node next to u: by S it offers 0, 1, 4.
2. **Arms nested to any depth.** Let the class K be: a mixed stretch of at least 26 nodes rooted at its last spine node
   (S), and G with T, B in K and Z mixed with nodes(Z) ≥ nodes(B) + 18. All of it offers 0 to 4. In plain words: a main
   path carrying lobster arms at nodes u₁, …, u_k; the pieces of the path are mixed stretches read along it, the first with
   at least 26 nodes; each arm is a mixed stretch of at least 26 nodes, read towards the path; the piece after uᵢ has at
   least 18 more nodes (counted with all that hangs on it) than the arm at uᵢ. At the last junction the arm and the final
   piece may exchange names, if both have at least 26 nodes and are mixed read from either end. Arms may themselves be
   trees of K, to any depth.
3. **Any graceful tree can be hung on.** Let T offer depth 0 (every rooted member does, in every rule) and H be a tree of any
   size with a graceful labelling that puts 0 on h. Joining the root t of T to h gives a graceful tree. *Proof.* In the
   α-labelling with t on depth 0 give the colour *not* containing t the numbers 0, 1, … = places, and the colour of t the
   numbers n − 1 − place; t is then the smallest number L of the high group, L being the size of the low group. Now raise the
   high group by |H| and give H its own labels plus L. H's edges keep lengths 1 … |H| − 1; T's edges grow by |H| to
   |H| + 1 … |H| + n − 1; the new edge t – h joins L + |H| and L, length |H|. ∎ (Chen, Lü and Yeh 1997 have this form of
   Kotzig's rule.)
4. **Not within any fixed distance of a spine.** Make G with T, B, Z each having a path of more than 2D nodes from u. A path
   enters at most two of the three parts at u, so the third has a node more than D from it.
5. Two members joined root to root have an α-labelling: in the rule of §2 put one as the lower block with its root on
   depth 0 and the other as the upper block with its root on **place** 0 (a member that offers 0 has both).

## 7. Reader B's check

The builder follows §§3–5 exactly; the tester uses only the definition. Command: `sh notes/proofs/check_long_arms_B/run.sh`
([`check_long_arms_B/`](check_long_arms_B/)).

One run of the script as committed (29 Dec 2026, 4 cores, about an hour). **No tree failed, and no piece was left
unlabelled.** The code was written from this file; no program of the authors or referees was opened.

* **How.** [`build.py`](check_long_arms_B/build.py) follows §§3–5: the same case choices, the same blocks, the §4 tables
  typed in as written. The pieces that Statement D promises are found by my own search
  ([`lab.cpp`](check_long_arms_B/lab.cpp), and [`pieces.py`](check_long_arms_B/pieces.py), which builds long stretches
  from short ones by cuts and end blocks). Every finished tree is tested from the definition of α-labelling, also as a
  graceful labelling, with the root on the number asked ([`common.py`](check_long_arms_B/common.py)).

| what | trees or cases | nodes | labellings right |
|---|---|---|---|
| §4 small pieces; side bound (all words of 1 to 11 letters); arms of 96 or more that meet §1's condition | 20; 5,592,404; 20,000 | – | all |
| rule S | random stretches, and every place at 26 to 30 nodes | 26 to about 900 | 670 and 74 |
| rule G, parts near the limits | 60 trees | 99 to 153 | 300 |
| rule G, nested | 53 trees | 115 to 3,157 | 148 |
| rule G exactly on nodes(Z) = max(44, nodes(B) + 18) | m = 1 and m = 2 | 100 or so | 35 and 100 |
| rule F, random, unlike arms, and o(X) = r(Y) + 3 or + 4 exactly | 127 trees | 158 to 3,785 | 127 |
| rule F, smallest arms (start 25 or 26 nodes, rest 32) | 12 trees | – | 12 |
| rule H, heights to 4, composite X and Y | 93 trees | 157 to 805 | 560 |
| rule H, R of exactly 32 nodes, every place | 25 trees | – | 290 |
| large trees | 15 by G, 24 by F, 2 by H | 842 to 9,571 | 41 |
| corollaries 3 and 5 | 60 and 60 | – | all |
| §9 (lead) | table: 3,888 words, 210 starts; 166 trees | – | all |

**Limits of the check.** The search for pieces is heuristic. While I was writing it, three requests out of many thousands
(word, places) got no labelling at first; all three were then found ([`solve_stuck.py`](check_long_arms_B/solve_stuck.py)),
so none is evidence against D. Large trees of rule H are few, because random parts rarely meet its condition. No complete
search for members of the class from scratch (they are too large).

## 8. What a machine still carries

By hand: the two tools, the side bound, the small pieces (§4, which replace the table of 20), rule S, every case choice.
**Machine-only: Statement D**, with its computations (the finite reading of the induction step from 54 nodes; the sizes
22 to 53; the tests of its lists of pieces; the search for its three impossible pairs). Input 2 is by hand. Nothing else in
this theorem rests on a computation.

## 9. Referee A's lead: a short start instead of a long one (not refereed)

**What it would give.** Replace "X, Y long arms" in rule F by: Y a mixed stretch with at least 26 nodes, and X a stretch
that is still mixed with at least 26 nodes **after its first six letters** are removed (G as before, offering 0, 1, 4).
No cut into two mixed parts; X may begin 0 0. Found by referee A of page two
([report](../../tools/meet/referee/long_arms_2_onA.md)); read here as a lead and checked with one program.
**It is not part of the theorem above and has had one reader.**

**Table (machine).** Every stretch of 6 letters without 0 0 0 (3,888) begins with a stretch s of k ≤ 6 letters such that
U = u + s has an α-labelling with u on a place c ∈ {1, 4}, x (its last spine node) at depth δ ≤ 5, and c ≥ 1 + (nodes of
u's colour in the first letter). 210 different s are used.

**Argument.** Cut X after s; X′ is the rest, mixed with at least 26 nodes, so by rule S it offers every place (at least 8
on each colour, so δ ≤ 5 exists). If o(X) ≤ r(Y) + c − 1: order II of §5.3 with g on depth c, b on place δ, and t on place
(depth of u in U) + (nodes of X′ of u's colour) = o(X) − c, which lies in 0 … r(Y) − 1. (o(X) ≥ c since X is long
enough.) Otherwise o(X) ≥ r(Y) + c: order I of §5.5. There c ≥ 1 + (first letter's other count), so A has at least
r(Y) + 1 nodes of a's colour and a can go on place r(Y); ask D for the far end at depth 1, or 5 if a's depth is at most 4.

`python3 lead.py` recomputes the table by search and builds whole trees by this rule.

## 10. Credit and prior work

Kotzig 1973 (joining rule, depth); stacking of pieces as in README §§42, 43.5; the pieces by §43.4. First writers:
[`LONG_ARMS.md`](../../src/lobster/LONG_ARMS.md), [`LONG_ARMS_2.md`](../../src/lobster/LONG_ARMS_2.md); referees
[`long_arms_onA.md`](../../tools/meet/referee/long_arms_onA.md),
[`long_arms_2_onA.md`](../../tools/meet/referee/long_arms_2_onA.md). The literature record is LONG_ARMS.md §5 and the
referees' reports; no statement of this theorem was found there. No new search by reader B. Not in Lean.

Trees with α-labellings and any number of long arms are in print when the arms match in size (Barrientos and Minion 2016;
Barrientos 2025), and Kotzig 1973 treats one long bare path in any tree; here the arm lengths are free and unequal
([literature note](../literature_long_arms_29dec.md)).

**Not covered:** stretches that are not mixed; arms that are not long; bare legs; three bare spine nodes in a row;
meetings inside meetings where the conditions of rules G and H both fail.
