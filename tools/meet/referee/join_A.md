# Referee A on "The combined build: legs first, leaves last"

Object: [`src/join/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/WRITEUP.md), 22 Dec 2026. I did not look for or read a report by referee B. My code: [`work_join_A/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_join_A), written from the definitions.

## Verdicts

**The five main arguments hold.** Two needed a repair, both given here in full. One side remark, on which nothing rests, is false as worded, and one line of the worked example has two names swapped.

| | statement | verdict |
|---|---|---|
| 1 | Lemma 1, the legs-first order | **NO GAP FOUND** for deg v ≥ 2 (two words to add) |
| 2 | Lemma 2, what R leaves over | **NO GAP FOUND** |
| 3 | Lemma 3, Theorem 4 and its reading from the shape | **NO GAP FOUND** |
| 4 | Lemma 5, a bare leg last | **GAP REPAIRED**: the gluing is right; the citation does not cover all sizes as the notebook quotes it. §4 has a full argument for the path fact, so no citation is needed |
| 5 | (A) and (B) give v on 0 for every branch node v | **GAP REPAIRED**: (B) must say deg v ≥ 3. Without that it is **FALSE** at 5 nodes |
| 6 | "A tip next to v is never at depth 0, unless a star" (§4); "v's depth is the number of other nodes at even distance" (§5) | **NO GAP FOUND** |
| 7 | "Doubling a leg of 2 in place fails for every k ≥ 2 (argued)" (§6) | **FALSE** as worded, 6 nodes. **GAP REPAIRED** when the leg itself comes off leaving a graceful line |
| 8 | Worked example, step 4 (§1) | **FALSE** as printed: c′ does not come off alone. Swap the names of the two legs |

(A) and (B) themselves remain **Observations**. Nothing here proves the conjecture.

## 1. The order

*Keeps deg v.* Each leaf taken off is not on v, so v keeps its neighbours. *It never stops early.* If T is not a star at v, a node farthest from v is a leaf not on v.

*Tip step.* The first rule did not apply, so every leaf not on v is the only branch of its node. Take off y with node p. Then p is the only new leaf. Let w ≠ v be the node p hangs on. If w had another leaf z, then z sat on a node with another branch (the one to p), and the first rule applied. So w has only the leaf p, and no other node changed.

*Inner step.* p keeps a branch, so p is not a leaf of T′. That is exactly R's condition.

Two words to add:

* "take off any tip" must read "any tip **not on v**". A leaf on v is a leg of one node, and taking it lowers deg v.
* "No node but v has two leaves" counts leaves away from v. If deg v = 1, v is a leaf too, and the path v, u, w, y gives u the two leaves v and w. This does not matter where the lemma is used (deg v ≥ 3).

*Tried to break it:* every choice the rule allows, on every rooted tree with 4 to 14 nodes, every degree of v; then 1,200 random trees of 30 to 200 nodes, one random order each, all the way down (80,343 tip steps, 49,522 inner steps). 0 violations.

## 2. What R leaves over

Let y be a leaf on the branch node u, and v ≠ u another branch node. Taking y off leaves u with at least 2 neighbours, so u is not a leaf of T′; v keeps its degree. R gives a line of T′ ready at u with v on 0, and putting y in gives T. The gap left of slot 0 would move v; the counting program [`rows.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/rows.cpp) leaves it out, and my own count also demands v on 0 in T.

*What is left:* at most one branch node (paths, spiders), or no leaf on any branch node (all legs of 2 or more). That list is complete. The two kinds overlap: the table counts spiders too, for example 18 of the 48 trees at 14 nodes.

*"To have every branch node on slot 0 one needs R and the legs-only (T, v)"* is right by the same step.

## 3. Hanging in the throat

*Lemma 3.* H has h nodes. Its brackets, all over the throat, get lengths |B| + 1 to |B| + h − 1. B keeps 1 to |B| − 1. Between q and b lie t nodes of H and |B| − 1 − t of B, so q – b has length |B|. v stays on 0 because the throat is right of it. A throat is left exactly when b lies beyond B's own throat, seen from q.

*Theorem 4.* y at the edge of B facing q, the ℓ leaves and x on the other ℓ + 1 slots: a star, graceful, with its throat beside y. x can have 0 to ℓ slots behind it and is always beyond that throat. So the step works when depth(q) ≤ ℓ, and it leaves a throat, so it repeats. A leaf on v goes at the far end; no depth changes. The start "v alone" is allowed: its throat is the place right of v.

*Read from the shape.* v and all earlier y's lie on v's side, so each new y does too, and each sinks by exactly 1 per later branch. So the depth of the parent is the number of nodes of S strictly between the parent and w. Correct.

*Tried to break it:*

* every line H with a throat and every graceful line B with at most 9 nodes together, every q, every b: 17,739 joins. The result is graceful exactly when the depths match (3,210), and keeps a throat exactly when b is beyond B's throat;
* 9,000 random trees grown by Theorem 4 with free choice of q (126,939 branches, most trees 30 to 200 nodes, largest 430 with the last leg): 0 wrong;
* 3,000 random shapes S for the shape rule: 0 wrong.

*Status slip:* §6 lists trees with [README §36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) arms as "argued". That theorem is computer-assisted, as §4 of the write-up says correctly. I did not referee Theorem A of [`src/leg3`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/WRITEUP.md), listed in the same sentence; it is marked unrefereed there.

## 4. A bare leg last

*The gluing* is Lemma 3 with a path as B. The first node b must have t slots behind it, and slots run from 0 to m − 1, so m ≥ t + 1 is exactly what is needed. No throat is needed in the leg.

*The classical fact used:* **for every m and every slot s from 0 to m − 1, the path on m nodes has a graceful line with an END on slot s.**

*Is it cited correctly?* Not fully. The write-up names "Cattell 2007, seen through others".

* I opened [Superdock's thesis](https://arxiv.org/abs/1403.1564). It quotes Cattell only for lines **with a throat** (Theorem 2.8), and there a case is missing: an end of a path on 4k + 1 nodes cannot be on slot k of its side. The first missing leg not covered by the write-up's exact check (m ≤ 13) is 17 nodes at depth 4. My exact run shows the same misses at 5, 9 and 13 nodes, and none when no throat is asked.
* The result that covers it in the same thesis is **Theorem 2.4, Flandrin, Fournier and Germa**: 8 or more edges, every node, every label. Together with the exact check for m ≤ 13 this covers every m.
* The notebook's reading notes ([`papers_read_2.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_2.md)) also record a Theorem 3 of Cattell without a throat, which covers all ends. I have not opened Cattell's paper or that of Flandrin, Fournier and Germa.

**Repair: the fact, argued in full.** The *zigzag* on M nodes is 0, M − 1, 1, M − 2, … It has a throat. One end is on slot 0. The other, the *inner* end, is beside the throat.

*Step 1. For even h and 0 ≤ j ≤ h/2 − 1 there is a line with a throat and an end on slot j.* By induction on h. Each case joins two pieces by Lemma 3; q is an end of H, b an end of B, and b is beyond B's throat.

| case | H, with q at the depth shown | B, with b having as many slots behind it | the free end that is wanted |
|---|---|---|---|
| h ≥ 4j + 4 | zigzag on 2j + 2, q on slot 0, depth j | Step 1 for (h − 2j − 2, j) | inner end of H: j slots beyond it, so mirror |
| h = 4j + 2 | zigzag on 2j + 1, q on slot 0, depth j | zigzag on 2j + 1, b its inner end (j slots on both sides) | other end of B: only the j right-hand slots of H are beyond it, so mirror |
| 2j + 2 ≤ h ≤ 4j | Step 1 for (2j, j − 1 − c), depth c, where c = (h − 2j − 2)/2 ≤ j − 1 | zigzag on 2c + 2, b its inner end | other end of B, facing q: H has j slots before it, so slot j |

In the first case h − 2j − 2 ≥ 2j + 2, so the smaller case exists. The three cases cover every even h ≥ 2j + 2.

*Step 2. Every m, every slot s.* By mirroring take s ≤ (m − 1)/2. For s = 0 use the zigzag. For s ≥ 1, by induction on m:

* **2s + 1 ≤ m ≤ 4s.** H is Step 1 for (2s, s − 1 − c), so q has depth c = ⌊(m − 2s − 1)/2⌋ ≤ s − 1. B is the zigzag on m − 2s nodes, b its inner end, c slots behind it. The free end of B faces q, so it is on slot s.
* **m ≥ 4s + 1.** H is the zigzag on 2s + 1 nodes, q on slot 0 at depth s. Its inner end is on slot s and stays there. B is Step 2 for m − 2s − 1 ≥ 2s ≥ s + 1 nodes, with b having s slots behind it. ∎

*Checked:* every m to 160 and every slot (12,880 lines), 900 random m to 1,500, 0 wrong ([`big.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_join_A/big.py)). A bare leg went in last on each of the 9,000 trees of §3, on a random node, with 0 to 30 nodes more than the least allowed: 0 wrong. The fact is **Classical**; I claim no novelty for the argument.

## 5. (A) and (B) give every branch node

Let v be a branch node. If T is a star at v, put v on 0. If some leaf not on v sits on a node with another branch, take it off; R gives a ready line of T′ and so a line of T. If not, (T, v) is legs-only and (B) gives the line. No smaller case is used, so this is one step and not an induction.

*Repair to the wording.* (B) says "every legs-only (T, v) that is not a star". It must say **deg v ≥ 3**. At degree 2 it is **false** for the path on 5 nodes with v in the middle, `((())(()))`. At degree 1 it is **false** for `(((())(())))`, 6 nodes. Those are the smallest. The conclusion only speaks of branch nodes, so nothing is lost.

*Remark.* For this conclusion (B) asks more than is needed: any graceful line with v on 0 would do. The tip that comes off alone matters only for an inductive proof of (B).

*Tried to break it:* every (T, v) with deg v ≥ 3 and 5 to 14 nodes (9,301 trees at 14). Every step the order allows has a line. R has 0 failures there. At degree 2 the only failure of (B) is the 5-node path; at degree 1 there are 9.

## 6. The two false lines

**Doubling a leg of 2.** Smallest counterexample, 6 nodes: brackets 0-5 0-4 1-4 3-5 1-2, the leg q – p – y on slots 4, 1, 2. Put two copies of p and of y as neighbours:

```
 slots    0   1   2   3   4   5   6   7
          .   p1  p2  y2  y1  .   q   .
 brackets 0-7 0-6 1-6 2-6 1-4 2-3 5-7          lengths 7 6 5 4 3 1 2
```

It is graceful. With q = v on slot 0 and degree 3 it happens at 7 nodes: 0-6 0-5 1-5 0-3 4-6 1-2, leg 0 – 6 – 4. Four copies can work too (7 nodes). The write-up assumes that the new inner brackets must fill a block of neighbouring lengths; they need not.

**What is true (repair).** *Let L be graceful and L without p and y, slots closed, graceful too. Then k ≥ 2 copies in place, matched in any way, are never graceful.*

*Why.* Compare total lengths. Let L without the leg have m nodes, let S count how often p or y lies under one of its brackets, and let D and δ be the lengths of q – p and p – y. From L: S + D + δ = 2m + 1. In the new line the old brackets grow by kS in all. The k inner brackets sum to k(δ + k − 1), however they are matched. The k brackets at q sum to k(D + (k − 1)/2 + ε(k − 1)), where ε is 1 if y lies between q and p and 0 if not. The new line needs kS plus these two sums to be 2km + 2k² − k. Inserting the first equation leaves 3/2 + ε = 2, which is impossible. ∎

Checked on every graceful line with at most 10 nodes: 6,040 such legs, k = 2 and 3 (and k = 4 to 8 nodes), none graceful. Without the condition, k = 2 gives 1,446 graceful results.

**Step 4 of the example.** The printed line is graceful, but c′ on slot 3 has length 1, and the brackets 4-7 and 0-2 are longer and do not pass over it. Taking c′ off leaves the length 3 twice. b′ on slot 4 does come off alone. The legs are alike, so swap the names: `v0 a6 h1 l5 c7 c'4 b2 b'3`, new bracket 4-7, length 3. Steps 1, 2, 3 and 5 and the other two examples are right.

## 7. Numbers

**Agree, my own code, all lines from scratch:** number of tip cases (203, 579, 1,648, 4,708, 13,461) and failures (1, 1, 1, 2, 1) at 9 to 13 nodes, and 1 at 8; least counts 2, 2, 5, 6, 15, 21 at 9 to 14 nodes; inner steps down to 1; "tips last" fails first at 9 nodes; 75, 80, 84, 89 % with a throat line at 10 to 13 nodes and the smallest without; trees with all legs of 2 or more at 9 to 14 nodes.

**Agree, re-run with the worker's programs:** `tips.py` 9 to 13; `orders.py` 12 and 14; `frozen` to 11 (fails at 11, two trees); `prof.py` 13; `lam.py` and `last.py` to 14; `brooms.py`; `hang3.py`; `legsonly.py` at 17 (5,460 cases, all found).

**A sample of building steps**, lines found by the worker's finders and checked by [`check_lines.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_join_A/check_lines.py): 2,830 steps towards random trees and trees with three big nodes, final sizes to 90. All have a ready line. This includes trees with three big nodes at 61 to 90 nodes, a range the write-up does not list; there 217 steps were open in the first short run and all were settled by longer runs and the CP finder.

**Not re-run:** anything at 15 or 16 nodes (tips, orders, the 88 and 159); `frozen` at 12; legs-only trees at 18 to 23; the detour table; the hub families with A to 40; the 1,570 distant tips; the full 14,663 and 8,540 steps, including the far-leaves-last order; 8,715 of 11,922; `depth0.py`, `skel.py`; the scratch store.

## 8. Commands

```sh
cd tools/meet/referee/work_join_A; D=/tmp/join_A; mkdir -p $D; g++ -O3 -march=native -o $D/lines lines.cpp
for n in 3 4 5 6 7 8 9 10 11 12 13 14; do $D/lines $n > $D/t$n; done        # 13: 35 s, 14: 5.5 min
python3 small.py $D 14        # items 1, 2, 5
python3 glue_all.py 9         # item 3, item 6 (and doubling)
python3 big.py 1              # items 1, 3, 4 on large trees; seeds 1, 2, 3
python3 path_alpha.py 13; python3 double.py 10; python3 small_facts.py
python3 check_lines.py < FINDER_OUTPUT
```
