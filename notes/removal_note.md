# Removing a leaf from a graceful tree: the removal rule, the diamond lemma and unique cores

## 1. What is shown

A leaf can be deleted from a gracefully labelled tree, keeping the labelling graceful after closing up the gap, exactly when every edge longer than the leaf's own edge passes over the leaf and no shorter edge does (Lemma LR). Deleting leaves this way is **confluent**: two leaves that can come off never block each other, and the two orders give the same labelling (the diamond lemma). So every graceful labelling has a **unique core**, the labelling left when no more leaves can come off, whatever order is used. A labelling can be built from a single edge by adding one leaf at a time, staying graceful at every step, if and only if its core is that single edge. This matters because "add a leaf" is the natural induction step for the Graceful Tree Conjecture, and the core says exactly which labellings that step can reach and which it cannot. The note also gives a drawable sufficient condition (the jump rule) for moving one edge so that a stuck labelling can shed a leaf again, and the evidence on how far this goes.

## 2. The picture

A tree with *m* edges has *n = m + 1* vertices. A *graceful labelling* gives the vertices the distinct labels 0, 1, …, m so that the *lengths* |a − b| of the edges ab are 1, 2, …, m, each once. Put the labels as points on a line and draw each edge as a *bracket* (an arc) from its smaller to its larger label. A graceful labelling is then a set of brackets, exactly one of each length 1, …, m, forming a tree. A bracket [a, b] *passes over* a point v when a < v < b (strictly).

Below, each bracket is drawn on its own row, longest at the top; the number on the left is its length. Under the labels, each leaf is marked **R** if it can be removed, or **x*k*** if *k* brackets are on the wrong side of it (defined in §3).

Example: the spider with three legs of length 2, with centre labelled 0 (edges 0–1, 1–4, 0–5, 5–3, 0–6, 6–2):

```
  6  [-----------------------]          edge 0-6
  5  [-------------------]              edge 0-5
  4          [---------------]          edge 2-6
  3      [-----------]                  edge 1-4
  2              [-------]              edge 3-5
  1  [---]                              edge 0-1
     0   1   2   3   4   5   6
leaf         x1  R   x1
```

* **Leaf 3** (bracket [3,5], length 2) is removable. The brackets of lengths 3, 4, 5, 6 all pass over 3; the bracket of length 1 does not.
* **Leaf 4** (bracket [1,4], length 3) is not removable. The longer brackets 4, 5, 6 pass over it, but so does the shorter bracket [3,5]. Deleting 4 and closing the gap would shrink [3,5] to length 1, clashing with [0,1], and length 2 would be missing.
* **Leaf 2** is not removable either (the shorter bracket [1,4] passes over it).

*Removing* a leaf v means deleting v and its bracket and closing the gap: every label above v drops by one. Removing leaf 3 above gives a graceful labelling of the spider with legs 2, 2, 1:

```
  5  [-------------------]              (was 0-6)
  4  [---------------]                  (was 0-5)
  3          [-----------]              (was 2-6)
  2      [-------]                      (was 1-4)
  1  [---]                              (was 0-1)
     0   1   2   3   4   5
leaf         x1  R   x1
```

## 3. The removal rule, the diamond lemma and the core

Fix a graceful labelling *P* of a tree with *m* edges. For a leaf v, write r for the length of its bracket. A leaf has exactly one bracket, so v is the endpoint of no other bracket. Write *P − v* for the result of removing v.

**Fact 0 (closing the gap).** Removing v leaves the length of a surviving bracket unchanged if the bracket does not pass over v, and shortens it by exactly one if it does. The surviving labels keep their left-to-right order.
*Why.* Take a surviving bracket [a, b]; neither end is v. If b < v, nothing moves. If a > v, both ends drop by one. If a < v < b, only b drops. Every label above v drops by one, so the order is kept. ∎

The tree minus a leaf is still a tree, and its labels are 0, …, m − 1. So *P − v* is graceful exactly when its m − 1 lengths are 1, …, m − 1.

**Lemma LR (removal rule; Proved).** The labelling *P − v* is graceful if and only if the brackets passing over v are exactly the brackets longer than r. We then call v *removable*.

*Proof.* Let S be the set of lengths of the other brackets that pass over v, and K the set of lengths of the other brackets that do not. Together, S and K are {1, …, m} without r. By Fact 0, the lengths in *P − v* are the members of K, together with s − 1 for each s in S.

*If.* Suppose S = {r+1, …, m}. Then K = {1, …, r−1}, and the shortened lengths are {r, …, m−1}. Together these are 1, …, m − 1, each once.

*Only if.* Suppose the m − 1 new lengths are 1, …, m − 1, each once.
1. *No length below r passes over v.* Suppose one does, and let j be the smallest such length. A bracket of length 1 joins neighbouring labels and passes over nothing, so j ≥ 2. Then j − 1 is not r (it is below r) and is not in S (j is the smallest member of S below r), so j − 1 is in K. Then the bracket of length j − 1 in K and the shortened bracket of length j both have length j − 1 in *P − v*. That is a clash.
2. *Length m passes over v, unless r = m.* If m were in K it would keep length m, which is too long for *P − v*.
3. *Every length between r and m passes over v.* Suppose not, and let L be the largest length with r < L < m that is in K. Then L + 1 is in S: either L + 1 = m, which is in S by step 2, or L + 1 lies strictly between r and m and is not in K, because L is the largest such. The bracket of length L + 1 shortens to L, clashing with the bracket of length L in K.

By steps 1 to 3, S = {r+1, …, m}. ∎

*Reading.* A leaf can come off exactly when it sits under all the longer brackets and beside all the shorter ones. No bracket passes over an end of the line, so a leaf labelled 0 or m is removable exactly when its bracket is the longest, [0, m]. Read backwards, Lemma LR describes *adding a leaf*: open a gap at some point, so that the brackets over it each lengthen by one, and give the new leaf the one length left free.

The *defect* of a leaf v counts the brackets on the wrong side of v: those longer than r that do not pass over v, plus those shorter than r that do. By Lemma LR, v is removable exactly when its defect is 0.

**Diamond lemma (Proved).** Let *P* have m ≥ 2 edges, and let u ≠ v be removable leaves of *P*. Then:

* (a) u is a removable leaf of *P − v*;
* (b) removing v and then u gives exactly the same labelling as removing u and then v.

*Proof.* Write r_u and r_v for the lengths of the brackets of u and v.

*Step 1: u is still a leaf with its own bracket, and r_u ≠ r_v.* **[uses m ≥ 2]** Suppose u and v were adjacent. Both are leaves, so the edge uv would be a whole component of the tree. The tree would then be that one edge, and m = 1. So for m ≥ 2, u and v are not adjacent. The bracket of u is therefore not the bracket of v; it survives the removal of v, and u keeps degree 1. Different brackets have different lengths, so r_u ≠ r_v.

*Step 2: what removing v does.* **[uses v removable]**
* By Fact 0, a surviving bracket passes over u in *P − v* exactly when it did in *P*, since the order of the surviving labels is kept.
* By Fact 0 and Lemma LR at v, the brackets that shrink by one are exactly those longer than r_v; all others keep their length.
* By Lemma LR at v, *P − v* is graceful, so its lengths are all different.

*Step 3: check Lemma LR for u in P − v.* **[uses u removable, through Lemma LR at u in P]**

*Case r_u > r_v.*
* u's bracket is longer than r_v, so by Lemma LR at v it passes over v and shrinks: its new length is r_u − 1.
* A bracket that passes over u is longer than r_u in *P*, hence longer than r_v. It shrinks by one and stays longer than r_u − 1. It still passes over u.
* Any other surviving bracket does not pass over u, so it was shorter than r_u in *P*. Its new length is at most r_u − 1. That new length cannot equal r_u − 1, which is u's new length, because the lengths in *P − v* are all different **[uses gracefulness of P − v]**. So it is shorter than u's new bracket.

*Case r_u < r_v.*
* u's bracket is shorter than r_v, so by Lemma LR at v it does not pass over v. It keeps length r_u.
* v's own bracket is longer than r_u, so by Lemma LR at u it passed over u. It is deleted.
* Another bracket that passes over u is longer than r_u in *P*. If it keeps its length, it stays longer than r_u. If it shrinks, it was longer than r_v, so its new length is at least r_v, which is greater than r_u.
* Any other surviving bracket is shorter than r_u, hence shorter than r_v. It keeps its length, and it does not pass over u.

In both cases the brackets over u in *P − v* are exactly those longer than u's bracket. By Lemma LR, u is removable in *P − v*. This proves (a).

*Step 4: the two orders agree.* Either order deletes the same two vertices u and v and the same two brackets, and keeps every other edge. Each removal renumbers the surviving labels in order. So after both removals the remaining vertices carry the labels 0, …, m − 2 in their original left-to-right order. That numbering is the same for both orders, so the two labellings are identical, not just isomorphic. This proves (b). ∎

**Removal sequences.** A removal step is allowed only while the labelling has at least two edges: by Lemma LR, both ends of a single bracket would count as removable, but we stop there. A labelling is *stuck* if it has one edge or has no removable leaf. A *maximal removal sequence* removes removable leaves one after another until it reaches a stuck labelling.

**Core theorem (Proved).**
1. All maximal removal sequences from *P* end at the same labelling. Call it the *core* of *P*.
2. The stuck labellings are exactly the cores.
3. *P* can be built from the single bracket [0, 1] by adding leaves one at a time, graceful at every step, if and only if its core is the single bracket.

*Proof.*

*Part 1*, by induction on m. If *P* is stuck, which includes m = 1, the only maximal sequence is the empty one. Otherwise take two maximal sequences, beginning by removing u and by removing v.
* If u = v, both continue as maximal sequences of *P − u*. By induction they end at the same labelling.
* If u ≠ v and m = 2, both *P − u* and *P − v* have one edge. They are stuck and equal to [0, 1], the only graceful labelling with one edge.
* If u ≠ v and m ≥ 3, let Q be the labelling given by the diamond lemma, (P − v) − u = (P − u) − v. Fix any maximal sequence σ from Q. Removing u and then following σ is a maximal sequence from *P − v*. By the induction hypothesis every maximal sequence from *P − v* ends where σ ends. In the same way, every maximal sequence from *P − u* ends where σ ends. So the two sequences we started with end at the same labelling.

Every step lowers m by one, so all sequences are finite. (This is the usual argument from rewriting theory known as Newman's lemma, in its simplest form.)

*Part 2.* A core is stuck because the sequence that produced it is maximal. A stuck labelling has only the empty sequence, so it is its own core.

*Part 3.* Adding a leaf is removing a removable leaf read backwards. So *P* can be built from [0, 1] exactly when some removal sequence leads from *P* to [0, 1]. Any such sequence is maximal, because [0, 1] is stuck. By Part 1 this happens exactly when the core of *P* is [0, 1]. ∎

*Remark (same survivors).* If the core has at least two edges, even the set of original vertices that survive does not depend on the order. Run the same induction, using Step 4 of the diamond lemma, which deletes the same two vertices in both orders. The case m = 2 never arises, because there the core is a single edge. With a single-edge core this can fail: in the path labelled 0–2–1, either leaf can be the one that comes off. (Also checked on every graceful tree labelling with n ≤ 8 vertices, with no exception.)

**Jump rule (Proved; a sufficient condition).** A *jump* moves one bracket along the line to another position, keeping its length. Let v be a leaf of defect 1, with bracket length r. Let its one offending bracket B = [a, a+d] have length d (so d ≠ r). Removing the edge B cuts the tree into two parts; colour them red and blue. Suppose there are labels a′ and a′ + d, one red and one blue, neither equal to v, such that:
* if d > r, they lie on either side of v (a′ < v < a′ + d);
* if d < r, they do not.

Move B to [a′, a′ + d]. The result is a graceful labelling of a tree in which v is a removable leaf.

*Proof.*
* *Lengths:* only B moved, and it kept length d, so the lengths are still 1, …, m, each once.
* *Tree:* the red part and the blue part are trees that together contain every vertex, and the new edge joins a red vertex to a blue one. So the result is a spanning tree.
* *v is still a leaf:* B was not v's bracket, because its length d differs from r. So v was not an end of B, and by assumption v is not an end of the moved bracket either. The degree of v is unchanged.
* *Defect 0:* every bracket other than B kept its position, and with it its side of v. B was the only one on the wrong side, and now it is on the right side.

By Lemma LR, v is removable. ∎

*Picture.* The offending bracket may land on any red–blue pair of points at distance d; the rule asks for such a pair on the correct side of v. In the first example of §2, leaf 4 has defect 1 because of [3,5] (d = 2 < r = 3). Cutting 3–5 leaves vertex 3 on its own, and the pair [1,3] does not pass over 4. Moving the bracket there hangs 3 from 1, and leaf 4 becomes removable. The rule does not apply to leaf 2: its offender [1,4] cuts off vertex 4 alone, and the only pair at distance 3 containing 4 is [1,4] itself. Jumps usually change the tree. The only jump of a leaf's own bracket turns it over about the leaf (the *leaf swing*: a leaf l hanging from u can move to hang from 2l − u, when that label exists).

*Refereeing.* Each of the four proofs in this section was checked by two independent referees, each with their own code, on every graceful tree labelling with at most 9 vertices; no gap or counterexample was found (Lemma LR: referees BC and BD, `src/attack2/explore/moves/REMOVAL.md`; the rest: referees BF and BG, `src/attack2/explore/referee_jump_BF/`, `referee_jump_BG/`, on `moves/JUMP.md` §1–4).

## 4. A worked example: one core, two orders

Take the tree on 9 vertices made of the path 5–1–2–7–0–6, with leaves 3 and 4 hanging from 6 and leaf 8 hanging from 0. These labels form a graceful labelling:

```
  8  [-------------------------------]       0-8
  7  [---------------------------]           0-7
  6  [-----------------------]               0-6
  5          [-------------------]           2-7
  4      [---------------]                   1-5
  3              [-----------]               3-6
  2                  [-------]               4-6
  1      [---]                               1-2
     0   1   2   3   4   5   6   7   8
leaf             R   R   x2          R
```

Leaves 3, 4 and 8 are removable. Leaf 5 (bracket [1,5], length 4) has defect 2: the shorter brackets [3,6] and [4,6] pass over it. Vertices are named by their original labels; "label now" is the label after the earlier steps have closed their gaps.

**Order A** (3, 4, 5, 8):

| step | remove | label now | length | brackets afterwards (current labels) |
|---|---|---|---|---|
| 1 | 3 | 3 | 3 | [0,5] [0,6] [0,7] [1,2] [1,4] [2,6] [3,5] |
| 2 | 4 | 3 | 2 | [0,4] [0,5] [0,6] [1,2] [1,3] [2,5] |
| 3 | 5 | 3 | 2 | [0,3] [0,4] [0,5] [1,2] [2,4] |
| 4 | 8 | 5 | 5 | [0,3] [0,4] [1,2] [2,4] |

**Order B** (8, 4, 3, 5):

| step | remove | label now | length | brackets afterwards (current labels) |
|---|---|---|---|---|
| 1 | 8 | 8 | 8 | [0,6] [0,7] [1,2] [1,5] [2,7] [3,6] [4,6] |
| 2 | 4 | 4 | 2 | [0,5] [0,6] [1,2] [1,4] [2,6] [3,5] |
| 3 | 3 | 3 | 2 | [0,4] [0,5] [1,2] [1,3] [2,5] |
| 4 | 5 | 3 | 2 | [0,3] [0,4] [1,2] [2,4] |

Leaf 5 is not removable at the start. Its defect falls from 2 to 1 to 0 as 3 and 4 come off, so it can go only third or fourth. The diamond lemma says removals never block each other, but they can unblock other leaves. All 8 maximal orders end at the same core: original vertices 0, 1, 2, 6, 7, now labelled 0 to 4.

```
  4  [---------------]          (was 0-7)
  3  [-----------]              (was 0-6)
  2          [-------]          (was 2-7)
  1      [---]                  (was 1-2)
     0   1   2   3   4
was  0   1   2   6   7
leaf     x1      x1
```

The core is the path 6–0–7–2–1, labelled 3, 0, 4, 2, 1. It is stuck:
* the leaf at 1 has length 1, but the longer bracket [2,4] does not pass over it;
* the leaf at 3 has length 3, but the shorter bracket [2,4] passes over it.

So this labelling of the 9-vertex tree cannot be built from one edge by adding leaves, although other labellings of the same tree can. Checked with the notebook's code:

```
cd src/attack2/explore/moves
python3 -c "from core import core; E=[(0,6),(0,7),(0,8),(1,2),(1,5),(2,7),(3,6),(4,6)]; print(core(E,min)); print(core(E,max))"
# both print ((0, 3), (0, 4), (1, 2), (2, 4))
```

The two calls remove the smallest and the largest removable label at each step. A separate enumeration of all 8 orders, using `core.py`'s `defect` and `remove`, gives the same core every time.

## 5. Evidence

All counts are exhaustive over every graceful labelling of every tree on n vertices (*placements* below). They come from `src/attack2/explore/moves/core.out`, `jumprule.out`, `jumpdepth.out`, `src/attack2/explore/unitstep/` and `src/attack2/explore/route/route.out`.

| n (vertices) | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| placements | 12 | 40 | 164 | 752 | 4020 |
| stuck placements (their own core) | 2 | 4 | 30 | 166 | 1110 |
| stuck, with a leaf of defect 1 | 2 | 4 | 30 | 156 | 1022 |
| stuck, freed by the jump rule | 2 | 2 | 20 | 106 | 802 |
| stuck, freed by some single jump | 2 | 4 | 26 | 158 | 1026 |
| stuck, needing two jumps | 0 | 0 | 4 | 8 | 84 |

| n (vertices) | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| trees | 47 | 106 | 235 | 551 | 1301 | 3159 |
| buildable placements (core = one edge) | 694 | 2148 | 6826 | 21580 | 69270 | 221404 |
| trees with no buildable placement | 0 | 0 | 0 | 4 | 11 | 37 |
| trees whose least total jumps is 1 (all others: 0) | 0 | 0 | 0 | 4 | 11 | not run |

* **Observation (n ≤ 11).** Every tree on at most 11 vertices has a labelling that can be built from one edge by adding leaves. This first fails at 12 vertices, for 4 trees, one of them the spider with legs 5, 3, 3.
* **Observation (n ≤ 14).** Every tree on at most 14 vertices has a labelling with a removable leaf.
* **Observation (n ≤ 13).** Here *total jumps* of a labelling is the least number of single-bracket jumps used in any way of building it from one edge. Each step either adds a leaf or makes a jump, passing through tree labellings of any shape and any size. For every tree on at most 13 vertices, the least total jumps over its labellings is 0 or 1. The cost of the hardest single labelling does grow: its largest value is 4, 5, 6, 6, 8 at n = 9 … 13.
* **Observation (n ≤ 9).** Every stuck placement can be given a removable leaf by at most two jumps.
* **Conjecture J (bounded jumps).** There is a constant c such that every graceful labelling of a tree can be given a removable leaf by at most c bracket jumps. Evidence: c = 2 suffices for n ≤ 9. Jumps usually change the tree, so this concerns the network of all graceful tree labellings, not one fixed tree.

## 6. Relation to the literature

Only the two end cases of the removal rule were found in print, where they are folklore: a leaf at the vertex labelled 0 taking the top label, and the shift-by-one "extreme sprout" (Edwards–Howard 2006; Jampachon et al. 2014, Lemma 2.2). Both are the leaf on the longest bracket at an end of the line. The general rule (Lemma LR), the diamond lemma and unique cores were not found in the literature after the searches listed in `src/attack2/explore/lit4/REPORT.md`. Neither were a graph of single equal-length exchanges or Conjecture J. A jump is an equal-length edge exchange. The leaf swing is the one-leaf case of the Hrnčiar–Haviar transfer (Discrete Math. 233 (2001) 133–150; restated as Lemma 2.44 in Superdock, arXiv:1403.1564).
