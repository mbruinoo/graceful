# Referee A: the backlog of 23 December 2026

**What was found.** Nothing is false. The equal branches rule carries a condition it does not need: **the root need not stand in the middle of its side.** With that condition gone the rule serves far more
branches, and it is a special case of Koh, Rogers and Tan 1980, **Theorem 3** (not Theorems 2 and 4, which the write-up names). The one-cut criterion was only stated, not argued; the argument is short and is
written out below, so it now holds for all sizes. The other items stand.

| item | verdict |
|---|---|
| 1. Parity rule for repairs, [`src/repair`](../../../src/repair/WRITEUP.md) §2 | **NO GAP FOUND**. The argument gives slightly more (below). One headline needs four words |
| 2. Equal branches, [`src/layout`](../../../src/layout/WRITEUP.md) §1 | Rule as stated: **NO GAP FOUND**. Its "Limits" line (root must be in the middle): **FALSE**, smallest counterexample 7 nodes. Wider rule below. Known: special case of Koh–Rogers–Tan Theorem 3 |
| 3. One-cut criterion, same file §2 | **GAP REPAIRED**: "only if" was observed, not argued. Argument below |
| 4. Shorter proof of the balance identity, [`Balance.lean`](../../../lean/Graceful/Balance.lean) | **NO GAP FOUND**. Five lines below |
| 5a. Lemma 6 and the end lemma, [note](../../../notes/note_root_positions/note.md) §4, [`src/deg3`](../../../src/deg3/WRITEUP.md) §2 | **NO GAP FOUND** (say n of 2 or more) |
| 5b. Proposition 5 and the 19-node argument | **NO GAP FOUND** |
| 5c. Proposition 7, [`question_621.md`](../../../notes/note_root_positions/question_621.md) | **NO GAP FOUND** (one node alone needs its own word) |
| 5d. Corollary 8 | **NO GAP FOUND**, as a statement that depends on the Conjecture |

Own code: [`work_backlog_A/`](work_backlog_A/), no program of the writers run or copied. Guesses first: [`expected.md`](work_backlog_A/expected.md) (one was wrong: the smallest case in item 1 has 3 nodes, not 5).

## 1. Parity rule

Read line by line. The sum of (edges at y) × (number of y) has the parity of n(n − 1)/2 in both labellings; hanging x on p instead of q with the numbers kept adds L(p) − L(q); nodes of odd degree
contribute, modulo 2, just their change, and all changes add up to 0. Correct.

* **The argument gives more.** Modulo 2 it says: *the number of even-degree nodes of T whose number changes from odd to even or back has the parity of L(p) − L(q).* So in an odd move some even-degree node
  must change its **parity**, not only its number: moving it by 2 does not help. In an even move the count is even.
* **Not only leaf moves.** For any two trees S, T on the same nodes the same count has the parity of Σ (deg_T − deg_S)·L.
* **Wording.** "Leaves alone never do it" (item 2 of the opening) fails when p is a leaf of S: path 1 – 0 – 2 with numbers 2, 0, 1; move leaf 1 to node 2; only leaves of S change. §2 and the glossary say this
  correctly. Add "when p is not a leaf" in the opening.
* **Computer** (`parity.py`): all trees on 3 to 7 nodes, all leaf moves, all pairs (L, L′): 9,963,168 pairs, 4,929,336 of them odd; the sharper form broken 0 times.

## 2. Equal branches

**As stated.** The two slot counts and the count of lengths are right.

**The condition x = 2d + 1 is not needed.** It enters only because *every* root is put behind d nodes. An α-labelling can be turned inside out, so a root that can stand behind d nodes can also stand behind
x − 1 − d. Use d in the low branches and x − 1 − d in the high ones, r having y + d nodes before the gap as before:

* high, number i + 1: (y + d + 1) + is + (x − 1 − d) = (i + 1)s;
* low, number i + 1: (y + d + ms) − is − y − d = (m − i)s. The same lengths as before.

(If all roots do stand behind the same d, the condition is forced: my scan of m from 2 to 6 finds no exception.)

**Wider rule.** *Host tree with a gap under all arcs; r has t nodes of its side between itself and the gap. Hang on r m branches of s nodes each, t less than s, in pairs. In each pair both branches have the same
number x of nodes on the root's side, y = s − x on the other, and either both roots can stand on place t of their side, or both on place t − y. If m is odd, the branch left over needs only a graceful labelling with its root on label t.
Then the whole tree is graceful.*

*Argument.* Cut the ms free slots into m windows of s slots. Give window i (from 0, at the bottom) one root, at offset t. Then r is (m − i)s above it: each free length once. The two branches of a pair use the
windows i and m − 1 − i: one has its root's side in the lower window, the other in the upper one. Offsets: root's sides on 0, …, x − 1 (place t) or on y, …, s − 1 (place t − y, seen from the gap end; by turning inside out
the direction does not matter), other sides on the rest. So both windows are filled once. With D = (m − 1 − 2i)s, one branch has lengths D + 1, …, D + s − 1, the other D − 1, …, D − (s − 1); the window left over has
1, …, s − 1. The host has ms + 1 and up. Every length occurs once. ∎

*Smallest counterexample to the "Limits" line, 7 nodes.* r alone on 6 with two paths of 3 nodes hung by their ends: 6‑0, 0‑5, 5‑1 and 6‑3, 3‑2, 2‑4 (t = 0, x = 2, roots on end places). Branches of 1 or 2 nodes always have the root in the middle, so nothing smaller exists. *With a real host, 9 nodes.* Three paths of 3 nodes, the ends of two of them hung on an end of the third: 0‑8, 0‑7, 8‑2, 2‑6, 6‑1, 8‑5, 5‑3, 3‑4. Each branch has x = 2 and its root on an end place, so the write-up's rule does not apply.
*Computer* (`branches.py`): 20,000 random cases to 80 nodes, hosts and branches with random labellings (not only zigzags), 7,630 with unlike pairs; 21,441 pairs with the root off the middle; 0 wrong.

**Against Koh, Rogers, Tan 1980**, as recorded in [`papers_read_5.md`](../../../notes/papers_read_5.md) §1 (I did not see the paper):

| | Koh–Rogers–Tan | the write-up |
|---|---|---|
| Theorem 2 | host H any graceful tree, all pieces of n nodes, all roots on label r, pieces in beau-pairs | does not cover it: here the outer tree has its own size |
| **Theorem 3** | as Theorem 2, but one piece G_m is an α-tree of any size with root label r + p | **covers it**: H = the star with its centre on the top label m, G_m = the outer tree, r = t + 1 |
| Theorem 4 | all roots become *one* node | different: here each root is joined to r by an edge |

Two α-labelled branches with equal x and roots on equal labels are a beau-pair: same label set on the root's side, and every edge points the same way. So the write-up's rule, and the wider one for even m, are **special cases**
of Theorem 3. Theorem 3 is wider still (H need not be a star; beau-pairs need not be α-labelled). Its printed range for r is partly garbled in our notes, so one look at p. 284 of the scan is needed before citing it. The
argument above does not depend on it. Status to use: **Classical** (Theorem 3) if the scan confirms the range.

**What it changes.** The "Limits" line in §1 should go. "As a last step" stays true. For a root with many *equal* branches C the only question left is where r stands: t or t − y in the slot set of C.

## 3. One cut

"If" follows from the shell rule. "Only if" is not in the write-up. Here it is.

*Setting.* A tree T that is not a caterpillar has a layout with one cut when some graceful labelling of T has all edges but one, e, on a staircase Z, a zigzag through all n slots. Z has exactly one edge f of each
length, so e has the length k of the edge f = (i, i + k) that it replaces, and T = Z − f + e.

*Argument.* In Z the next longer edge shares one end with f, and so does the next shorter one.

* **They share different ends, or f is the longest or the shortest edge.** Then Z − f is two zigzags, one inside the other: the shorter edges with their k slots c, …, c + k − 1 (c is i or i + 1), and the longer edges with all other slots.
  (If f is the longest edge the outer piece is one slot; if the shortest, the inner one is.) T is connected, so e joins the two pieces and has length k. If its outer end is c + k + t, its inner end is c + t; if the outer
  end is c − 1 − t, the inner end is c + k − 1 − t. In both cases t nodes of its side lie between the outer end and the gap, and t slots of the inner piece lie before the inner end, counted from one end of it or the other.
  That is the *nested* case, and each such pair of ends gives a layout.
* **They share the same end z of f.** Then the other end w of f touches no other edge, so Z − f is the single node w and a rest with all other slots. e joins w to a node u of the rest at distance k, and u is not z (else e = f).
  So w stands exactly halfway between z and u. That is the *leaf halfway* case, and each such w gives a layout. ∎

*Computer* (`onecut_ref.py`): own list of all trees with one edge off a staircase, made from all staircases, all f and all e, against the criterion with slot sets read off the staircases.

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| trees with c(T) = 1 | 1 | 3 | 10 | 31 | 88 | 244 | 659 | 1,745 | 4,525 |
| nested | 1 | 3 | 10 | 30 | 86 | 238 | 646 | 1,689 | 4,346 |
| only by a leaf halfway | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 11 | 34 |
| neither | 0 | 0 | 0 | 1 | 2 | 6 | 11 | 45 | 145 |
| criterion against the list | 0 wrong | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The numbers to 14 nodes equal the write-up's; 15 is new. So item 3 of its opening can move from "computed" to "argued, one referee".

## 4. Balance identity, the short proof in words

1. Give each node the place p on its side, and let p′ be its place counted from the other end: p + p′ = (size of the side) − 1.
2. The sums p(x) + p(y) over the edges are 0, 1, …, n − 2. Both ends of an edge lie on different sides, so the sums for p′ are n − 2 minus those: again 0, 1, …, n − 2.
3. Adding over the edges counts each node once per edge: Σ deg·p = 0 + 1 + … + (n − 2) = Σ deg·p′.
4. On each side p and p′ both run through all places, so Σ p = Σ p′.
5. Subtract: Σ (deg − 1)(p − p′) = 0, and p − p′ is twice the distance from the middle of the side. ∎

This is what the Lean text does (`sum_deg` for p and for `flip c p`, then `sum_all`, then `hx`). It needs a connected graph, so that all sums occur, and the theorem assumes that. Read only: I did not run `lake build` (no Lean here).
`lines_ref.cpp`: all 602,057 lines on 2 to 14 nodes, broken 0 times (the same count as in footnote 2 of the note).

## 5. The note

* **Lemma 6 = end lemma.** Complete. For s up to k an edge of sum s exists, because k is less than the size of the side. *Trivial edge:* for one node and k = 0 there is no other side; say "n of 2 or more". Computer: every allowed k,
  both sides, all lines to 14 nodes: 1,545,538 tests, 81,674 of them with k of 2 or more; 0 broken.
* **Proposition 5 and the 19-node argument.** Checked step by step: sides 13 and 6; weights; t + 2(p + p′) = 30; for t = 2 both busy nodes at 3 or beyond; Lemma 6 with k = 2; the contradiction. The two texts agree.
  Computer (`branch19.py`, which places the tree node by node): 298, 0, 672, 1,645, 672, 0, 298 lines for t = 0, 2, …, 12, up to symmetry, none for odd t. These are the numbers of footnote 4. The three printed labellings are right: labels 1 to 18 in order, gap, same rooted tree.
* **Proposition 7.** I looked for a hole in each step.
  * An exchange changes the sum by at most 2, so passing 0 means going from 1 to −1 by a pair of degrees (1, 3).
  * (∗) works in both directions, and it also covers an exchanged pair in the *other* class, since a mixed class always has a neighbouring pair of a 2 and an odd degree.
  * Moving a node of degree 2 across (1, 3): +1 then −1, from either side. Afterwards (∗) has its two places outside the pair.
  * Last case (one 1, one 3, the rest 2): b = a + 1, and a + 1 divides 2a only for a = 1. With a of 3 or more the difference x(3) − x(1) takes ±1 and ±2. Fine.
  * *Trivial edge:* "not both even, since there are leaves" does not cover one node alone. The statement holds there.
  * Computer (`prop7.py`): all 783 pairs of degree data with sides to 13 nodes, and all trees with at most 3 edges at a node to 15 nodes (1,132 at 15): 0 disagreements.
* **Corollary 8.** Complete. Degree 2 somewhere: that node's place is in B(v) = D(v). Otherwise n/2 + 1 leaves, at least 5 from 8 nodes on, and at most 4 end places. "N up to 37" is right with data to 36.
  It leans on the Conjecture and on the theorem of Brinkmann et al. for the other direction; only the step between them is argued.

## Other things noticed

* The sentence in the note on "v with a leaf, w with L leaves, x with one leaf" is right: w is joined to the whole side of v, w has to stand on the middle place of its own side, and that leaves v only the two ends. (By hand.)
* The write-up's §4 says the equal branches rule could be used as a last step in `src/e2e`, for a root with many equal branches. With the condition gone this is more promising than it says.
* Literature: one search each for items 1 and 2. For the parity rule: nothing on moving a leaf; not a sign of novelty. The 1980 paper itself was not opened.

## Not checked

* Lean: nothing compiled. The scan of Koh, Rogers, Tan: not opened.
* In `src/repair` and `src/layout`: only the parts named above. Not the 1/n law, the tables of repairs, §3 of the layout, or the falling share in §2.
* The table on 16 to 21 nodes in the note, the Conjecture itself, and the statements of §§1 to 3 other than Proposition 2.
* The wider rule of item 2 and the argument of item 3 are mine, so they need a second reader before **Proved**.

## Commands

```sh
cd tools/meet/referee/work_backlog_A          # python needs networkx
python3 parity.py 7; python3 branches.py 20000                          # 20 s each
python3 onecut_ref.py 13; python3 onecut_ref.py 14 14; python3 onecut_ref.py 15 15   # 5 s, under 2 min each
g++ -O2 -o /tmp/lines_ref lines_ref.cpp && /tmp/lines_ref 14; python3 branch19.py; python3 prop7.py 13 15
```
