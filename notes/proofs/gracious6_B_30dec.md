# Every tree is 6-gracious (reader B, 30 Dec 2026)

**Theorem.** Every tree has a labelling that is graceful modulo 6 and in which every edge's length is the number of its up node minus the number of its down node.

The method is that of Grannell, Griggs and Holroyd (*Modular gracious labellings of trees*, [Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)), who proved k = 2, 3, 4, 5: detach pieces that use every remainder
equally often, relabel the node next to a cut where needed, and show that no tree avoids the list of pieces. The labellings for k = 6 were found by program ([write-up](../../src/gracious/WRITEUP.md)).

**What this file adds.** The list shrinks from 2301 pieces to **109**, and the half "every tree with at least 6 edges contains a listed piece" gets a **written proof** (section 4), at every size, with no computation in it.
What stays machine-only is the table of labellings of those 109 pieces (section 5).

![a tree with a piece cut off and put back, and its linear diagram](../../figures/gracious6_B.png)

*The picture:* the orange piece is cut at two nodes, a branch of 2 edges at the grey node 5 and branches of 3 and 1 edges at the white node 4. ([script](../../src/figs/gracious6_B.py))

## 1. Definitions

Colour the nodes of a tree *down* and *up* so that every edge joins the two colours. There are two such colourings. Let the tree have m edges. A labelling f of the nodes by remainders mod 6 is **6-gracious** for the colouring if

* the numbers f(v) contain each remainder as often as 0, 1, ..., m do;
* the lengths f(up end) − f(down end) mod 6 contain each remainder as often as 1, 2, ..., m do.

**Either colouring will do.** If f is 6-gracious for one colouring, then m − f is 6-gracious for the other: v ↦ m − v permutes 0, ..., m, and each length becomes (m − f(old down end)) − (m − f(old up end)), which is unchanged.

**Branch.** A *branch* at v is a neighbour of v together with everything behind it; its number of edges counts the edge to v. So a branch with e edges has e nodes, and v is not one of them.

**Piece.** Choose one or two *cut nodes* and take off some branches at each, so that no taken branch contains a cut node. The taken branches are then disjoint: a branch at v that misses w and a branch at w that misses v lie in different
parts of the tree. The nodes and edges taken off are a *piece*; the cut nodes stay. All pieces here have 6p edges, hence 6p new nodes. A cut node is *full* if all its neighbours but one are in taken branches.

## 2. Putting a piece back

T has m edges and the piece P has 6p. T − P is a tree with m − 6p edges, and {0..m} and {1..m} contain each remainder exactly p times more than {0..m−6p} and {1..m−6p}.

**(a) Plain.** Suppose T − P has a 6-gracious labelling, and the nodes of P can be numbered so that the 6p new numbers contain each remainder p times and the 6p new lengths do too. Then T is labelled. Lengths are differences, so all numbers
may be shifted by a constant: only the *difference* of the numbers on the two cut nodes matters, and for one cut node nothing matters. So a one-node piece needs one labelling, and a two-node piece one for each of the six differences.

**(b) Repair**, for differences that admit no such labelling. Let the cut node v be full, and let x be the neighbour that stays. In T − P the node v is a leaf, hanging at x by an edge of length b. Keep the numbers of T − P except the number of v,
and number v and P anew so that

> the 6p + 1 new numbers contain each remainder p times and the old number of v once more, and the 6p + 1 new lengths (P's edges and vx) contain each remainder p times and b once more.

Then the totals for T are right. The table gives such a labelling for the difference in question and **each** b = 0, ..., 5. (x has number f(v) − b if v is up, f(v) + b if v is down.) Three points need care:

* *What is left need not be 6-gracious.* T − P without v is only a set of numbers that keep their places; nothing is assumed about it.
* *x may be the other cut node w.* Then the difference of v and w is forced by b. The table has a labelling for every b, so in particular for the one that occurs, and in it x and w have the same number. Nothing else changes, since x keeps its number.
* *The repair touches nothing else.* v is not a neighbour of w unless w = x (v is full, and w is in no taken branch). x is in no taken branch of w: otherwise that branch would contain v, which is next to x, and v is a cut node. So x and the edge vx are still there.

**(c) Colours.** If a listed piece sits in T with the two colours exchanged, label T for its other colouring and return by f ↦ m − f.

## 3. The induction

Claim: every tree with m edges is 6-gracious, for either colouring. By induction on m.

* **m ≤ 5.** The tree is a caterpillar: a tree that is not contains a node with three legs of 2 edges, so has at least 6 edges. Caterpillars have such a labelling, even without "mod 6" (Rosa 1967): go along the spine and give the
  down nodes 0, 1, 2, ... and the up nodes m, m − 1, ... in the order in which they are met (the leaves at a spine node before the next spine node); the lengths come out m, m − 1, ..., 1.
* **m ≥ 6.** By section 4, T contains a listed piece P. T − P has fewer edges, so it has a 6-gracious labelling for the colouring we need, and P goes back by section 2. ∎

## 4. Every tree with at least 6 edges contains a listed piece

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

## 5. What is machine-only

* **The labellings of the 109 pieces** ([short_k6.jsonl](check_gracious6_B/short_k6.jsonl), in the [certificate format](../../src/gracious/CERTIFICATE.md)): 375 plain ones and 24 repairs of 6 each, 519 in all. They were found by program, and checking them is
  counting remainders; a person could do one in a minute, but nobody has done all. The six pieces with repairs are J2 to J6 and K1.
* **Nothing else.** The put-back step, the induction, the base and section 4 are by hand. That a piece *fails* for some difference is never used.

So `cert_k6` (2301 pieces) and both programs for its half (B), `centroid.py` with `small.py`, are no longer needed for the theorem. They remain a separate confirmation.

## 6. The check

`sh notes/proofs/check_gracious6_B/run.sh` (g++ and python3 only, at most 4 threads, about 2 minutes). Written from the certificate format, without reading the authors' checkers or referee A's code. **Result: all passed.**

| program | what it checks | result |
|---|---|---|
| [cert.py](check_gracious6_B/cert.py) | every labelling, from section 2 | short list 109 lines, 0 bad; `cert_k6` 2301 lines, 0 bad; also k = 2 to 5 |
| [steps.py](check_gracious6_B/steps.py) | each step of section 4 by plain search, only with the 109 pieces | every step right (about 5900 cases) |
| [avoid.cpp](check_gracious6_B/avoid.cpp) | section 4 again by another route: all kinds of rooted tree without a piece pointing away from the root, then all sizes with a centroid as root | short list: 145 kinds; nothing above 10 edges is left. `cert_k6`: 205 kinds, the same sizes left (0 to 5, 7, 9, 10). Under 0.2 s each |
| [small.py](check_gracious6_B/small.py) | every tree to 10 edges, cuts in every direction | every tree with 6 to 10 edges has a piece |
| [compare.py](check_gracious6_B/compare.py) | avoid.cpp against plain search, on the full list and random sub-lists | about 295 000 rooted trees in separate runs, same answer every time |
| [putback.py](check_gracious6_B/putback.py) | the induction itself: cut, label the rest, put back, check from section 1 | every tree to 12 edges in both colourings; random trees to 150 nodes; about 27 000 trees made of the ends of 4.3, with over 10 000 repairs, 3 300 of them with x a cut node: 0 bad |

**Why avoid.cpp covers all sizes.** Two branches are of the same kind if they have the same shape (when it occurs in the list) and contain the same cuts of unfinished two-node or three-node pieces, with colours; then they behave alike in every tree. There are finitely many kinds. No node without a piece has two branches of kinds of unbounded size.
A centroid's largest branch has at most half the nodes, so the others, all bounded, bound the tree (12 nodes for the short list, 30 for `cert_k6`). Below that bound the possible sizes are computed exactly.

**Controls that must fail, and do:** one number changed in a labelling, one number changed in a repair, one difference removed, one full mark removed: 300 of 300 refused each. avoid.cpp given a list with one line missing: compare.py notices.
Each of the 109 pieces left out in turn: for 32 of them, among them all fourteen larger pieces, avoid.cpp no longer settles half (B) or leaves larger trees. (The other 77 are convenient for the written proof, not needed one by one.)

## 7. What `src/gracious/WRITEUP.md` should change

1. Half (B): cite section 4 here. If the 2301-piece list is kept, its (B) is `centroid.py` **and** `small.py 6 M` with M ≥ 10 together (referee A's repair).
2. The sentence on `survivor.txt` (25 edges, no piece away from the root) is about an earlier list. With the present `cert_k6`, centroid-rooted trees without such a piece have at most 10 edges.
3. "Both halves are computer-only" is no longer so for (B). "Three-node pieces" are not needed.
4. The *full* mark on a line without repairs has no effect on the put-back step; [CERTIFICATE.md](../../src/gracious/CERTIFICATE.md) could say so.

**A lead.** Section 4 needs only pieces with k edges and a few larger ones made of the shapes on which those fail (here S, A, B). The same table of failing pairs for k = 7 would show at once which shapes remain. Not tried.

## Words

| Word | Plain meaning | Example |
|---|---|---|
| 6-gracious | graceful with a down/up colouring, only remainders mod 6 counted | the middle drawing |
| down, up | the two colours; an edge's length is its up node's number minus its down node's | white and grey in the picture |
| piece | branches cut off at one or two nodes; the nodes where they hung stay | the orange part |
| difference | number of the second cut node minus number of the first, mod 6 | 4 − 5 = 5 in the picture |
| full | all neighbours of the cut node but one are cut off | a node with three branches S, two of them taken |
| repair | the cut node itself gets a new number, together with the piece | needed for S + S \| L + L when the numbers differ by 1 |
| top (of a branch) | its node next to where it hangs | the node with four leaves in S |
| same, other | colour compared with the node u | the top of a branch at u is other |
| end | a node whose branches, but for one, are small (at most 5 edges) and have at least 7 edges together | a node with branches S and A and one more neighbour |
| centroid | a node none of whose branches has more than half the nodes | the middle node of a path |
