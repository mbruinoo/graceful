# From s inner nodes to s + 1

**Question.** [Statement R](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#r) is a finite check for each [skeleton](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#skeleton) ([`src/ready`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/WRITEUP.md)). How do we get from the skeletons with s inner nodes to those with s + 1? That is the moment when a leaf gets its first own leaf.

**What was found.**

1. **For all sizes: if the root v has only one inner node next to it, R follows from a smaller tree.** The root end is cut off and glued back on. One case stays out: the first node that branches has exactly two branches and no leaf. *Argued, from the gluing lemma; not refereed.* (§1)
2. **One small tree is enough to start from.** From one labelling of one tree with 2 inner nodes, small steps lead to labellings that settle R for *all* trees with 3 and 4 inner nodes and for 24 of the 26 with 5, whatever the numbers of leaves. A small step: a leaf becomes an inner node with 1, 2 or 3 leaves, or a node goes in on an edge, or one or two leaves go in; at most 3 old edges are re-placed. *Computer-assisted, not refereed.* (§2)
3. **The labellings above lie very close to those below.** For each of the 130 pairs (a skeleton with 6 inner nodes, one of 5 inside it) some stored labelling below becomes a ready one above with at most 2 edges re-placed; 116 pairs need none. With two leaves given at once, 1 is always enough. (§3)
4. **R holds for 17 more of the 75 skeletons with 6 inner nodes, for all leaf numbers: 16 by search, 1 by the argument in 1. That makes 60 of 75; 15 stay open and none failed. The separate check confirms 13 of the 16.** *Computer-assisted, not refereed.* (§4)
5. **The number of labellings needed does grow**, 2 to 3 times for each inner node up to 6, and faster after that. So a proof cannot be a list; it has to be the step. (§4)
6. **Building up leaf by leaf, or two leaves at a time, with at most 3 edges re-placed:** all 40 awkward trees tried at 30 nodes and all 40 at 50 were reached (4 of these 80 needed a second or third random start), and 9 of 18 at 100. The other 9 were not found in the time given. (§6)

**Not found:** the step for all skeletons. What is left is R when v has two or more inner nodes next to it, and the case left out in 1. For these the step is an **Observation** only: small steps were enough in 24 of 26 skeletons with 5 inner nodes and in all with 3 and 4. No literature search was made; no claim of novelty.

## Words

| handle | plain meaning | small example |
|---|---|---|
| T′, y, T, v, p, ready, clean set, cone, row | as in [`src/ready`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/WRITEUP.md): T′ the tree we have, v its root on 0, y the new leaf on p, T = T′ + y | |
| line | a graceful labelling, drawn: nodes on the number line, one edge of each length | edges 0–4, 0–3, 0–2, 2–1 |
| inner neighbour | a node next to v that is not a leaf | in `(2[1])`: only p |
| tree name | v outermost, `[ ]` is p, the number after a bracket is how many leaves sit there | `(1(2)[1])`: v with 1 leaf, a node with 2, p with 1 |
| birth | a leaf becomes an inner node x and gets J = 1, 2 or 3 leaves at once | the picture in §2: the leaf on 4 |
| K edges re-placed | after making room, K of the old edges get other ends; all others keep theirs | K = 1 in that picture |
| node on an edge | a new inner node goes in the middle of an edge between two inner nodes | v – p becomes v – m – p |
| walk | the tree stays the same, at most 3 edges are re-placed | |
| grow | one or two leaves go in on nodes that are inner already | |
| settled | cones of finitely many lines hold every choice of leaf numbers | |
| pool | the lines found so far for all skeletons of one size | |
| throat, beside | a gap under every edge; the two nodes at its sides are beside it | gap between 2 and 3, nodes 2 and 3 |
| root end | v and the nodes after it, each with one inner node below, up to the first node w that branches (or the last inner node) | v – c – w in §1 |
| leafless fork | an inner node with exactly two inner nodes below it and no leaf | w in `(2(0(1)[1]))` |
| cut at w | cut an edge w–b: B is the whole branch at b, L the rest | §5, picture |
| depth t of w | t slots lie between w and the throat | w on 1, throat between 2 and 3: t = 1 |
| arc | an edge, drawn | |

## 1. The root end can be cut off

![the root end glued on](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/skel_strip.png?raw=true)

Let v have exactly one inner neighbour, so at least two leaves. Walk from v: v = c₀, c₁, c₂, … as long as the node has exactly one inner node below it. The walk ends at w, which has none or at least two. Leaves on the way do not matter. H is the branch at w, with w as its root.

**Lemma 1 (argued).** *(a) If the walk does not meet p: a line of H with w on 0, ready at p, gives a line of T′ with v on 0, ready at p.
(b) If the walk meets p: any graceful line of H with w on 0 gives one. If w has no inner node below it, H is a star and nothing is needed.*

*Why (a).* Lay v, the walk and all their leaves as a zigzag: v on 0, its leaves and c₁ at the far end, the leaves of c₁ and c₂ at the near end, and so on, each time the leaves first. This is a graceful line with a throat, and the last node placed, w, is beside it. By the [gluing lemma](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (README §29, **Proved**; graceful: Huang, Kotzig and Rosa 1982) H, with y in it, can be put into the throat at w. The result is graceful, and y comes off alone because it does so in H. v is at the outer end of the zigzag and does not move.
*Why (b).* First the branch at p. If p = w, take H with p on 0 and put y on a new last slot: its edge is the longest one, so it comes off alone. If w lies below p, start with w on 0 and add the nodes from w up to p one at a time. Put the next node on a new last slot, joined to 0, and turn the line round: now the new node is on 0. Put its leaves on new last slots. This ends with p on 0; then add y as before. Now glue this at p as in (a), with the zigzag stopped at p. ∎

*Example.* v with 2 leaves, c with 1 leaf, w. Zigzag: 0–5, 0–4, 0–3, 1–3, 2–3, throat between 2 and 3. H = `(1(2)[1])` with y: 0–7, 1–7, 0–5, 0–4, 2–5, 3–5, 6–7. Glued: slots 0 to 12, y on 4.

**What it gives.** Let H have fewer inner nodes than T′, as it always does here. If w has three or more neighbours in H, then (a) is R for a smaller tree, and (b) asks for a branch node of a smaller tree on 0. w has fewer only when it is a *leafless fork*. So:

> **Step lemma (argued).** *Assume for all trees with at most s inner nodes: R, and that every branch node can stand on 0. Then R holds for every tree with s + 1 inner nodes in which v has exactly one inner neighbour, unless the walk from v ends in a leafless fork.*

The second assumption is implied by R\* but not by R alone.

| inner nodes | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| skeletons | 3 | 9 | 26 | 75 | 214 | 612 |
| settled outright (the inner nodes form a path from v to p) | 1 | 1 | 1 | 1 | 1 | 1 |
| by smaller trees, any leaf numbers | 1 | 2 | 5 | 13 | 36 | 101 |
| by smaller trees, if the fork has a leaf | 0 | 2 | 7 | 21 | 58 | 160 |
| not covered: v with two or more inner neighbours | 1 | 4 | 13 | 40 | 119 | 350 |

*Check* ([`strip.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/strip.py)): 3,000 random gluings to 80 nodes, 0 wrong; 1,053 of them with p above w, the turning round of (b).

## 2. Climbing from one tree

![a leaf becomes an inner node](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/skel_birth.png?raw=true)

Start: `(2[1])`, v with two leaves and p with one, the line 0–5, 0–4, 0–3, 2–3, 1–3. Allowed: birth, node on an edge, walk, grow, each with at most 3 edges re-placed, and doubling of clean sets. No line is taken from anywhere else.

| inner nodes | skeletons | settled for all leaf numbers | lines used | from |
|---|---|---|---|---|
| 3 | 3 | 3 | 6 | the one line above |
| 4 | 9 | 9 | 75 | the pool for 3 |
| 5 | 26 | 24 | 775 | the pool for 4 |

* **How** ([`aim.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/aim.py)): z3 names leaf numbers that no cone holds. Lines below are doubled to just the leaf numbers needed, and the step is tried there.
* **Checks.** [`check7.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/check7.py) shares no code with the search. It checks each line and each clean set from the definitions, and asks z3 again whether the cones hold everything. [`stepcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/stepcheck.py) checks the birth step: 3,574 random births, none with more edges re-placed than allowed. The parent of each line was not stored, so "from below only" rests on the search program.
* **The hardest ones** are often leafless forks: `([()()])` was the last with 4 inner nodes to close, `([(()())])` was not reached at all. These are the skeletons Lemma 1 leaves out.
* **Two were not reached from below**: `(()()[()])` and `([(()())])`, after three rounds. The rows still missing have no leaf at the branching node, for example `(2[0(0(6)(3))])`. Both are settled in [`src/ready`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/WRITEUP.md) with lines from other sources, so R is not in doubt there; the climb is.
* **What this does not say.** The lines below were chosen, not given. `src/ready` §5 showed that an arbitrary line below can be 9 edges away. The hypothesis of an induction would have to carry a whole pool.

## 3. Bigger next to smaller

For each stored line below and each place for a birth: the least K. Then the best line for each pair (bigger skeleton, end node taken off).

| from → to | leaves at once | lines × places | K = 0 | 1 | 2 | 3 | more | cut off | pairs | best K = 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 → 4 | 1 | 17 | 6 | 4 | 4 | 3 | 0 | 0 | 9 | 4 | 3 | 1 | 1 |
| 3 → 4 | 2 | 17 | 11 | 4 | 2 | 0 | 0 | 0 | 9 | 6 | 1 | 2 | 0 |
| 3 → 4 | 3 | 17 | 9 | 3 | 5 | 0 | 0 | 0 | 9 | 6 | 2 | 1 | 0 |
| 4 → 5 | 1 | 252 | 47 | 84 | 60 | 38 | 23 | 0 | 36 | 25 | 11 | 0 | 0 |
| 4 → 5 | 2 | 252 | 144 | 80 | 21 | 7 | 0 | 0 | 36 | 33 | 2 | 1 | 0 |
| 4 → 5 | 3 | 252 | 70 | 93 | 66 | 21 | 0 | 2 | 36 | 32 | 3 | 1 | 0 |
| 5 → 6 | 1 | 3,456 | 581 | 1,076 | 926 | 541 | 332 | 0 | 130 | 116 | 13 | 1 | 0 |
| 5 → 6 | 2 | 3,456 | 1,693 | 1,243 | 404 | 69 | 13 | 34 | 130 | 124 | 6 | 0 | 0 |
| 5 → 6 | 3 | 3,456 | 862 | 1,301 | 928 | 150 | 0 | 215 | 130 | 127 | 3 | 0 | 0 |

* "Cut off": the search was stopped at its limit, so the least K is not known.
* **Two leaves at once is the easy birth.** Half of all places take a pair with nothing else moved, against one in six for a single leaf. With 4 inner nodes below, 171 of 252 places take some number of leaves from 1 to 6 with nothing moved.
* One skeleton of each size has no place for a birth: the path from v to p. Lemma 1 settles it.

## 4. Six inner nodes, and how many lines are needed

[`src/ready`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/WRITEUP.md) had settled 43 of the 75 and left 32 open. Clean sets of 3 to 6 leaves, and searches aimed at the leaf numbers z3 names ([`close.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/close.py)), **close 16 of the 32** for all leaf numbers: 142 to 437 lines each ([certificate](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/cert/s6new.txt)).

* **Separate check:** 13 of the 16 confirmed in full. For `(((())[])())`, `((([()()])))` and `((([()]))())` the lines and clean sets are confirmed, but the checker's z3 ran out of time on the question whether they hold *every* choice of leaf numbers. For those three that rests on the search program's own z3 run.
* **One more by Lemma 1:** `((()()[()]))` was not closed by search, but v has one inner neighbour and the branching node has three inner branches. So it follows from R for `(()()[()])`, which `src/ready` settled (argued, plus that computation).
* **Still open, 15:** `(((()))([]))`, `(((()))[()])`, `(((()[]))())`, `(((([])))())`, `((()())([]))`, `((()([]))())`, `((())(()[]))`, `((())(([])))`, `((())()()[])`, `((())()([]))`, `((())([()]))`, `((()[()])())`, `((()[])()())`, `((([]))()())`, `(()()()([]))`. All trees with at most 3 leaves on each node are held there too. The program stopped at 200 seconds each, mostly because z3 became slow with 180 to 560 cones, not because a tree without a ready line turned up.
* All 15 have v with two or more inner neighbours: exactly the kind Lemma 1 does not reach.

**Growth.** Lines needed (greedy choice) to reach every tree with at most 3 leaves (or at most 2) on each node other than v and p. 7 and 8 inner nodes: a random sample of 12 skeletons each.

| inner nodes | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| skeletons filled, at most 3 leaves | 3 of 3 | 9 of 9 | 26 of 26 | 75 of 75 | 12 of 12 | 0 of 12 |
| mean / most lines | 2.0 / 3 | 4.9 / 9 | 11.3 / 20 | 33.4 / 68 | 172.8 / 301 | – |
| skeletons filled, at most 2 leaves | 3 of 3 | 9 of 9 | 26 of 26 | 75 of 75 | 12 of 12 | 11 of 12 |
| mean / most lines | 1.7 / 2 | 3.2 / 5 | 6.5 / 12 | 14.4 / 29 | 46.7 / 83 | 129.5 / 206 |

* From 3 to 6 inner nodes each new inner node multiplies the lines by 2 to 3; after that by 3 to 5. The number of trees in the box grows by 4 (or 3) each time, so from 7 on the lines no longer save anything clear.
* Part of the jump at 7 is ours: those pools were searched for 10 minutes for 12 skeletons, those for 6 much longer, and a richer pool needs fewer lines. All these numbers are upper bounds.
* 8 inner nodes with 3 leaves was not tried in earnest: the time ran out at 2 leaves. For 7 and 8 nothing was settled for *all* leaf numbers.

## 5. Tournament

**Which steps are needed?** Steps switched off one kind at a time, from the pool below, 15 seconds a skeleton. The numbers count skeletons settled for all leaf numbers. "Missing" means: not settled in that time.

| rule | 3 inner nodes (3) | 4 inner nodes (9) | smallest one missing |
|---|---|---|---|
| birth with 1 leaf | 1 | 3 | `(()[])` |
| (a) birth with 1, 2 or 3 leaves | 2 | 5 | `(([]))` |
| (c) node on an edge | 1 | 4 | `(()[])` |
| birth with 1 leaf, and walk and grow | 2 | 6 | `(([]))` |
| birth with 1 to 3 leaves, walk and grow | 2 | 7 | `(([]))` |
| node on an edge, walk and grow | 1 | 4 | `(()[])` |
| births and grow, K = 0 | 1 | 4 | `(()[])` |
| all but walk, K = 1 | 3 | 7 | `((()[]))` |
| all but walk, K = 2 | 3 | 8 | `((()[]))` |
| all, K = 3 | 3 | 9 | none |

* **(a) survives.** Two or three leaves at once were the only way for `(()[])`, 3 inner nodes, without grow, and for `(()([]))`, 4, with it.
* **(b) Hang a star by the hanging rule, then change the number of leaves.** A star fits in the throat when its node is beside the throat, or when exactly as many slots lie between as it has leaves; and y must not lie between ([`hang.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/hang.py), every case built). From the stored lines it reaches 1 of 3, 4 of 9, 10 of 26 and 48 of 75 skeletons with 3, 4, 5, 6 inner nodes. Only 46 of the 733 stored lines with 5 have a throat. **Dead as the only rule**, smallest `(()[])`. Removing the leaves of a star at depth 1 or more does not work: its edge then has the wrong length.
* **(c) Node on an edge** was the only way for the paths `(([]))` and `((([])))`. Lemma 1 settles those by hand, so it is not needed after that in the range tested.
* **(d) Cut the edge from w to a node b below it**, and keep *sets* instead of single lines. This is the strongest rule that is argued for all sizes; it has its own part, next.

### The cut rule

![a branch slides into the gap](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/skel_cut.png?raw=true)

**Lemma 2 (argued; the joining is Classical in method, Kotzig 1973, Huang, Kotzig and Rosa 1982, as in [`src/join`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/WRITEUP.md)).** *Let B be the whole branch at b, L the rest of the tree. Let L have a line with v on 0, a throat, and t slots between w and the throat. Let B have a line with b on slot |B| − 1 − t. Put B into the throat and join w to b. The result is graceful with v on 0. A leaf y that comes off its own part alone still does, if (y in B) it stands before b, or (y in L) it does not stand between w and the throat.*

*Why.* Every edge of L passes over the gap, so its length grows by |B|: these are the lengths from |B| + 1 up. B has 1 to |B| − 1. The edge from w to b has length t + (|B| − 1 − t) + 1 = |B|, the one missing. Take y out of B: every edge of L and the edge w–b get shorter by 1, and B without y is graceful. Take y out of L: L without y keeps its throat, and w–b keeps its length. ∎

**Sets, not lines.** The helm of this notebook suggested the view of [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md): keep the *set* of all t that L allows and of all slots that B allows, with y marked. **It does apply to readiness at p**: one common t is enough. Rows of T reached, with the sets taken from all lines ([`dsplit.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/dsplit.cpp), exact):

| v with two or more inner neighbours, nodes of T | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| a branch of v itself only ([`vsplit.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/vsplit.cpp)) | 2 of 7 | 10 of 30 | 43 of 111 | 160 of 375 | 549 of 1,211 |
| w only beside the throat ([`wsplit.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/wsplit.cpp)) | 2 | 11 | 50 | 194 | 711 |
| **any w, sets** | 3 | 16 | 65 | 238 | 833 |
| the same, share | 43 % | 53 % | 59 % | 63 % | 69 % |

With one inner neighbour: 12 of 12, 33 of 34, 90 of 94, 252 of 261, 708 of 726. The sets reach everything the wsplit cut reaches up to 11 nodes. The share still grows. The smallest row missed is still `((()[])(())())`, 7 nodes, so it is **dead as the only rule**; it covers the large trees better than the small ones.

*Check* ([`dcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/dcheck.py), no shared code): 20,000 random joins to 18 nodes, 39,978 leaves y tested, 0 wrong.

**What it says about the hypothesis.** Hang the branches of v one after another, the one with p last. The last one needs no throat; it needs a line with its root on slot |C| − 1 − t, ready at p, where t is fixed by the other branches. R is the case t = 0. So for v with two or more inner neighbours the smaller tree must be ready *with its root on a prescribed slot*. That is the stronger statement an induction on inner nodes would have to carry. It cannot hold for every slot of every tree: some of the rows missed above are exactly that.

## 6. The tower on 30, 50 and 100 nodes

One leaf or two at a time, p fixed, at most 3 edges re-placed per step, walks in between, every line ready at p. Start: the row with no smaller legal tree. Trees: 8 awkward families of [`src/w3/adv.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/adv.py), spiders and thin trees, p at random ([`climb.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/climb.cpp)). Each last line was checked by separate code.

| nodes | trees | reached | time for each | steps with 0 / 1 / 2 / 3 edges re-placed |
|---|---|---|---|---|
| 30 | 40 | 39 | 15 s | 548 / 102 / 23 / 12 |
| 50 | 40 | 37 | 40 s | 1,026 / 153 / 63 / 20 |
| 100 | 18 | 9 | 90 s | 514 / 46 / 30 / 13 |

* **The four misses at 30 and 50** were tried again with two other seeds, 40 s each. Each was reached with one of the two and missed with the other. So all 80 are reached; the misses were bad luck in the search, not walls.
* The 100-node list had 40 trees; I stopped the run after 18. The 9 misses were not tried again. They ended 9 to 43 nodes short.
* **Where it gets slow:** three equal big stars, and long bare legs with p in the middle.
* The slowest 30-node tree is `(2(0(0(0(0(0(14)[6]))))))`: once more a leafless fork at the end of the walk from v.
* A beam search with time limits, so these are counts of successes, not bounds. "Not reached" means not found.

## 7. What this leaves for (A)

* **By argument** only two kinds of T′ are left for the step: v with two or more inner neighbours; and a leafless fork at the end of the walk from v.
* **Next.** (i) The leafless fork: which rows with a root of degree 2 have no ready line? R can fail there, so the list must be known. (ii) v with two or more inner neighbours: for which slots t is a branch ready at p with its root on slot t? The share reached by Lemma 2 grows with the size, so a statement "from some size on", with the small trees by search, may be the right one. (iii) A builder like that of `src/e2e` that carries these marked sets; it should get past the wall at 100 nodes in §6. Not tried here. (iv) Store the parent of each line, to see whether one rule picks the edges that are re-placed.

## 8. Expected and found

[`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/skel/expected.md) was written before the runs.

| expected | found |
|---|---|
| every pair within 2 edges, half of them 0 | right from 4 → 5 on, and better: 116 of 130 need none; at 3 → 4 one pair needs 3 |
| a given line fails at 3 edges one time in five | wrong: one in ten |
| all with 4 inner nodes and more than 20 of 26 with 5 from below | right: 9 of 9, and 24 of 26. The two not found from below, `(()()[()])` and `([(()())])`, are settled in `src/ready`, with lines from other sources |
| 3 to 8 of the 32 stay open | wrong: 15 stay open |
| lines needed grow by 3 per free node | 2 to 3 up to 6 inner nodes, 3 to 5 after that |
| (a) never the only way | wrong: smallest `(()[])` |
| (b), (c) die early as only rules | right |
| 30 fine, 50 mostly, 100 stuck on long legs | 50 better than expected, all reached; at 100 half were missed, and big equal stars are as hard as long legs |

**Program faults, caught.** The first filling program let mirror images share one mark and showed holes in settled skeletons. The first version of `hang.py` forgot that y may lie between the node and the throat; its own check stopped it.

## 9. Commands

```sh
mkdir -p src/skel/out src/ready/out; for p in dirs holes near climb vsplit wsplit dsplit; do g++ -O3 -march=native -fopenmp -w -o src/skel/out/$p src/skel/$p.cpp; done; g++ -O3 -march=native -fopenmp -w -o src/ready/out/gline src/ready/gline.cpp     # needs z3-solver for python
python3 src/skel/check7.py src/skel/cert/up3.txt -size 3 -tests 50; python3 src/skel/check7.py src/skel/cert/up4.txt -size 4 -tests 100; python3 src/skel/check7.py src/skel/cert/up5.txt -size 5 -tests 100; python3 src/skel/check7.py src/skel/cert/s6new.txt; python3 src/skel/stepcheck.py 1200
python3 src/skel/strip.py 3000; src/skel/out/wsplit 12; G=1 src/skel/out/dsplit 12; python3 src/skel/dcheck.py 20000; src/skel/out/vsplit 12; for s in 2 3 4 5; do python3 src/skel/hang.py $s; done
for J in 1 2 3; do for s in 3 4 5; do python3 src/skel/births.py $s 3 $J 1000000; done; done; python3 src/skel/anyj.py 4 6
src/skel/chain.sh; src/skel/tourn.sh; src/skel/retry5.sh; src/skel/close.py; src/skel/need.py     # the climb, the tournament, six inner nodes, growth: arguments in the first lines; random search, other lines each time
python3 src/skel/ptrees.py 30 4 7 > src/skel/out/t30.txt; src/skel/out/climb 15 3 5 < src/skel/out/t30.txt > src/skel/out/c30.txt; python3 src/skel/climbchk.py src/skel/out/c30.txt
python3 src/figs/skel_steps.py
```
