# Paying back complete sets of remainders: controls k = 2 to 5 close, k = 6 does not yet

## Covering with k-edge pieces for k = 11: a case that resists (30 Dec)

**Two cut nodes are not enough from k = 11 on, stars or no stars.** ([cover_k.py](cover_k.py).) Take three equal branches at one node, each a node with two children of which each is a node with two leaves or a path of
2 edges (7 edges a branch, 21 in all). No set of branches with exactly 11 edges exists at one or at two nodes: one node gives multiples of 7, and a second node inside a branch cannot make up 4. So the tree has no
piece of 11 edges at all, and reader B's covering argument, which worked for k = 6 and 7 with two cut nodes, does not carry over in general k. It is not about which pieces can be labelled: there is nothing to take.

![the 21-edge tree, with its piece at three cut nodes](../../figures/no_piece11.png)

* k = 11: among equal branches at one node (over 20 edges, fewer than 11 copies) there are 18 such trees. **Each has a piece of 11 edges at three cut nodes** with a labelling for all 121 differences (the whole
  branch, a branch of 3 edges and one of 1 edge).
* k = 13: 48 such trees; not tried at three nodes.
* Not done: a k = 11 certificate, the mixed branches at one centre, and the two-ends case. A certificate for k = 11 needs the three-node table as well. Guess: the number of cut nodes needed grows with k, which
  would end this route as a way to all primes.

## The sum rule against the tables, k = 3 to 13 (30 Dec)

**The sum of lengths explains part of the failures, not all. For prime k up to 13 every failing piece of k edges is made of stars.** ([sumrule.py](sumrule.py) with [sumrule.cpp](sumrule.cpp); one program family, plain
labellings, repairs not tried.)

![same weight everywhere, and one node different](../../figures/sum_rule.png)

**Sum rule (necessary).** Give a new node the weight +degree if up, −degree if down, and let g = gcd(k, all differences of new weights), c their common value mod g. Then the difference t between the cut numbers can
have a labelling only if σ·n_w·t + (c − 1)·k(k−1)/2 ≡ 0 (mod g) (n_w new edges at the second cut node, σ = +1 if it is up). One line: the lengths add to the sum of weight × number over new nodes plus σ·n_w·t.
It never forbids a one-node piece. It never claimed a failure that was not there, but the converse is **false**:

| k | failing: at one node + at two | explained by the sum | not (of these not stars) |
|---|---|---|---|
| 5 | 1 + 6 | 3 | 4 (0) |
| 7 | 2 + 12 | 4 | 10 (0) |
| 8 | 2 + 56 | 39 | 19 (9) |
| 9 | 1 + 30 | 16 | 15 (4) |
| 10 | 1 + 139 | 114 | 26 (10) |
| 11 | 4 + 26 | 6 | 24 (0) |
| 12 | 1 + 365 | 353 | 13 (5) |
| 13 | 5 + 34 | 7 | 32 (0) |

(Pieces the sum explains only in part are counted as explained.) Written before the runs and found: at k = 13 five one-node pieces fail, only stars fail; at k = 12 other shapes fail too. The other failures at
primes include every pair of stars with i and k − 2 − i leaves at one node, i from 1 to (k − 3)/2.

**Conjecture.** For prime k, a piece of exactly k edges, at one or two cut nodes, with a branch that is not a star, has a plain labelling for every difference. (Checked k = 3, 5, 7, 11, 13.)

**What would remain for "every tree is k-gracious, k prime"** (corrected by the helm, 30 Dec: the first version left out the base).
* (a) The Conjecture. One branch at one node already says: every rooted tree with k edges that is not a star on a stem of one edge can be numbered mod k with its root at 0, each remainder once on the new nodes and once on the edges.
* (b) (**Fails** as first stated, from k = 11: see the top section; pieces at three or more cut nodes are needed, and the Conjecture does not cover those.) Reader B's covering argument for general prime k, with stars as the only exceptions, plus a written construction for the larger all-star pieces (now found by swap search).
* (c) **The base: trees with fewer than k edges.** They have no piece at all, so (a) and (b) say nothing about them. For k > 2m this base is the gracious tree conjecture itself.
* So (a) and (b) together would not prove the tree conjecture. They would prove: *for prime k, if all trees with fewer than k edges are k-gracious, then all trees are.* That replaces the bound 10²⁴k⁴ of README 46 by k,
  and with the known base (gracious labellings of all trees to 20 edges, Grannell, Griggs and Holroyd) it would settle k = 11, 13, 17, 19.

## The two tables for k = 8, 9 and 11: are the failing pieces all made of stars? (30 Dec)

**No for k = 8 and 9; yes for k = 11** (Observation; [tables.py](tables.py), one program, plain labellings only, repairs not tried). A piece here has exactly k edges, at one node or at two; it fails if some difference
between the two cut numbers has no labelling. A *star* is a branch whose nodes beyond its top are all leaves. The program gives reader B's counts at k = 7 (2 of 115 and 12 of 248).

| k | one node: fail / pieces, not stars | two nodes: fail / pieces, not stars |
|---|---|---|
| 3 | 0 / 4 | 2 / 4, none |
| 4 | 1 / 9, none | 8 / 14, **1** |
| 5 | 1 / 20, none | 6 / 34, none |
| 6 | 0 / 48 | 26 / 96, **6** |
| 7 | 2 / 115, none | 12 / 248, none |
| 8 | 2 / 286, none | 56 / 672, **23** |
| 9 | 1 / 719, none | 30 / 1776, **8** |
| 11 | 4 / 4766, none | 26 / 12838, none |

So the pattern in what was computed is **k prime** (3, 5, 7, 11: only stars fail; 4, 6, 8, 9: other pieces fail too). A guess from four primes, not a proof. The failing pieces are listed in `tables_k8.txt`, `tables_k9.txt`, `tables_k11.txt`
(rerun `python3 tables.py K`; k = 11 takes about 2 minutes on 4 cores).

*Reader B (30 Dec): [`gracious6_B_30dec.md`](../../notes/proofs/gracious6_B_30dec.md) now proves half (B) for k = 6 **by hand** at every size, with 109 pieces and no three-node pieces; only their 519 labellings are
machine-only. So "both halves are computer-only" below is out of date for (B). The status is in the README.*

## Round 5: what holds for every k (30 Dec)

**New cases.** **k = 7 also passes both halves** (since **Proved**, like k = 6: [reader B's file](../../notes/proofs/gracious6_B_30dec.md)): `cert_k7.jsonl.gz`, 1943 pieces of at most 42 edges; [check/check_a.py](check/check_a.py): no bad line;
[check/centroid.py](check/README.md) (`CERT=../cert_k7.jsonl.gz python3 centroid.py 7`, about 13 minutes) and `small.py 7 12`, together (round 4 says why both are needed; for k = 7 the second must reach 12 edges): every tree with at least 7 edges has a listed piece. The trees with at most 6 edges are covered by the
paper's computer check of gracious labellings. So "every tree is 7-gracious" goes to the referee beside k = 6.

**What the lists show for k = 2 to 7** (Observation).
* **The trees with no piece are exactly those with fewer than k edges** (checked by the second program for k = 3 to 7; k = 2 likewise): a tree with fewer than k edges cannot lose a piece at all, and every other tree can.
* **The largest piece that had to be listed has (k−1)·k edges**: k = 2 to 6 by dropping longer lines from the certificates and rerunning the second program (with the next size down, k = 3 to 6, trees of every large
  size survive); k = 7: the first program does not finish with 35 and does with 42. This is about these lists, not a lower bound.
* Why partial copies do not help, in one case: among many copies of a star with k−2 leaves at one node, every node of a star, centre or leaf, counts the same mod k in "sum of edge lengths minus sum of node numbers",
  so a mixed piece (whole stars plus single leaves from elsewhere) forces an equation on the numbers already on the cut nodes. k whole stars have k(k−1) edges.

**Pieces of 2k edges at one node, for all k: not proved, no counterexample.** [hunt2k.py](hunt2k.py) (swap search, `hunt2k.cpp`): 9,554 rooted trees with 2k edges, k = 8 to 40 (two, three, four and five stars;
spiders with equal legs; random trees): all labelled. With the exhaustive k = 3 to 7 this is evidence only. A proof would have to label every tree of 2k edges mod k; a piece of k edges can fail, so it does not
follow from two halves.

**A tool that is proved for all k** (from Hall 1952 and Erdős–Ginzburg–Ziv 1961, both Classical). Take k leaves whose neighbours all have one colour, at any number of nodes. They go back if and only if their
neighbours' numbers add to 0 mod k: we need each number once on the leaves and each length once, which is Hall's theorem that a sequence of zero sum in Z_k is a difference of two permutations. For 2k such leaves
the same condition is enough: by Erdős–Ginzburg–Ziv some k of the 2k neighbour numbers add to 0, and then so do the other k. It does not remove the condition, so it does not by itself give a cut.

**Where "all k" breaks.** The method is a step ("a tree with at least k edges has a piece") plus a base ("trees with fewer than k edges are k-gracious"). For k more than twice the number of edges, k-gracious is
gracious (the paper's Proposition 1), so the base for all k is the gracious conjecture itself. The step never touches it. The base is known to 20 edges, so only the step is missing for k up to 21; the piece size
(k−1)·k, if it persists, is what makes each new k expensive.

---

## Round 4: certificate and second program (30 Dec). **Both halves pass for k = 6.** Since **Proved**: [reader B's file](../../notes/proofs/gracious6_B_30dec.md), 109 pieces.

**Statement to be refereed.** Every tree is 6-gracious. (Grannell, Griggs and Holroyd, 2001, proved k = 2, 3, 4, 5 by detaching pieces and re-attaching them; the method here is theirs, with the list found by
program.) We have not found k = 6 in what we searched.

| half | what is checked | by | outcome |
|---|---|---|---|
| (A) | every labelling in `cert_k6.jsonl.gz` (2301 pieces, format in [CERTIFICATE.md](CERTIFICATE.md)) | [check/check_a.py](check/check_a.py) | no bad line |
| (B) | every tree with at least 6 edges contains a listed piece | [check/centroid.py](check/centroid.py) and [check/small.py](check/small.py) `6 M` with M ≥ 10, **together** | both pass |
| base | the trees with at most 5 edges are graceful with the two-colour rule | [check](check/README.md) | labelled |

The second program was written by a separate AI agent from the format description only; it did not read the search programs. Both halves were computer-only here (see the note at the top).

* **This replaces Round 3's "open" part.** The second program looks for pieces in every direction, including the side towards the root, and there no tree from 6 edges up is left. So the check of trees up to 20 edges
  in the paper is not used.
* **Why half (B) needs two programs.** `centroid.py` settles every large size, but for pieces that point towards the centroid it tests only one tree of each size. For k = 6 the sizes with a centroid-rooted tree free of
  pieces pointing away are 1 to 5, 7, 9 and 10 edges; at 7, 9 and 10 the one tree tested says nothing about the others of that size. `small.py 6 M` with M ≥ 10 tries every tree of those sizes (at M = 12: 2,288 trees,
  and the only ones without a listed piece have at most 5 edges).
* **A flaw the second program found.** Some certificate lines listed two cuts at one node as cuts at two nodes. The pieces were right but the list, read as written, did not cover spiders for k = 5. `close3.py` now writes
  them as one cut; all certificates were rewritten and rechecked.
* **For the referee:** the definitions and the put-back step in CERTIFICATE.md (above all the repair), and the argument in `check/` that covers trees of every size.

Run: `CERT=cert_k6.jsonl.gz python3 close3.py 6 30 30 200` (about 7 minutes), then `check/README.md`.

---

## Round 3: cut in all directions (30 Dec). **For referee; nothing is claimed for k = 6.**

**What the program finds.** With pieces at up to three nodes and the paper's repair, **every tree with more than 340 edges has a piece that goes back mod 6**. So a smallest tree with no 6-gracious labelling,
if there is one, has at most 340 edges. **This does not yet give "every tree is 6-gracious":** the trees from 21 to 340 edges that have no piece are not labelled here (the published computer check stops at 20 edges).
One program, unrefereed.

| k | Q1, Q2 (most edges in a piece at one node; at two or three) | node kinds, branch kinds (of unbounded size) | a tree has a piece once it has more than |
|---|---|---|---|
| 2 | 4, 4 | 2, 1 (0) | 1 edge |
| 3 | 6, 6 | 6, 3 (0) | 5 edges |
| 4 | 12, 12 | 23, 13 (0) | 11 edges |
| 5 | 20, 20 | 36, 20 (0) | 19 edges (all covered by the published check, so k = 5 is complete: a control) |
| 6 | 30, 30 | 347, 244 (108) | 340 edges |
| 6 | 36, 30 | 557, 438 (252) | 400 edges |
| 6 | 36, 36 | 387, 268 (108) | 400 edges |
| 6 | 30, 36 | 559, 456 (256) | 400 edges |

Run: `g++ -O3 -shared -fPIC -o search.so search.cpp && python3 close3.py 6 30 30 200` (about 6 minutes).

### The argument, for the referee
1. A **kind** is everything about a rooted branch that decides which pieces it can take part in: which small branches sit at its node, and the pieces (and pairs of pieces) deeper inside, with their colours. The program grows
   all kinds of rooted tree that contain no good piece, merging only identical ones.
2. A kind is **unbounded** if it lies on, or after, a cycle of the derivation graph; otherwise every tree of that kind has at most L edges.
3. Checked: (a) a node takes at most D children; (b) no node has two children of unbounded kinds.
4. Root a tree with no good piece at its centroid. No branch holds more than half the nodes. By (b) at most one branch has more than L edges; by (a) there are at most D branches. So the tree has at most 2DL edges.

### What to attack
* `good()` in `close3.py`, above all the repair: the node next to the cut is relabelled, and the new nodes must supply the complete sets plus the one number and the one length that left with the old node.
* That `combine()` never accepts two pieces that overlap. **A bug of exactly this kind was found and fixed during this round** (a pair held a piece at the current node without recording which branches it used). The round 2
  table below was made before the fix; k = 2 to 5 were rerun after it and still close.
* No second program yet checks either half ("no tree avoids the list", "every labelling is right"). The good pieces are not written out as a certificate file.
* A search that reaches its step limit counts as "does not go back", which can only keep a tree in the list.

### Next
Label the finitely many trees with no piece: carry, with each kind, the set of its labellings' remainder counts (small excess over complete sets only), so that the closure itself shows every surviving tree has one.

---

**Result (second round, 30 Dec).** A compiled closure with the paper's repair reproduces the theorems of Grannell, Griggs and Holroyd for k = 2, 3, 4, 5 (**Classical**; this is a control, one program). For **k = 6 it did not
close** in the hour. The program only cuts away from one root, and the trees it got stuck on do have a piece when cut from the other side, so **no tree without a piece is known**.

## Run it
`g++ -O3 -shared -fPIC -o search.so search.cpp`, then `python3 close3.py k Q1 Q2` (Q1: most edges in a piece at one node; Q2: at two or three nodes). `NOREPAIR=1` switches the repair off.

| k | Q1, Q2 | outcome |
|---|---|---|
| 2 | 4, 4 | closes |
| 3 | 6, 6 | closes |
| 4 | 12, 12 | closes; **does not** without the repair, as in the paper |
| 5 | 20, 20 | closes, in under a minute |
| 6 | 24 to 42 | no: kinds of rooted tree keep growing, or a repeating step appears |

"Closes" means: finitely many kinds of rooted tree have no piece and no step repeats, so trees without a piece have bounded size; those small trees rest on the paper's computer check to 20 edges (the bound was not printed here).

## What blocks k = 6
* The repeating trees are long spines carrying 2-edge branches and leaves. `DOWN=1 python3 checktree.py 6 30 CODE` (a second, separate enumeration of cuts) agrees they have no piece cut away from the root;
  without `DOWN=1` it finds one, made from branches on the root side. So the next version must cut in every direction (grow trees from the middle, or close over pairs of ends).
* Three pieces of two 2-edge branches each, at three nodes of the same colour, fail mod 6 (24 numberings of the nodes); with mixed colours they never fail. Spines that put these branches on one colour are the hard shape.
* Speed: k = 6 makes tens of thousands of labelling searches; the closure itself is Python.
* A search that hits its step limit counts as "fails", which can only keep a tree in the list, never drop it.

## Not done
The proof for all k that every rooted tree with 2k edges hangs at one node (own lead) was not attempted this round.

---

# First round


**Result.** The list of detachable pieces for k = 6 **did not close** in this unit; neither did the controls k = 4 and 5 (k = 2 and 3 closed). This is a limit of the program's size caps and speed, **not** a
counterexample. What did come out (Observation, one program): a piece hung at **one** node can fail when it has k edges, but none fails with 2k edges, as far as checked.

![a piece that fails, and a bigger one that works](../../figures/gracious_pieces.png)

## Words
| word | meaning | example |
|---|---|---|
| k-gracious | graceful with a two-colouring (every edge's length is top colour minus bottom colour), only remainders mod k counted (Grannell, Griggs, Holroyd 2001) | right-hand drawing, k = 4 |
| piece | branches cut off at one node; the node stays and keeps its number; the new nodes and edges must use each remainder equally often | left: two 2-edge branches |
| two-node piece | branches cut off at two nodes; must work for **every** pair of numbers on the two nodes | a leaf at one node, a 2-edge branch at another |

## One-node pieces (`python3 rooted.py k p`: every rooted tree with pk edges)
| k | edges | rooted trees | without labelling |
|---|---|---|---|
| 3 to 10 | k | 4 to 1842 | none for k = 3, 6; else 1 or 2, root with two children that carry only leaves (k = 4: the path of 5 nodes rooted at its middle) |
| 3, 4, 5, 6, 7 | 2k | 48 to 87811 | **none** |
| 4, 5 | 3k | 12486, 235381 | **none** |

(The first-round programs `two.py` and `closure.cpp` are superseded by `close3.py`. Their "two-node" runs left out three-node pieces and the repair.)
