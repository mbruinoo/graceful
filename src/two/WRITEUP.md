# Two branches at once: nested shells

> **Credit (helm, 23 Dec 2026, ledger rows 214, 216).** The shell lemma below is Classical: Koh, Rogers, Tan, "Products of graceful trees", Discrete Math. 31 (1980), Theorem 5 with Corollary 7a (see `notes/papers_read_5.md` §1). What is ours here is its use on the branches of a given tree.

**What was found.** When a node must take its last two branches and neither fits after the other, they can still go in together.
Cut the branches into pieces and put the pieces inside one another like **shells**. Every shell but the innermost keeps a gap under its own
arcs, and the next shell goes into that gap. Then the arcs *inside* the shells use up every length except one per shell: the number of nodes
still open before that shell. So the arcs that *join* the shells must take exactly those lengths, and **in any order**. Putting one branch
after the other is one particular order. Other orders reach much deeper.

![keep and swap](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/two_swap.png?raw=true)

1. **[Shell lemma](#1-the-shell-lemma-argued)** (argued, by hand, all sizes): the rule above, for any pieces of any trees.
2. **[Swap](#2-keep-and-swap-for-any-two-branches-argued)** (argued, by hand, all sizes, any two branches): the two arcs at the root may trade lengths. Then the outer branch needs a line
   with a gap with its root on slot a − 1 − t (on the root's side), and the inner branch A (a nodes) needs *any* graceful line with
   a − 1 − t + near(C) slots before its root. It needs nothing beyond the slot sets of [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md).
3. **[Two bare legs](#3-two-bare-legs-at-most-four-shells)**: **at most four shells fill every case**, legs of a, b ≥ 2 nodes, every depth t ≤ a + b − 2, except legs 2, 2 at t = 2 and
   legs 3, 3 at t = 4, which have no filling at all. For all sizes this rests on a hand argument plus an exact computation with integer
   sets (isl) over 8 parity classes: argued, computer-assisted, **not refereed**. Checked from the definition by a separate program:
   68,699 fillings, every case with a + b ≤ 60 and 2,030 random cases up to 1,960 nodes, 0 wrong.
4. **[In the builder](#4-in-the-builder)**: with the slot-set builder of src/e2e, at 100 nodes legs-only trees go from 86.7 to 91.7 % and thin trees from 95 to 96.7 %; the other kinds and all kinds at 200 nodes do not change. Of the 14 smallest failures "v, no order fits" of src/e2e, 4 are now built. The commonest failure is now **q, no slot at all** (a deep branch with no known line with a gap: 15 of 35 failures in these runs), and the root failures left need a huge branch cut into pieces.
5. The 16-node wall: shells do not help a branch that has no line with a gap at all, except when that branch is the inner one at the
   root (the innermost shell needs no gap).

The Graceful Tree Conjecture stays open.

![four shells for legs of 4 and 10](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/two_shells.png?raw=true)

## Words

| Word | Plain meaning | Small example |
|---|---|---|
| filling (a, b, t) | v on slot 0, slots 1 to t taken by the rest of the tree, two legs of a and b nodes on slots t + 1 to t + a + b, their a + b arcs (two of them at v) of lengths 1 to a + b once each | picture above, left: (3, 3, 1) |
| [shell](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#shell) | a piece of one branch, put inside the gap of the shell around it; it has a gap under all its own arcs, except the innermost | four colours in the second picture |
| open count n_j | nodes not yet in shells 0 to j − 1: n_0 = a + b, n_1 = a + b − (size of shell 0), … | 14, 13, 8, 3 in the second picture |
| joining arcs | the arcs at v and the arcs from one shell to the next | black and red dashed |
| [keep, swap](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#keep-and-swap) | two shells, one per branch; keep = one after the other, swap = the two arcs at v trade lengths | the two halves of the first picture |
| k at once | k whole branches of v, one shell each, the arcs at v in any order | |
| depth, far, near | as in [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md): t slots behind v; far(C), near(C) = nodes of C at even, odd distance from its root | leg of 5: far 3, near 2 |
| slot set S(C), line set G(C) | slots of the root of C in lines with a gap under every arc; slots before the root in any graceful line of C | |

## 1. The shell lemma (argued)

Take k pieces P_0 (outermost), …, P_{k−1} with s_0, …, s_{k−1} nodes, and write n_j = s_j + … + s_{k−1}. Lay P_0 as a line with a gap under
every arc. Open the gap and lay P_1 in it, the same way, and so on; the innermost piece P_{k−1} may be any graceful line.

**Lemma.** The arcs inside the pieces have exactly the lengths 1, …, n_0, leaving out n_0, n_1, …, n_{k−1}.
So if k arcs join v and the pieces into one tree, the whole thing is a filling exactly when those k arcs have the lengths n_0, …, n_{k−1},
each once, in any order.

*Why.* Every arc of P_j passes over its own gap, and the n_{j+1} nodes of the inner pieces sit in that gap, so every arc of P_j gets
longer by exactly n_{j+1}. Its lengths were 1, …, s_j − 1; now they are n_{j+1} + 1, …, n_j − 1. These blocks, for j = 0 to k − 1,
are 1, …, n_0 with the numbers n_j left out. ∎

Putting the branches in one after the other is the case "outer branch gets n_0, the next n_1, …"
(Kotzig 1973; Huang–Kotzig–Rosa 1982; [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md) §3).
The freedom here is the order, and that a branch may be cut into several shells.

**Where a bare piece comes out.** A bare path of s nodes in a line with a gap under every arc, entered on slot i counted from the
outside, ends at depth i (counted from the gap): on the other side when s is even, on the same side when s is odd.
*Why.* The arcs alternate sides, so the sum of their lengths is 2·(sum of right slots) − 2·(sum of left slots) ± the two end slots,
and it is 1 + 2 + … + (s − 1). So the end slot is fixed by the start slot; the zigzag from slot 0, which ends at depth 0, fixes the constant. ∎
Such lines exist for every start slot except the exact middle when s is odd (Classical: Kotzig's depth sets, 1973; Cattell 2007; as in
README [§36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#36-arms-one-at-a-time-the-any-slot-theorem)); the code takes them from [`src/hub`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/hub/WRITEUP.md) and the last piece from `pathline` of [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/e2e.py).

## 2. Keep and swap, for any two branches (argued)

v is on slot 0 with t slots behind it; the outer branch C has c nodes, the inner branch A has a nodes, M = a + c. Two shells, so the
arcs at v must be M and a.

* **Keep** (the arc to C is M): the root of C stands on the far side, on slot t from the outside; then A needs a graceful line with
  a − 1 − t − near(C) slots before its root. This is "one after the other" (Corollary V of [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md)).
* **Swap** (the arc to C is a, the arc to A is M): the root of C stands on v's side, on slot a − 1 − t from the outside; then A needs a
  graceful line with a − 1 − t + near(C) slots before its root.

*Why.* Count positions from v. C's lines take far(C) slots on its root's side and near(C) on the other. Keep: C's root is t + 1 + near(C) + a + (far(C) − 1 − t) = M away from v,
and A's root is t + 1 + near(C) + g away, which is a when g = a − 1 − t − near(C). Swap: C's root is t + 1 + (a − 1 − t) = a away, and A's root is
t + 1 + far(C) + g away, which is M when g = a − 1 − t + near(C). The shell lemma does the rest. ∎

For two bare legs (every slot allowed but the middle one) swap works for **max(near(C), a − far(C)) ≤ t < a**, which keep and
one-after-the-other never reach when t ≥ far of both legs. Example (picture): two legs of 3 at t = 2.

## 3. Two bare legs: at most four shells

**Search.** [`shells.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/shells.cpp) tries all ways to cut two bare legs into k ≤ 4 shells (sizes, which leg, which side each shell starts on,
the order in which the legs visit them, which open count each joining arc takes) and follows the legs with the end rule of §1.
[`twolegs.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/twolegs.py) then writes out the actual line from bare-path lines and checks it.

| shells allowed | cases (a, b, t) without a filling, a + b = 100 (4,851 cases) | a + b = 4 to 48 |
|---|---|---|
| 2 (keep, swap) | 3,488 | |
| 3 | 338, on thin strips | |
| 4 | 0 | 0, except (2, 2, 2) and (3, 3, 4) |

([`tables/shell4_M4_48.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/tables/shell4_M4_48.txt).) The two exceptions have no filling of any kind (src/e2e found that by exhaustive search).

**All sizes (argued, computer-assisted, not refereed).** A shell pattern (the discrete choices above) is a set of integer points (a, b, t),
cut out by linear conditions in the hidden shell sizes, once the parities of a, b, t and of the shell sizes are fixed.
[`isl_par.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/isl_par.py) subtracts these sets, exactly and for all sizes at once, with the integer set library isl, from the set of all
(a, b, t) with 2 ≤ a ≤ b and 0 ≤ t ≤ a + b − 2, in each of the 8 parity classes. **In all 8 classes nothing is left** except (2, 2, 2) and (3, 3, 4) ([`tables/isl_classes.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/tables/isl_classes.txt) lists the four-shell patterns used per class; all 62 three-shell patterns are used first). About 10 minutes on 4 cores.
What is argued by hand: the shell lemma, the end rule, the existence of bare-path lines (Classical). What is computed: that the patterns cover every
point. The translation of a pattern into conditions was compared point by point with the direct search, at a + b = 28, 29, 30 (60 patterns each) and
41 (all 62 three-shell patterns): no difference ([`check_par.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/check_par.py)).

**Checked from the definition** by [`verify.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/verify.py), which shares no code with the search: every case with a + b ≤ 60 (66,669 fillings),
2,000 random cases with a + b ≤ 400, 30 with a + b up to 1,960; 0 wrong ([`tables/verify.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/tables/verify.txt)). A filling at a + b = 1,000 takes under a second.

## 4. In the builder

[`lasttwo.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/lasttwo.py) adds one last step to the slot-set builder of [`src/e2e`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md) (imported, not edited): when the root v cannot be finished,
take two of its branches as the last two; the others must give a line with a gap and v on slot 0 (slot sets), so t = far − 1 of that part. Then try keep and
swap (§2) with the slot sets, and for two bare legs the shells of §3. Every finished line is checked from the definition.
[`run_e2e.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/run_e2e.py) runs the final builder of src/e2e (method all3, 150 passes, 4 s per pass) on the same random trees, with and without it.

Trees built, percent, same trees for both columns ([`tables/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/two/tables), `e2e_*.txt`):

| kind | 100 nodes, as it stood | with the last two at once | 200 nodes, as it stood | with |
|---|---|---|---|---|
| caterpillar-like | 100 | 100 | 100 | 100 |
| crowded | 96.7 | 96.7 | 90 | 90 |
| no leaf next to a branch | 100 | 100 | 100 | 100 |
| legs only | 86.7 | **91.7** | 86.7 | 86.7 |
| lobsters | 90 | 90 | 70 | 70 |
| many of degree 2 | 95 | **96.7** | 96.7 | 96.7 |
| uniform | 96.7 | 96.7 | 96.7 | 96.7 |

![rates](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/two_rate.png?raw=true)

The 100-node column "as it stood" is exactly the table of src/e2e; at 200 nodes one crowded tree more is built here than there (time limits).
5 trees used the new step at 100 nodes, none at 200. Among the 14 smallest failures of src/e2e ([`tables/smallest14.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/tables/smallest14.txt)) the 4 now built used two legs in shells (2), swap (1) and three whole branches at once (1).

**What is still missing** (35 failures in the two runs with the new step): q, no slot at all 15; root failures that counting with two at once allows but the
rules do not find 10, and 1 that counting forbids; crowds of leaves 5; slot sets do not meet 4. The root failures at 100 nodes share a shape: one branch of 48 to 82 nodes and several of
5 to 24. The huge one must go in first and the middling ones then sink v below every pair. **k whole branches at once** (one shell each, every
order of the arcs at v, k = 3 to 6; `k_at_once` in lasttwo.py) builds none of them. What they need is the step that made legs work: cut a big
*branch* into pieces (segments of src/e2e), not only legs.

**The 16-node wall.** A branch with no line with a gap at all can only be the innermost shell, which needs no gap. So shells help it only when
it hangs on v and goes in last; deeper in the tree (all 15 "q, no slot at all" here) they do not help.

**Referee note (e2e_A, received after these runs).** "Two at once for every t ≤ M − 2" is false for arbitrary branches: smallest exception a leaf with a
leg of 3 nodes at t = 1, and 93 of 4,235 pairs at M = 12 miss some t ([`e2e_A`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/e2e_A.md) §5). Nothing here claims it: §3 is for
bare legs of 2 or more nodes, which the referee confirms, and §2 states exact conditions. The exceptions are not characterised here. The referee also
reports a second route past the "no slot" wall (a leaf at v between a branch's root and the gap supplies the missing depth); not tested here.

## 5. Dead ends

* **Zigzag runs with few breaks are rigid.** [`mine.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/mine.cpp) collected every filling with at most 6 runs (a + b ≤ 18) and solved, for each,
  the linear conditions on the run lengths. The solution space never has more than one free size, while (a, b, t) has three. So no finite list of plain
  zigzag formulas can fill a region; the growing number of breaks seen in src/e2e is real.
* **Narrow fronts** ([`front.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/front.cpp)): longest arcs first, every arc within 3 slots of the two ends of the empty part. This finds every case tried
  at a + b = 20 and 50 in linear time, but I found no readable rule in its fillings. Kept as a fast search.
* **Three shells are not enough**: the thin strips left over grow with the size (338 cases at a + b = 100).

## 6. Literature

Putting a piece with a gap under every arc into the gap of another is Classical (Kotzig 1973; Huang, Kotzig and Rosa 1982). I made no new
literature search for the permuted joining lengths; nothing here is claimed as new.

## 7. Commands

```sh
cd src/e2e && mkdir -p out && g++ -O3 -march=native -shared -fPIC -o out/fill.so fill.cpp && cd ../two && mkdir -p out
g++ -O3 -march=native -shared -fPIC -o out/shells.so shells.cpp
g++ -O3 -o out/shell shell.cpp && ./out/shell 48 4          # table of section 3 for one size (all sizes 4..48: tables/shell4_M4_48.txt)
python3 twolegs.py all 4 60; python3 twolegs.py 1000 60    # build and check
python3 dump.py 4 60 > out/d.txt && python3 verify.py out/d.txt
pip install islpy; python3 isl_par.py tables/patterns34.txt 2200   # all sizes, about 10 minutes on 4 cores
g++ -O3 -o out/topo topo.cpp && ./out/topo 41 3 > out/t3_41 && ./out/topo 28 4 > out/t4_28 && python3 check_par.py 41 3 62 && python3 check_par.py 28 4 60
python3 run_e2e.py 100 60; python3 run_e2e.py 100 60 two; python3 run_e2e.py 200 30; python3 run_e2e.py 200 30 two
g++ -O3 -o out/mine mine.cpp && ./out/mine 14 6 2           # dead end 1
cd ../.. && python3 src/figs/two_figs.py
```

Guesses made before each run, and what came out: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/two/expected.md).
