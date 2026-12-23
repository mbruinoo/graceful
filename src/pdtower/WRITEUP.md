# Can the step carry itself? Towers of leaves and pairs with v fixed

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`trap_A`](../../tools/meet/referee/trap_A.md), [`trap_B`](../../tools/meet/referee/trap_B.md)). README §32 says which parts are **Proved**, with the repairs, and which are not.

**The question.** [PD](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (§29) says: for every tree and every node v of largest degree, some graceful line with v on slot 0 lets every leaf come off, alone or in a true pair. For an induction we want a property that survives taking those leaves off again and again, with v staying on slot 0: a **tower**.

**What was found.**

1. **A tower of leaves and true pairs down to the star exists for every node of degree 3 or more, at every size to 17 nodes (S), and then S Fails at 22.** 0 misses among 67,500 rooted trees at 16 nodes and 183,290 at 17, every step re-checked. The first failure is v with bare legs of 14, 6 and 1 edges (exhaustive); by §4 it fails for infinitely many trees. (§2, §3)
2. **No property of (T, largest-degree v) can be carried by leaf and pair steps with v fixed and finitely many base cases (§4).** *Argued, with a computer-made case list, for all sizes; not refereed.* Every path on which v has legs b ≥ 8 and a ≥ 4b + 13 has no such tower to the star, and finitely many other base cases do not repair that, whatever the property says.
   The reason is the **zigzag trap**: only the zigzag line can feed one leg for ever, and a tower that leaves the zigzag never gets back to it. After that it dies fast: a tower on a path that leaves the zigzag at r ≥ 11 nodes adds **at most 6 more nodes**, whatever r is.
   It is not only paths: v with legs a, 7, 1 has no tower for any a ≥ 94.
3. **Any one leaf, alone (E).** *For v of largest degree and any leaf y not on v, some graceful line with v on slot 0 has y coming off alone.* Two exceptions, at 9 and 11 nodes; none at 12 to 18 (622,641 cases at 18); all found on 15 kinds of attack trees at 30, 50, 70 and 100 nodes and on the hard shape at 32, 40 and 60. E implies the conjecture and is much cheaper to test than PD. It is **not a step**: nothing is promised about the rest. (§5)
4. **PD itself does not carry.** "Every leaf comes off into a line where again every leaf comes off, for ever" **Fails** at 9 nodes, already for two rounds. (§1)
5. **Up to about 40 nodes the towers are easy to find on bushy trees**, easier than PD lines: the hard shape of [`pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md) at 40 nodes gives 30 of 30 in at most 4 s. What kills them is long bare legs and nothing else we met. (§3)
6. **A rule that names the leaf.** "Always take the next leaf from the largest branch" has no miss for degree 3 or more from 6 to 15 nodes (exhaustive). (§2)

**So the exact place where the step breaks:** leaves and pairs, v fixed, one long bare leg beside others. A move that feeds a long leg away from the zigzag is needed. Steps of three nodes only delay it (first failure found on a path of 42 nodes, legs 24 and 17); folding short loops onto v repairs most but not all long thin cases tried (§6).

Status: everything marked *argued* is written below and **not refereed**; the case list of §4 (d) comes from one program, checked against two others at single sizes. Everything else is computed; the bound is given each time. What I expected first, often wrongly, is in [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdtower/expected.md).

*Literature.* Which nodes can sit on slot 0: Van Bussel, Discrete Math. 277 (2004) 193–218, as quoted in [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) (**Classical**; the rooted trees with no line at all found here, 1, 0, 3, 3, 4, 5, 9, 9, 14 at 6 to 14 nodes, all have v of degree 1 or 2 and are his class). E is the "leaf extension" statement on [MathWorld](https://mathworld.wolfram.com/GracefulTree.html) with v pinned to slot 0.
Lines with a throat are Rosa's α-labelings (1967). No search was made for the zigzag trap; no claim of novelty.

---

## 1. The tournament

`tower.cpp` lists every graceful line of every rooted tree with v on slot 0 and follows every leaf and true pair downwards. Entries are the numbers of (T, v), v of largest degree, with **no** line in the class.

| class of lines | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| every leaf comes off, for ever | 3 | 11 | 68 | 214 | 718 | 2,234 | |
| every leaf comes off into a line where every leaf comes off | 1 | 4 | 17 | 27 | 93 | 270 | |
| PD, and some step into such a line again, down to the star | 1 | 0 | 4 | 11 | 19 | 77 | 279 |
| every leaf comes off into a leaf-or-pair tower | 0 | 0 | 1 | 1 | 3 | 5 | |
| **leaf-or-pair tower** (some leaf or pair, again and again) | 0 | 0 | 0 | 1 | 1 | 1 | 0 |

* Smallest failures of the first row: `(((())())((()))())`, `((((())))(((()))))`, `(((())())(())(()))`, 9 nodes.
* The three misses of the last row are paths with v inside; the first has legs 8 and 3.
* **What closes the last row:** ask for *degree of v at least 3* instead of largest degree. Then it has no miss to 15 nodes, exhaustively over all 670,789,524 lines at 15. That is **S**.
* Not enough: single leaves only (first miss at 8 nodes, `(((()))((()))())`); keeping the degree of v at 3 or more all the way down (1, 1, 3, 3, 6, 10 misses at 10 to 15). Enough: pairs whose brackets do not change places.

## 2. S to 17 nodes, and which leaf goes first

| nodes | rooted trees, v of degree ≥ 3 | misses | how |
|---|---|---|---|
| to 15 | all | 0 | every graceful line |
| 16 | 67,500 | 0 | finder, every step undone and re-checked |
| 17 | 183,290 | 0 | same |

**Any leaf can go first**, nearly: for a leaf class not on v, some tower starts with it. 0 misses at 12 and 13 nodes, 2 at 14.

**A fixed rule for the next leaf** (exact, `rule.cpp`, pairs missed with v of degree 3 or more):

| rule | 13 | 14 | 15 |
|---|---|---|---|
| **from the largest branch** | 0 | 0 | 0 |
| largest branch, deepest leaf in it | 0 | 0 | 0 |
| deepest leaf, then the node with most leaves | 0 | 1 | 1 |
| node with most leaves | 1 | 0 | 1 |
| deepest leaf | 0 | 5 | 4 |
| shallowest | 4 | 14 | 34 |
| leaf alone on its node | 6 | 20 | 35 |
| from the smallest branch | 9 | 29 | 57 |

## 3. S at larger sizes

`up.cpp` builds upwards from the single edge at v and keeps a limited number of lines per size. It cannot say NO. `chkup.py` undoes every tower found.

| trees | nodes | found |
|---|---|---|
| 15 kinds of attack trees | 30 | 59 of 59, at most 1.3 s |
| | 50 | 49 of 59 |
| | 70 | 32 of 38 that finished (59 asked) |
| v with 4 or 5 big different branches (the hard shape for PD) | 32 | 30 of 30 |
| | 40 | 30 of 30, at most 4 s |
| | 60 | 19 of 20 that finished (30 asked) |

**The failures** (`spi.cpp`: all lines of a spider reachable from the edge, exhaustive):

* All 455 three-legged spiders with legs of at most 13 edges have a tower.
* **First NO: legs 14, 6, 1 at 22 nodes.** Then 15 with (4,4), (5,1), (6,1), (6,3), (7,1), (8,3), (9,3), (11,3), (12,3); 16 with (6,1), (6,2), (6,3), (7,1), (7,2); 17 with (4,4), (5,2), (6,1), (6,2), (7,1); 18 with (4,1), (5,1), (5,2), (6,1); 19 with (4,1), (5,1); 20 with (4,1). The list is complete to 26 nodes, not for longer legs.
* v with legs 15, 5, 1, 1 (23 nodes) has none, and 15, 4, 1, 1 has exactly one line. Both were on record in [`src/bigpar`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bigpar/WRITEUP.md); this is separate code.

**Paths, v inside, exact to 56 nodes:** a tower exists only when the legs are nearly equal, nearly 1 : 2, or one leg has at most about 4 edges.

## 4. The zigzag trap

```
 slots   0   1   2   3   4   5   6   7
 Z       v . . . . . . . . . . . . . a      v - a - b - c - d - e - f - t :   0-7, 7-1, 1-6, 6-2, 2-5, 5-3, 3-4
             b . . . . . . . . . c
                 d . . . . e
                     f . t                  t is on the shortest bracket, and the gap f|t lies under every bracket
 Y       the same with one leaf of v added on slot 8
```

Call a line of a path (v on slot 0) *open* when some gap lies under every bracket and an end of the length-1 bracket is a leaf. In an open line the next node goes into that gap, for ever. Z and Y are open.

**(a) An open line cannot be reached from one that is not open.** *Argued* (for steps that add one leaf or a pair, 4 or more nodes).
1. If some bracket misses each gap, that stays so: a new node only cuts an old gap in two, and a bracket that did not pass over it still does not. So the gap g under every bracket must already be there, and the length-1 bracket u–w lies across it. Suppose neither u nor w is a leaf.
2. Nothing goes into g: then u–w keeps length 1, and u, w are still not leaves. Not open.
3. Something goes into g: then all old brackets grow, so a new bracket has length 1. If it belongs to a node in g, that node hangs on u, on w or on the other new node in g; new nodes hang only on old leaves or on v, so none of these is possible (v beside g happens only to 3 nodes). If it belongs to a node outside g, it does not pass over g, and no gap is left under every bracket. Not open. ∎

**(b) The open lines of a path are only Z and Y, one each per size.** *Argued* (4 or more nodes).
1. Let t be the leaf on the length-1 bracket u–t; the gap g between them lies under every bracket. So the bracket of length 2 passes over g and shares u or t. It is not on t, a leaf. So it is on u.
2. Take t off. It lay beside g, so every other bracket passed over it: all lengths drop by 1, the line is graceful, and the gap is still under every bracket. u had only these two brackets, as an inner node of a leg, so now u is a leaf on the length-1 bracket: open again.
3. Go on until u is v. Then g is beside slot 0 and every bracket starts at v: a star with one or two leaves. Read backwards: each step puts the new tip into g. That is Z from one leaf and Y from two. ∎

The same words hold for **every spider with v in the centre**: its open lines are the zigzag with 0 to K − 1 single leaves of v on the last slots, K lines per size when v has at most K legs.

Checked separately: among all graceful lines of paths on 4 to 11 nodes exactly 2 are open at each size (`openlines.py`); 0 returns among all path towers to 64 nodes; with 3 legs, 0 returns to 24 nodes.

**(c) After leaving, one leg cannot run ahead of the other.** *Argued, from the path law* ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**). Outside open lines, a leg takes at most 2 single leaves in a row (3 if its tip was on the last slot: after one insert, with v held on slot 0, the tip is inside). Every other step adds at least one node to the other leg and at most one to this one. So if the other leg gets Δb nodes, this one gets at most 4Δb + 3.

**(d) The bound, for every r.** *Computer-assisted, no size limit, one code; not refereed.* From Z or Y with r ≥ 11 nodes, take any step that does not give Z or Y, then go on in every possible way. **At most 6 nodes can be added.** The most, by r:

| r | 3, 4 | 5 | 6 | 7 | 8 | 9 | 10 | from 11 on |
|---|---|---|---|---|---|---|---|---|
| nodes added | no limit seen (61, 60 at 64 nodes) | 6 | 5 | 3 | 2 | 2 | 9 | **at most 6** |

To 300, 6 is reached at r = 16, 35, 46, 65, 76, 95, …, 286: always r ≡ 5 or 16 (mod 30). At r = 12, 24, 30, 42, 54, 60 there is no way out at all.

*How r can be an unknown* (`symb.cpp`, 10 s). Say one leaf goes into gap s with bracket length l. By rule T1 the bracket of length l passes over it and the bracket of length l − 1 does not. Either one of these two is a bracket added earlier, and l is known up to 1; or both are zigzag brackets, and then s sits at their ends: 2s = R ± l + (a small bounded number).
Together with l = distance from s to the leg's tip that is one linear equation for s, with 1 or 3 in front of s. A pair gives two such equations with determinant 1, 3, 5 or 9. So each step has a short list of candidates, each of the form (p·r + q) / d.
The program keeps r = Mk + i with k unknown, splits k into residue classes when a division asks for it and into ranges when a comparison changes its answer, and drops a candidate only when a necessary condition fails. In all it meets 251 families of lines, 20 with 6 nodes added, none with 7.

*Checks.* `leave.cpp` does the same by plain exhaustion for one r at a time: the maxima agree at all 290 values r = 11 to 300 (and 8 larger ones to 500), the numbers of lines at all but r = 15 and 16, where the symbolic run keeps 2 too many, which is the safe side. To 62 nodes a third program, `phase.py`, agrees with `leave.cpp`. An example of a family: r = 30k + 5 allows 6 more nodes for every k.

**What follows.** **A path with v on it and legs a, b with b ≥ 8 and a ≥ 4b + 13 has no leaf-or-pair tower.** Let the tower leave Z or Y at r nodes; there one leg has at most one node. If r ≥ 11, the shorter leg ends with at most 1 + 6 = 7 nodes. If r ≤ 10, both legs have at most 9 nodes when it leaves, and by (c) a ≤ 9 + 4b + 3. ∎

**Finitely many base cases do not help.** v has largest degree on a path. Suppose some class of lines (v on slot 0) steps down by leaves and true pairs, except on finitely many base trees, whatever else the class asks for. Take a path with legs a, b and a line of it in the class; it comes down to a line L of a base path, whose legs are at most some fixed number q.
By (b), L is a zigzag or not open. Not open: by (a) and (c), a ≤ q + 4b + 3. A zigzag, left at r ≥ 11: the shorter leg ends with at most 7 nodes, or with at most 1 if it is never left. A zigzag left at r ≤ 10: a ≤ 9 + 4b + 3. So b = 8 and a larger than q + 44 has no line in the class. ∎

**Three legs on v: the same trap, without a single bound.** Points (a), (b), (c) hold for every spider with v in the centre. For (d) there is a difference: with three legs the most nodes added is 13 for every r from 12 to 130, but the symbolic run finds families with 15, first at r = 21,358. So the growth has no visible common bound.
What can be asked instead: *fix the short legs; for which lengths a of the long leg is there a tower?* The program answers for all large a at once (`CAPS`):

| short legs | share of all large a that have a tower | |
|---|---|---|
| 2 | .90 | |
| 3 | .53 | |
| 4 | .20 | |
| **5, 6, 7 or 8** | **0** | none with r ≥ 30 |
| 2, 1 | 1 | |
| 3, 1 | .94 | |
| 4, 1 | .49 | |
| 5, 1 | .017 | a = 103, 126, 158, 159, 216, 306, … |
| 6, 1 | .0023 | a = 103, 158, 645, 1561, 1616, 1618, 2103, … |
| **7, 1 or 8, 1** | **0** | none with r ≥ 60 |

The shares are exact: the good a fill whole residue classes (for 6, 1: a ≡ 103, 158, 645 mod 1458 and two classes mod 7290). *Check:* for short leg 2, 3, 4, 5 and a = 29 to 52 the answer agrees with the plain closure `spi.cpp` at every a; so does "no" for 6, 1 at a = 33 and 40.

So **S fails for v with legs a, 7, 1 for every a ≥ 94** (*argued with a computer-made case list, not refereed*): leaving at r ≥ 60 gives none, and leaving at r ≤ 59, with long leg at most 58, gives a ≤ 58 + 4·8 + 3 = 93 by (c). In the same way legs a, 8, 1 for a ≥ 98, and legs a, 6, 1 for a ≥ 41 outside the few classes (r = 11 to 59 run as well).
v has degree 3 there and it is the largest degree. So setting the paths apart does not save a leaf-or-pair induction, and by (b) and (c) finitely many base trees do not either.

## 5. E: any one leaf, alone

*For every tree, every v of largest degree and every leaf y not on v, some graceful line with v on slot 0 has y coming off alone, leaving a graceful line.*

* **Observation**, 12 to 18 nodes: 0 exceptions. Below 12 exactly two: `(((()()))(())((*)))` (9 nodes) and `(((()()))((()()))((*)))` (11), the leaf marked `*`.
* *Only lone leaves need checking* (argued): if y has a twin, take the line for the tree without the twin and double y in place (sibling lemma, [README §28](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**). Cases at 16, 17, 18 nodes: 84,327, 228,768, 622,641.
* Larger: attack trees 325, 339, 342, 342 of the same number at 30, 50, 70, 100 nodes, slowest 3.6 s; hard shape 60 of 60 at each of 32, 40, 60. Tied stars (v with D branches, each a star with at most D − 1 leaves, D = 3 to 7): 1,271 of 1,272. **Open:** `((()()()()())(()()()()())(()()()()())(()()()()())(()()()())(()())((*)))`, 36 nodes, 20 s. The two known exceptions are of this kind.
* "Largest" matters: with v of degree 3 or more only, exceptions go on (1, 1, 1, 1, 2, 1, 1, 4 at 9 to 16 nodes; the last two sizes "not found"), all on branches that are nearly stars.
* Leaves on v are left out: at 7 nodes such a leaf is an exception.

*Two leaves in a given order, both alone* (samples): not found for 12 %, 6.7 %, 4.2 %, 1.3 %, .6 %, .3 %, .08 % at 9 to 15 nodes; 163 of 163 found at 30. *Five in a row:* 96 of 163 at 30. Three at the tip of one leg need an open line (path law), so no fixed j ≥ 3 can hold in every order.

## 6. Larger moves

| move added to leaf and pair | what it does | first failure |
|---|---|---|
| a leaf with its parent | | path legs 14, 5 and 15, 4 (20 nodes); spider 16, 6, 1 |
| that, and any three nodes in one step | repairs v with legs 15, 5, 1, 1; no failure on paths to 38 nodes, all three-legged spiders to 22 | **42 nodes**, path legs 24, 17 and 25, 16 (39 to 41 not run) |
| fold a loop of length 1 or 2 onto v (README §30) | 10 of 12 thin failures at 12 to 30 nodes get a line that comes down | 36 and 37 nodes: the sampled lines (19,587 in all) did not |
| loops to length 3 | 11 of the same 12 | |

The gluing lemma does not help here: a spider with v in the centre and two or more long legs does not split at any other node (README §29).
The loop move is the only one that touches the long leg far from its tip. That fits §4: what is needed is a step that feeds a leg without the zigzag.

## 7. Where this leaves the hunt

* **Give up** on: any class of lines that steps down by leaves and pairs only, v fixed, to finitely many base trees, whatever else is asked of it. That includes every strengthening of PD of the form "and the rest is good again". PD itself is not touched: it only speaks of one step.
* **To referee first:** §4 (a) to (d), above all the candidate list in `symb.cpp`.
* **Two ways on.** (i) Let a step be a leaf, a pair, *or a loop fold*: the class is not refuted here. (ii) Split off the bare legs: prove S for trees whose bare legs have at most 13 edges (no failure known), and put long legs in by another move.
* **E** is the most robust simple statement met: cheap, two exceptions, none for seven sizes. Its use would be as a lemma about *one* leaf, not as an induction.

## 8. Commands

```sh
cd src/pdtower; mkdir -p out; pip install networkx
for p in tower rule rank two spi down up leave symb; do g++ -O3 -march=native -w -pthread -o out/$p $p.cpp; done
g++ -O3 -w -o out/trees ../../tools/meet/referee/work_glue_B/trees.cpp
python3 mkone.py; python3 mkseq.py; for p in one seq; do g++ -O3 -march=native -w -pthread -o out/$p out/$p.cpp; done
for n in $(seq 5 15); do out/tower $n; python3 tab.py $n; done          # section 1; 15 takes 8 min
for n in $(seq 6 14); do out/rule $n; done; python3 w.py 14             # section 2
./bg.sh; python3 chkup.py 2 < out/v17.r                                 # S at 16 and 17
./spl.sh sp 3000000 3 4 26; out/spi sp 3000000 14 6 1                   # section 3
python3 openlines.py 11; python3 phase.py 64; K=3 python3 phase.py 24  # section 4 (a), (b)
out/leave 6 300; out/symb 7 11                                          # section 4 (d): one r at a time; every r
out/leave 6 130 3 24; out/leave 6 110 4 24; CAPS="6 1" out/symb 99 11 59; CAPS="7 1" out/symb 99 60 > out/c; python3 dens.py out/c   # three legs; some 5 min
out/trees 18 D | python3 mark.py lone | out/one > out/e18.r; python3 chk1.py < out/e18.r     # section 5
python3 seqm.py 2 40 1 | out/seq | python3 chks.py -q
out/spi sptc 3000000 24 17                                              # section 6
```

Finder runs have a clock and vary a little.
