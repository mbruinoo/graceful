# Every tree is 6-gracious and 7-gracious (reader B, 30 Dec 2026)

**Theorem.** Let k = 6 or k = 7. Every tree has a labelling that is graceful modulo k and in which every edge's length is the number of its up node minus the number of its down node.

The method is that of Grannell, Griggs and Holroyd (*Modular gracious labellings of trees*, [Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)), who proved k = 2, 3, 4, 5: detach pieces that use every remainder
equally often, relabel the node next to a cut where needed, and show that no tree avoids the list of pieces. The labellings for k = 6 and 7 were found by program ([write-up](../../src/gracious/WRITEUP.md)).

**What this file adds.** The lists shrink from 2301 pieces to **109** (k = 6) and from 1943 to **236** (k = 7), and the half "every tree with at least k edges contains a listed piece" gets a **written proof**
(section 4 for k = 6, section 5 for k = 7), at every size, with no computation in it. What stays machine-only is the two tables of labellings (section 6).

![a tree with a piece cut off and put back, and its linear diagram](../../figures/gracious6_B.png)

*The picture:* the orange piece is cut at two nodes, a branch of 2 edges at the grey node 5 and branches of 3 and 1 edges at the white node 4. (k = 6.) ([script](../../src/figs/gracious6_B.py))

## 1. Definitions

Colour the nodes of a tree *down* and *up* so that every edge joins the two colours. There are two such colourings. Let the tree have m edges. A labelling f of the nodes by remainders mod k is **k-gracious** for the colouring if

* the numbers f(v) contain each remainder as often as 0, 1, ..., m do;
* the lengths f(up end) − f(down end) mod k contain each remainder as often as 1, 2, ..., m do.

**Either colouring will do.** If f is k-gracious for one colouring, then m − f is k-gracious for the other: v ↦ m − v permutes 0, ..., m, and each length becomes (m − f(old down end)) − (m − f(old up end)), which is unchanged.

**Branch.** A *branch* at v is a neighbour of v together with everything behind it; its number of edges counts the edge to v. So a branch with e edges has e nodes, and v is not one of them.

**Piece.** Choose one or two *cut nodes* and take off some branches at each, so that no taken branch contains a cut node. The taken branches are then disjoint: a branch at v that misses w and a branch at w that misses v lie in different
parts of the tree. The nodes and edges taken off are a *piece*; the cut nodes stay. All pieces here have kp edges, hence kp new nodes. A cut node is *full* if all its neighbours but one are in taken branches.

## 2. Putting a piece back

T has m edges and the piece P has kp. T − P is a tree with m − kp edges, and {0..m} and {1..m} contain each remainder exactly p times more than {0..m−kp} and {1..m−kp}.

**(a) Plain.** Suppose T − P has a k-gracious labelling, and the nodes of P can be numbered so that the kp new numbers contain each remainder p times and the kp new lengths do too. Then T is labelled. Lengths are differences, so all numbers
may be shifted by a constant: only the *difference* of the numbers on the two cut nodes matters, and for one cut node nothing matters. So a one-node piece needs one labelling, and a two-node piece one for each of the k differences.

**(b) Repair**, for differences that admit no such labelling. Let the cut node v be full, and let x be the neighbour that stays. In T − P the node v is a leaf, hanging at x by an edge of length b. Keep the numbers of T − P except the number of v,
and number v and P anew so that

> the kp + 1 new numbers contain each remainder p times and the old number of v once more, and the kp + 1 new lengths (P's edges and vx) contain each remainder p times and b once more.

Then the totals for T are right. The table gives such a labelling for the difference in question and **each** b = 0, ..., k − 1. (x has number f(v) − b if v is up, f(v) + b if v is down.) Three points need care:

* *What is left need not be k-gracious.* T − P without v is only a set of numbers that keep their places; nothing is assumed about it.
* *x may be the other cut node w.* Then the difference of v and w is forced by b. The table has a labelling for every b, so in particular for the one that occurs, and in it x and w have the same number. Nothing else changes, since x keeps its number.
* *The repair touches nothing else.* v is not a neighbour of w unless w = x (v is full, and w is in no taken branch). x is in no taken branch of w: otherwise that branch would contain v, which is next to x, and v is a cut node. So x and the edge vx are still there.

**(c) Colours.** If a listed piece sits in T with the two colours exchanged, label T for its other colouring and return by f ↦ m − f.

## 3. The induction

Claim, for k = 6 and for k = 7: every tree with m edges is k-gracious, for either colouring. By induction on m.

* **m < k.** A tree that is not a caterpillar contains a node with three legs of 2 edges. So a tree with at most 5 edges is a caterpillar, and with 6 edges there is one exception, the node with three legs of 2 edges itself.
  For that one: 0 on the centre, 3, 5, 6 next to it, and 1, 4, 2 on the leaves behind them; lengths 3, 5, 6 and 2, 1, 4. Caterpillars have such a labelling, even without "mod k" (Classical, Rosa 1967): go along the spine and give the
  down nodes 0, 1, 2, ... and the up nodes m, m − 1, ... in the order in which they are met (the leaves at a spine node before the next spine node); the lengths come out m, m − 1, ..., 1.
* **m ≥ k.** By section 4 or 5, T contains a listed piece P. T − P has fewer edges, so it has a k-gracious labelling for the colouring we need, and P goes back by section 2. ∎

## 4. k = 6: every tree with at least 6 edges contains a listed piece

### The list

Branches are drawn as brackets: `()` is one edge to a leaf, `(()())` an edge to a node with two leaves. A sum such as A + L means both branches at the same node. Names:

| L | A | B | C | S | P3 | P4 |
|---|---|---|---|---|---|---|
| `()` | `(())` | `(()())` | `(()()())` | `(()()()())` | `((()))` | `(((())))` |
| 1 edge | 2 edges | 3 edges | 4 edges | 5 edges | path of 3 edges | path of 4 edges |

The *top* of a branch is its node next to the cut node. The branches at one node that make up 4 edges are nine: P4, C, `((()()))`, `(()(()))`, P3 + L, B + L, A + A, A + L + L, L + L + L + L.
"X | Y same (other)" is a piece with X at one cut node and Y at another one of the same (other) colour.

* **F0.** Every choice of branches at **one** node with 6 edges in total (48).
* **F1.** L | X, same and other, for every single 5-edge branch X except S, `((())(()))` and `(()(()()))`; and L | `((())(()))` same. (13)
* **F2.** A | Y, same and other, for each of the nine Y, except these four: P4 other, C other, 4L other, A + A same. (14)
* **F3.** L + L | Y, same and other, for each of the nine Y, except these two: A + A other, 4L same. (16)
* **F4.** P3 | 3L same and other; P3 | P3 other; P3 | B same. (4)
* **Fourteen larger pieces:**

| name | piece | needs |
|---|---|---|
| H1, H2, H3 | at one node: S + S + A; S + B + A + A; six S | |
| J2 | S + S \| L + L other | first node full |
| J3 | 3S \| 3L other | first node full |
| J4 | 4S \| 4L other | both nodes full |
| J5 | 5S \| S same | first node full |
| J6 | S + S \| L + L other | second node full |
| K1 | S + A \| S same | first node full |
| K2 | S + A + A \| 3L other | |
| K3 | S + B \| 4L other | |
| K4, K5, K6 | B + A + A \| B + A same; S + A \| B + A same; S + B \| A + A same | |

(Total 48 + 13 + 14 + 16 + 4 + 14 = 109.)

**From here on, T is a tree with at least 6 edges that contains no listed piece; we reach a contradiction.**

### 4.1 Two small branches

Root T at some node. X is a branch at u and Y a branch at w, both pointing away from the root, both with 2 to 5 edges, X ≠ Y, neither containing u or w. u = w is allowed. All cuts below are made at u or inside X, and at w or inside Y.
If the two cuts fall on the same node, that node is u = w and the 6 edges form a piece of F0. *Same* and *other* compare a node with u. The top of X is other.

**(O)** Y contains A or L + L (at w or at a node inside Y): take a leaf of Y farthest from w and its neighbour y; y is in Y because Y has at least 2 edges; all of y's branches away from w are leaves; one leaf gives A at the node before y, two give L + L at y.

**Lemma 1.** If X has 4 or 5 edges, then X is S, C or P4.
* *4 edges.* `((()()))` and `(()(()))` go with A and with L + L in both colours (F2, F3), and (O) applies.
* *5 edges.* Y has a leaf, that is, L at some node. By F1, X is S, `((())(()))` or `(()(()()))`.
  * `(()(()()))` has B + L at its top, which goes with A and with L + L in both colours. Contradiction with (O).
  * `((())(()))` has A + A at its top (other). Y has no L at a same node (F1). An A at an other node has an L at the next node, which is same: excluded. An A at a same node goes with A + A (F2; the two cut nodes have
    different colours). L + L at a same node contains such an L: excluded. L + L at an other node goes with A + A (F3, equal colours). So Y has neither, against (O).

**Lemma 2.** If X is C or P4, then Y = A, and w is an other node.
Y has no L + L (F3), and no A at a same node (F2). So by Lemma 1 Y is one of A, P3, P4 (S, C, B contain L + L). The A hangs two steps from w in P4, one step from w in P3, and at w itself in A. So w is other for Y = P4, same for Y = P3, other for Y = A.
* Y = P4: exchanging the roles, X has no L + L, so X = P4. Then P3 at the top of X (other) and P3 at the top of Y (same) form P3 | P3 other (F4).
* Y = P3, w same: if X = C, use 3L at its top and Y (F4). If X = P4, use P3 at its top (other) and Y at w (same): P3 | P3 other.

**Lemma 3.** If X = P3, then Y is not S; Y is not B with w same; Y is not P3 with w other. (F4; in S use 3L at the top.)

### 4.2 One centre

**Lemma 4.** T has no node r all of whose branches have at most 5 edges.

Suppose r is such a node. By F0 no choice of branches at r has 6 edges in total; so T has at least 7 edges. Apply 4.1 with u = w = r.

* **A 5-edge branch X.** No L at r. The other branches have at least 2 edges in total, so there is a Y; by Lemma 1, X = S.
* **A 4-edge branch X.** No A at r, and at most one L (4 + 1 + 1). At least 3 edges remain, so there is a Y ≠ A: against Lemma 2.
* So all branches are L, A, P3, B, S. At most one has 3 edges, at most two are A.
* **No S.** With no 3-edge branch, L's and A's without a choice of total 6 have at most 5 edges in all; with one, A excludes L (3 + 2 + 1), and L's alone give at most 3 + 2. So the list is a 3-edge branch + A + A.
  * P3 + A + A: use A + A at r and the A at the top of P3: A | A + A other (F2).
  * B + A + A: from the top of an A, the branch through r has 1 + 3 + 2 = 6 edges (F0).
* **s ≥ 1 branches S.** No L (5 + 1). No P3 (Lemma 3). So: s times S, at most one B, at most two A.
  * s = 1. S + A and S + B: from the top of the A or B, the branch through r has 1 + 5 = 6 edges. S + A + A: from the top of S, the branch through r has 1 + 4 edges; with one leaf, 6. S + B + A: from the top of S, the branch through r has
    1 + 3 + 2 = 6. S + B + A + A is H2. (S alone has 5 edges.)
  * s ≥ 2 with an A: H1. s ≥ 2 with B: J6, taking S + S at r and both leaves of B (the top of B is full, and other).
  * Only S: s = 2: from the top of one, the branch through r has 1 + 5 = 6. s = 3, 4, 5: take all but one at r, which is then full, and at the top of the last S two, three, four leaves: J2, J3, J4 (for s = 5 the top is full too).
    s ≥ 6: H3. ∎

### 4.3 Two ends

An **end** is a node u with one neighbour kept aside such that all its other branches have at most 5 edges and together at least 7. These are the *branches of the end*.

**Lemma 5.** T has two ends u ≠ w such that no branch of either contains u, w or a node of a branch of the other.

Root T at a centroid r: every branch at r has at most n/2 of the n nodes. Call a branch pointing away from r *big* if it has more than 5 edges. A branch with 6 edges is in F0. In a branch with 7 edges the top has branches with 6 edges in total, again F0.
So a big branch has at least 8 edges, and the branches at its top have at least 7. By Lemma 4 some branch D at r is big. Go down from its top as long as there is a big branch below. This stops at a node u whose branches away from r are all small,
and together have at least 7 edges: an end inside D, with its neighbour towards r kept aside.

D has at most n/2 edges, so the other branches at r have at least n − 1 − n/2 ≥ |D| − 1 ≥ 7 edges in total. If one of them is big, it contains an end w in the same way. If all are small, r itself is an end w, with the top of D kept aside. ∎

Compare the two ends of Lemma 5. By F0 no choice of branches at one end has 6 edges in total.

**The branches of both ends are L, A, P3, B, S.** Let X be a branch of u with 4 or 5 edges. The end w has a branch Y with at least 2 edges (six L are in F0). By Lemma 1, X is S, C or P4. If X is C or P4, then by Lemma 2 every branch of w is A or L; without a choice of total 6
these have at most 5 edges together, not 7.

As in Lemma 4, each end is now either **{P3 or B} + A + A**, or **s ≥ 1 times S, at most one of P3 and B, at most two A** (and no L).

**No P3.** Let P3 be a branch of u.
* If w has an S: Lemma 3. So w is Z + A + A with Z = P3 or B.
* If u is P3 + A + A: for w other, A + A at u and A at w (F2). For w same, A + A at w and the A at the top of P3 (F2).
* If u has an S: Z = P3 falls to Lemma 3 with that S. So Z = B. For w same: P3 | B same. For w other: the leaves L + L of B hang at a same node, and four leaves hang at the top of S, an other node: L + L | 4L other (F3).

So an end is E0 = B + A + A, or s ≥ 1 times S with at most one B and at most two A.

**u and w have the same colour.** Suppose not. E0 and E0: A + A | A other. Otherwise let u have an S, with 4L at its top, an other node. The end w has a branch S, B or A. In S and B, L + L hangs at the top, a same node: L + L | 4L other (F3).
And A hangs at w itself, an other node: A | 4L in equal colours (F2).

**Equal colours.** By H1, H2, H3 each end is one of
E0; S + A; S + A + A; S + B; S + B + A; s times S; s times S + B, with 2 ≤ s ≤ 5. All ends are full when all their branches are taken. Every S or B of the other end has its leaves at a node of the other colour, and that node is full when all its leaves are taken.

| one end | the other | piece |
|---|---|---|
| s times S, 2 ≤ s ≤ 5 | has an S | s = 2: J2, s = 3: J3, s = 4: J4, s = 5: J5 |
| at least two S | has a B (E0 included) | J6 |
| S + A | has an S | K1 |
| S + A + A | has an S | K2 |
| S + B | has an S | K3 |
| S + B + A | S + B + A | K5 |
| E0 | E0 | K4 |
| E0 | S + A, S + A + A, S + B + A | K5 |
| E0 | S + B | K6 |

*Every pair is in the table.* If one end is E0, the other is E0 (K4), has two or more S (J6, since E0 has a B), or has one S (last two rows). If neither is E0, both have an S; rows 1, 3, 4, 5 settle everything in which one end is s times S, S + A, S + A + A or S + B.
What is left is S + B + A and s times S + B, in any combination: both have a B, so J6 if one has two or more S, and otherwise both are S + B + A (K5).

So T contains a listed piece after all. ∎

## 5. k = 7: every tree with at least 7 edges contains a listed piece

The plan is the same, and the exceptions are fewer: they are all made of stars. New name: **T** = `(()()()()())`, 6 edges, a node with five leaves. *Small* now means at most 6 edges.

### The list

* **G0.** Every choice of branches at **one** node with 7 edges in total, except A + S and B + C (113).
* **G1.** L | X, same and other, for every single 6-edge branch X except T, and for 3A, P3 + P3, P3 + B, B + B; and L | T same. (47)
* **G2.** For every single 5-edge branch X: L + L | X same and other, and, except for X = S, A | X same and other. Also A | 5L same and other. (36)
* **G3.** X | Z, same and other, for every single 4-edge branch X (there are four) and each Z of P3, B, L + A, 3L, except X = C with Z = B. (30)
* **G4.** P3 | 4L and B | 4L, same and other. (4)
* **Six larger pieces.** M7: seven T at one node. M2, M3, M4, M5: i times T | i times L, other, first node full (i = 2, 3, 4, 5; for i = 5 the second node full too). M6: six T | T, same, first node full.

(Total 113 + 47 + 36 + 30 + 4 + 6 = 236.) From here on (T now being a star), **W is a tree with at least 7 edges that contains no listed piece**, and we reach a contradiction.

### 5.1 Two small branches

Setting as in 4.1: X at u, Y at w, both away from the root, 2 to 6 edges each, X ≠ Y as places in the tree, neither containing u or w, u = w allowed. If both cuts fall on u = w, the piece is in G0 (the two exceptions of G0 are exceptions below as well).

**Lemma 6.** Let X have at least as many edges as Y. Then one of these holds: both have at most 3 edges; X = S and Y = A; X has 4 edges and Y = A; X = C and Y = B; X = Y = T and w is a same node.

* **X has 6 edges.** Y contains a leaf, so X = T, and every leaf of Y hangs at an other node (G1). The top of X carries 5L. If Y = A: A | 5L (G2). If Y has 3 edges, it is P3 or B: G4 with four of the five. 4 edges: Y | 3L (G3).
  5 edges: Y | L + L (G2). So Y has 6 edges, and by exchanging the roles Y = T. Its leaves hang at its top, which must be other, so w is same.
* **X has 5 edges.** Y has no L + L (G2). By (O) it contains an A, so X = S (G2). If Y has 5 edges, the roles exchanged give Y = S, which contains L + L. 4 edges: Y | 3L, with 3L at the top of S (G3).
  3 edges: Y = P3 (B contains L + L), and P3 | 4L (G4). So Y = A.
* **X and Y have 4 edges.** The branches at the top of Y are P3, B, L + A or 3L. X with them is in G3 unless X = C and they are B. In that case take 3L at the top of X, and Y whole (G3).
* **X has 4 edges, Y has 3.** G3, unless X = C and Y = B. ∎

**Lemma 7.** Let the branches at a node all have at most 3 edges and together at least 7, and suppose W has a leaf outside them that is not one of the branches at this node. Then W has a piece.
Two branches of 3 edges go with that leaf (G1), and so do three A. Otherwise there is at most one branch of 3 edges and at most two A, and the rest are L. Then some choice has exactly 7 edges (G0): 3 + 2 + 2, or 3 + 2 + two L, or 3 + four L; without a 3-edge branch,
2 + 2 + three L, 2 + five L, seven L. ∎

### 5.2 One centre

**Lemma 8.** W has no node r all of whose branches have at most 6 edges.

Suppose r is one. By G0 no choice at r has 7 edges in total, except A + S and B + C. Let X be a largest branch at r; apply 5.1 with u = w = r.

* **6 edges.** No L at r, and there is another branch, so by Lemma 6 all branches are T, n ≥ 2 of them. n = 2: from the top of one, the branch through r has 1 + 6 = 7 edges. n = 3, ..., 6: take all but one at r, which is then full, and
  n − 1 leaves at the top of the last: M2 to M5 (for n = 6 that top is full too). n ≥ 7: M7.
* **5 edges.** At most one L at r (5 + 1 + 1). The other branches have at least 2 edges in total, so by Lemma 6 X = S and the others are a ≥ 1 times A and l ≤ 1 times L. If a ≥ 3: 3A at r and a leaf of S (G1).
  If a ≤ 2: from the top of S, the branch through r has 1 + 2a + l edges, between 3 and 6; add 4 to 1 of the four leaves there to make 7 (G0).
* **4 edges.** At most two L at r. The other branches have at least 3 edges in total, and are L, A, or, if X = C, B (Lemma 6). B + B or 3A at r go with a leaf inside X (G1). A and L are not both there (4 + 2 + 1).
  * No B: then exactly two A and no L. From the top of an A, the branch through r has 1 + 4 + 2 = 7 edges.
  * One B, X = C: not two A (3 + 2 + 2). So besides C + B there is nothing, L, L + L or A. From the top of C, the branch through r has 1 + 3 = 4 edges and 0, 1 or 2 more; add 3, 2 or 1 leaves of C to make 7.
* **At most 3 edges.** As in Lemma 7. If r has two 3-edge branches or three A (6 edges), there is a further branch at r. If it is L, G0; if not, it has a leaf inside, G1. ∎

### 5.3 Two ends

An *end* is defined as in 4.3, with branches of at most 6 edges, together at least 7. **Lemma 5 holds again, with the same proof:** a single branch with 7 edges is in G0, so a branch that is not small has at least 8 edges and the branches at its top have at least 7; use Lemma 8 for Lemma 4.

So W has two ends u and w. Neither has only branches of at most 3 edges, by Lemma 7 with a leaf of the other end. So each has a branch with at least 4 edges, and by Lemma 6 those are T and T, and u and w have the same colour. By Lemma 6 again, every branch of
u or w with at least 2 edges is T, and there is no L (6 + 1). So the ends are a times T and b times T, with 2 ≤ a, b ≤ 6 (M7), and a ≤ b say.

* a ≤ 5: all a at u, which is then full, and a leaves at the top of one T at w: M2 to M5 (for a = 5 that top is full too).
* a = b = 6: all six at u, and one T at w: M6.

So W contains a listed piece after all. ∎

## 6. What is machine-only

* **The labellings of the listed pieces**, in the [certificate format](../../src/gracious/CERTIFICATE.md): [short_k6.jsonl](check_gracious6_B/short_k6.jsonl), 375 plain ones and 24 repairs of 6 each, 519 in all; [short_k7.jsonl](check_gracious6_B/short_k7.jsonl),
  938 plain ones and 30 repairs of 7 each, 1148 in all. They were found by program, and checking one is counting remainders; nobody has done all by hand. The pieces with repairs are J2 to J6 and K1, and M2 to M6.
* **Nothing else.** The put-back step, the induction, the base and sections 4 and 5 are by hand. That a piece *fails* for some difference is never used.

So `cert_k6`, `cert_k7` and both programs for half (B), `centroid.py` with `small.py`, are no longer needed for the theorem. They remain a separate confirmation. M6 is the one piece not taken from `cert_k7`: there the other node is
marked full. It was labelled by a small swap search ([stars.py](check_gracious6_B/stars.py)).

## 7. The check

`sh notes/proofs/check_gracious6_B/run.sh` (g++ and python3 only, at most 4 threads, about 1.5 minutes). Written from the certificate format, without reading the authors' checkers or referee A's code. **Result: all passed, for both k.**

| program | what it checks | result |
|---|---|---|
| [cert.py](check_gracious6_B/cert.py) | every labelling, from section 2 | short lists: 109 and 236 lines, 0 bad; `cert_k6` 2301 and `cert_k7` 1943 lines, 0 bad; also k = 2 to 5 |
| [steps.py](check_gracious6_B/steps.py), [steps7.py](check_gracious6_B/steps7.py) | each step of sections 4 and 5 by plain search, only with the short lists | every step right (about 5900 and 4000 cases) |
| [avoid.cpp](check_gracious6_B/avoid.cpp) | sections 4 and 5 again by another route: all kinds of rooted tree without a piece pointing away from the root, then all sizes with a centroid as root | k = 6: nothing above 10 edges is left, k = 7: nothing above 12; short lists and full certificates alike. Under 0.2 s each |
| [small.py](check_gracious6_B/small.py) | every tree to 10 (k = 6) or 12 edges (k = 7), cuts in every direction | every tree with at least k edges has a piece |
| [compare.py](check_gracious6_B/compare.py) | avoid.cpp against plain search, on the full lists and random sub-lists | same answer every time (k = 6 and 5: about 295 000 rooted trees in separate runs; k = 7: in run.sh) |
| [putback.py](check_gracious6_B/putback.py) | the induction itself: cut, label the rest, put back, check from section 1 | every tree to 12 edges in both colourings; random trees to 150 nodes; trees made of the exceptional ends, with thousands of repairs, many with x a cut node: 0 bad |

**Why avoid.cpp covers all sizes.** Two branches are of the same kind if they have the same shape (when it occurs in the list) and contain the same cuts of unfinished two-node or three-node pieces, with colours; then they behave alike in every tree. There are finitely many kinds. No node without a piece has two branches of kinds of unbounded size.
A centroid's largest branch has at most half the nodes, so the others, all bounded, bound the tree (12 and 14 nodes for the short lists, 30 and 42 for `cert_k6` and `cert_k7`). Below that bound the possible sizes are computed exactly.
With `cert_k7` the sizes left, 0 to 7 and 12 edges, are the ones referee A found with `centroid.py`; A's report notes that this half had only one program; it now has two.

**Controls that must fail, and do:** one number changed in a labelling, one number changed in a repair, one difference removed, one full mark removed: 300 of 300 refused each, for both k. avoid.cpp given a list with one line missing: compare.py notices, for both k.
Leaving out one listed piece at a time: k = 6, 32 of 109 change the outcome of avoid.cpp; k = 7, 51 of 236; among them, each time, all the larger pieces. (The others are convenient for the written proof, not needed one by one.)
This is the drop-line control that was missing at k = 7; it is on avoid.cpp, not on `centroid.py`.

## 8. What `src/gracious/WRITEUP.md` should change

1. Half (B): cite sections 4 and 5 here. If the long lists are kept, their (B) is `centroid.py` **and** `small.py k M` together, M ≥ 10 for k = 6 and M ≥ 12 for k = 7 (referee A's repair, now made there).
2. "Both halves are computer-only" is no longer so for (B). Three-node pieces are not needed for k = 6 or 7.
3. Round 5: the base for k = 7 needs no computer check from the paper; section 3 does it by hand.
4. The *full* mark on a line without repairs has no effect on the put-back step; [CERTIFICATE.md](../../src/gracious/CERTIFICATE.md) could say so.

**A lead: larger k.** The proof needs the pieces with exactly k edges and a few larger ones made of the shapes on which those fail. For k = 7 only 2 of 115 one-node pieces and 12 of 248 pairs fail, all of them made of star branches only, and the only pair of ends left is
"k − 1 or fewer stars with k − 2 leaves on each side". The base is known to 20 edges, so the same two tables for k = 8, 9, ... are the next thing to compute. Not tried.

## Words

| Word | Plain meaning | Example |
|---|---|---|
| k-gracious | graceful with a down/up colouring, only remainders mod k counted | the middle drawing, k = 6 |
| down, up | the two colours; an edge's length is its up node's number minus its down node's | white and grey in the picture |
| piece | branches cut off at one or two nodes; the nodes where they hung stay | the orange part |
| difference | number of the second cut node minus number of the first, mod k | 4 − 5 = 5 in the picture |
| full | all neighbours of the cut node but one are cut off | a node with three branches S, two of them taken |
| repair | the cut node itself gets a new number, together with the piece | needed for S + S \| L + L when the numbers differ by 1 |
| top (of a branch) | its node next to where it hangs | the node with four leaves in S |
| same, other | colour compared with the node u | the top of a branch at u is other |
| end | a node whose branches, but for one, are small (at most k − 1 edges) and have at least 7 edges together | k = 6: a node with branches S and A and one more neighbour |
| small | having at most k − 1 edges (a branch) | S for k = 6, T for k = 7 |
| centroid | a node none of whose branches has more than half the nodes | the middle node of a path |
