# Referee report ring_A: the ring rule, its trees, the depth law (22 Dec 2026)

**Result.** The ring rule holds. For every depth t = 1, …, 8 the turn closes: it gives back the same core, at the same depth, inside a ring, so it can be made
for ever. All 8 certificates and all 16 start towers pass a checker of my own. "Every a from a₀(b) on" follows for b = 2, …, 17, for legs a, b and for legs a, b, 1.
The depth law holds, and slightly more generally than stated. No false step; five sentences need a repair, written out below, and none of the repairs changes the theorem.

Under refereeing: [`src/escape/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/escape/WRITEUP.md) §3, §4, §5.

| # | claim | verdict |
|---|---|---|
| 1 | Lemma 1, the outside is blind; 3-steps and leaves at g > t carry over (§3) | NO GAP FOUND |
| 2 | Lemma 2, the ring; second form with 2t + 2 nodes (§3) | GAP REPAIRED: the old joining bracket must pass over H too; it does (§1 below) |
| 3 | Theorem, one turn gives all sizes (§3) | GAP REPAIRED: say that every line of the turn is a core with first node on t (§1) |
| 4 | The table: core sizes, leaves, 3-steps for t = 1 to 8 (§3) | NO GAP FOUND, all 8 checked |
| 5 | "Not made short": 1.5 steps a leaf at t = 1, one step a leaf at t = 3 (§3) | NO GAP FOUND; both rates need the *second* ring form, which the text does not say (§4) |
| 6 | No turn with 2-steps in the cases listed (§3) | NO GAP FOUND, both ring forms, every core on the way (§4) |
| 7 | Any R with a throat, any w at depth 1 … 8 (§4) | NO GAP FOUND, given that v is on slot 0 in the line of R |
| 8 | "frozen, a leg grows for ever only at depth 0" (§4) | GAP REPAIRED: true with v kept on slot 0, else **fails** at 3 nodes (§2) |
| 9 | Legs a, b and a, b, 1; start sizes; 16 start towers (§4) | NO GAP FOUND |
| 10 | Three long legs, 71 of 72 pairs (§4) | GAP REPAIRED: legs 1, 1 have depth 0, not in the table; one leaf is the turn there (§2) |
| 11 | Depth law (i) | NO GAP FOUND |
| 12 | Depth law (ii) | NO GAP FOUND; the condition "more than t nodes" is automatic (§3) |
| 13 | "Long brackets first never bring a leg back to depth 0", so one must re-number in every turn (§5) | NO GAP FOUND, using 12 and the path law |
| 14 | "Depths rise by one for every two nodes"; "a turn with bounded depth can feed one leg only" (§5) | GAP REPAIRED: only for lines with a throat (§3) |

## 0. What is proved, exactly

Let v be on slot 0 throughout. A *step* is one new leaf with nothing else moved, or a re-numbering of the same tree that moves at most 3 brackets.

1. **Every R.** Let R be a tree with a graceful line, v on slot 0, and a throat. Let w be any node of R (v allowed) with t slots between it and the throat, 1 ≤ t ≤ 8.
   Hang a bare leg of m nodes on w. For every m ≥ |X_t| = 5, 9, 9, 11, 13, 15, 17, 19 (t = 1, …, 8) this tree has a graceful line, and steps lead from
   each m to m + 1, for ever. (t = 0 also works, from m = 1, with leaves alone.)
2. **From the single edge.** For every b = 2, …, 17 and **every** a ≥ a₀(b), steps lead from the single edge to a graceful line of legs a, b, and with one leaf more
   to legs a, b, 1. Here a₀ = 9, 9, 12, 12, 9, 9, 11, 11, 13, 13, 15, 15, 17, 17, 19, 19 for b = 2, …, 17, and t = ⌊b/2⌋.
   "Every a" is a consequence of items 1 to 4 of the table, not of testing: one turn meets each size once, and the next turn starts where it ends.
3. **Not proved:** t ≥ 9, so b ≥ 18 by this route; a < a₀ (not claimed); a joined start for S(a, b, c) with c ≥ 2; any rule uniform in t.

The theorem rests on a finite table checked by computer: 8 turns with 80 leaves and 208 3-steps in all, and 16 start towers. The turn for t = 1 (3 leaves, 5 3-steps) can be read by eye.

**For the Graceful Tree Conjecture.**
* *It gives* an induction step that provably goes where steps with leaves and true pairs provably cannot
  ([README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)): a, 8 for all a ≥ 11 and a, 7, 1 for all a ≥ 9. So the trap belongs to *frozen* steps; at most 3 moved
  brackets undo it for these families. The hypothesis carried is finite and can be read off the line.
* *It does not give* a new graceful tree among paths and spiders with three legs: those are **Classical** (paths: Rosa; trees with at most four leaves: Huang, Kotzig and Rosa).
* *For R + leg the 3-steps are not needed for gracefulness.* Lemma 1 alone puts any graceful path of m nodes with an end on number t into the throat. Such paths exist for
  all m ≥ 8 and every t ≤ m − 1 by a theorem of Flandrin, Fournier and Germa, as quoted in [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) (I saw only a search extract of the quotation, not the paper).
  So the content of the theorem is the *steps*, not the labelings.
* *It needs* a line of R with a throat. Not every tree has one, and for a general tree nothing here supplies it. It handles bare legs only, one at a time, at depth at most 8.
  The conjecture stays open, and no step for bushy branches follows.

## 1. Section 3, line by line

**Core coordinates.** The core has slots 0 … m − 1, w is on t + m, so slots m … m + t − 1 lie between: t of them. Also t ≤ m − 1. Good.

**Lemma 1.** The core uses lengths 1 … m − 1 (m − 1 different lengths inside m slots), the joining bracket m, so the outside has exactly m + 1 … n − 1. Outside brackets have
one end on each side of the core, so each grows by m′ − m. The first node stays on t and w goes to t + m′: length m′. v is outside the core and on slot 0, so it stays.
*3-steps:* the first node is on t before and after, so the joining bracket and the outside stand still. *Leaves:* a leaf in gap g (between g − 1 and g) has the joining bracket over it iff
t < g ≤ t + m; so g > t is exactly what is needed, and also necessary. The core's own brackets keep their rule because the brackets over g are "the k longest inside" plus everything longer. NO GAP FOUND.

**Lemma 2.** Ring slots: 0 … t and M − t + 1 … M; H has the M − 2t = m slots between. Ring lengths: (t − i) to (M − t + 1 + i) is m + 1 + 2i for i = 0 … t − 1, and (M − t + 1 + i) to
(t − 1 − i) is m + 2 + 2i: together m + 1 … m + 2t. H mirrored has its first node on M − t − t = m, length m from slot 0. Counting towards slot 0, the first node of H is on t, slot 0 is on
M − t = m + t. So depth t. The new core has its first node on t and M + 1 = m + 2t + 1 nodes.
*Repair.* For H to be a core **of the whole line** every other bracket must pass over it, also the bracket that joins the big core to w. That one runs from t to t + M + 1, and H lies on
t + 1 … M − t, inside. The outer brackets pass over the whole big core. ∎ The second form (lengths M − 2t + i = m + 1 + i, i = 0 … 2t; H on t + 1 … t + m, hung on M) checks in the same way.

**Theorem.** *Repair.* The hypothesis should read: "a sequence of cores **all of depth t**, each got from the one before by a leaf on the tip at a gap g > t or by a j-step of the core, leads from X to ring + X."
If a 3-step moved the first node off t, the joining bracket would move as well and Lemma 1 would not apply. The certificates satisfy this (checked on every line). With it: Lemma 1 makes the turn in the whole line,
Lemma 2 finds X inside as a core of the whole line at depth t, and induction on the number of turns finishes. In the mirrored turns "close the slot" is mirrored inside the core only; v never moves.

**The table.** Checked by [`ring.py cert`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A/ring.py): core sizes, 2t + 1 leaves and
5, 15, 21, 25, 25, 28, 39, 50 3-steps, as printed. The end of the turn is not compared with a ring formula: the program looks for a core of |X| nodes in the last line by the definition,
reads its coordinates and depth, and finds X and t.

## 2. Section 4

**Any R.** Put X into the throat: every bracket of R passes over it and grows by m, from m + 1 up; w gets t + m in core coordinates. So the start line is graceful with core X at depth t. NO GAP FOUND.
"R has a line" must include v on slot 0, as everywhere in the write-up.

**Depth 0 only, when frozen.** The path law has a second special place, an end slot. *Smallest failure of the sentence as written:* the star on 3 nodes, v on 0, leaves on 1 and 2, throat between 0 and 1. The leaf on 2 has
depth 1, and a frozen leg grows on it for ever, starting with a leaf at the left end. *Repair:* add "with v kept on slot 0". By the path law a leg that grows for ever starts at an end slot or at depth 0. From the last slot the next leaf goes to the left end,
which moves v, unless it goes into the throat, which is depth 0. From slot 0 (v itself) the first leaf goes to the last slot, and we are in the case before.

**Legs a, b.** In the zigzag v, N, 1, N − 1, … v's side holds 1 + ⌊b/2⌋ nodes, so v has depth ⌊b/2⌋, 1 to 8 for b = 2 to 17. A leaf on v on the last slot has the longest length and passes over
everything, so it can go in at any time and never disturbs the turn; for legs a, b, 1 take the tower for a, b and put it in last, or earlier.
Every start tower was checked from the edge upwards ([`ring.py base`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A/ring.py)); each ends with the core
of a line of its turn (line 3 for b = 2, 3; 7 for b = 4, 5; 0 for b = 6, 7; 5 and 4 for b = 8, 9; 0 for the rest), hung on v at depth ⌊b/2⌋. NO GAP FOUND.

**Three long legs.** My own exhaustive walk search ([`throat2.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A/throat2.cpp)): 72 pairs, 71 have
such a line, none for 2, 2. *Repair:* the first lines found have depth 0 for legs 1, 1 and 1 to 8 for the other 70. Depth 0 is not in the table. There the core of one node with
"one leaf, no 3-step" is a turn: X = 0, then 0 1, which is the ring of one node with X inside. So the statement holds for all 71 pairs.

## 3. Section 5, the depth law

**(i)** Every bracket crosses the gap, so its length is the sum of its two distances less 1, and the nodes alternate, so l and h differ by at most 1. Both sums redone, K even and odd: d + d′ = K/2 + 1 and (K + 3)/2. NO GAP FOUND.

**(ii)** Same sum with m′ − 1 added to each of the k − 1 brackets, whose lengths are m′ + 1 … m′ + k − 1: the extra terms cancel. The path starts on the low side, so l = ⌈k/2⌉, d = l − t, d′ = t + 1. NO GAP FOUND. (k = 1 forces t = 0 and fits.)
*The condition m′ > t can be dropped.* A core is a core of the line, so the joining bracket of the big core, which runs up from t, passes over the small one: t lies below it. This puts the first node on the side of number 0 at once.
Conversely m′ > t gives the same. In the listing the two conditions pick out the same 227 cases. If one looks only at the nodes of the big core and ignores its joining bracket, the condition is needed: the path 1 0,
t = 1, has the one-node tail 0 with nothing between it and 1, depth 0.

**"Never back to depth 0."** With the condition gone, this is complete. The tip of a leg is at a special place of the path law only if it is a core of one node at depth 0 (a bracket over the gap beside a leaf passes over the leaf), and by (ii) that
cannot happen inside a core of depth t ≥ 1. So a frozen leg stops after at most 2 nodes, and a turn has 2t + 1 ≥ 3. NO GAP FOUND.

**"One leg only."** *Repair.* (i) speaks of a whole path with a throat. It gives: if such a line of K nodes has both ends at depth at most D, then K ≤ 4D + 2. So with bounded depth, throat lines of bounded size are the only ones on which either end could
take the next leg. It says nothing about lines without a throat, and the lines inside a turn have none in general. The two sentences are a good reason to expect trouble, not an argument against every rule for both legs.

**Listing** ([`depthlaw.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A/depthlaw.cpp), every graceful path to 12 nodes): (i) 322 (line, throat) pairs, 0 wrong; (ii) 227 cores inside cores, 0 wrong.

## 4. The side remarks on short turns

[`turns.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A/turns.cpp) goes through every core on the way, and also looks for cycles that pass through several shapes before they close.

| t | core X | steps | ring | result |
|---|---|---|---|---|
| 1 | 5, 6, 7 nodes | 2-steps | both forms | no turn, no cycle |
| 2 | 9, 10 | 2-steps | both forms | no turn, no cycle |
| 3 | 9 | 2-steps | both forms | no turn, no cycle |
| 1 | 5 or 6 | 3-steps | 2t + 1 nodes | least 5 steps for 3 leaves (1.67 a leaf) |
| 1 | 6 | 3-steps | 2t + 2 nodes | least 6 for 4 leaves: 1.5 a leaf, as claimed |
| 2 | 9 | 3-steps | 2t + 1 | least 8 for 5 leaves (the table has 15) |
| 3 | 9 | 3-steps | 2t + 1 | least 9 for 7 leaves (the table has 21) |
| 3 | 8 | 3-steps | 2t + 2 | least 8 for 8 leaves: one a leaf, as claimed |

These are exact within the frame "one ring, steps inside the core only". They do not exclude 2-steps that move the outside, larger X, or cycles mixing the two ring forms.

## 5. What I ran

All in [`work_ring_A/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_ring_A). Nothing is imported from `src/escape`; only its data files are read. A line is accepted when slots are 0 … n − 1 once each, lengths 1 … n − 1 once each, v is on 0 and the brackets
form a tree. A step is accepted when one new leaf goes in and closing its slot gives the old line exactly, or when the tree with its node names is the same and 1 to 3 lengths change place. After every turn the core is looked for in the line afresh.

| check | range | wrong |
|---|---|---|
| Certificates | t = 1 … 8, every line and step | 0 |
| Start towers | b = 2 … 17, from the single edge | 0 |
| Whole lines, going on from the end of each start tower | b = 2 … 17, legs a, b; and a, b, 1 with the leaf put in at two different times; every size to 400 nodes | 0 |
| The same, longer | legs a, b, 1 for b = 2, 5, 8, 17, every size to 1,200 nodes | 0 |
| Random R with a throat, random w at depth 0 … 8 | 400 trees to 200 nodes, 300 trees to 150; 309,241 steps | 0 |
| Start lines of `starts.txt` (its §6) | b = 2 … 17, each to 300 nodes; depths as printed | 0 |
| The two worked examples of its §2 | all steps | 0 |

*Can the checker fail?* Yes: 1,600 of 1,600 certificates with two slots of one line swapped are rejected, and so are all 56 attempts to use the turn for t at another depth.

```sh
cd tools/meet/referee/work_ring_A; O=$(mktemp -d); for p in turns depthlaw throat2; do g++ -std=c++17 -O2 -o $O/$p $p.cpp; done
python3 ring.py cert; python3 ring.py base; python3 ring.py pics; python3 ring.py mutate; python3 ring.py legs 400; python3 ring.py trees 400 200 1; python3 ring.py trees 300 150 2; python3 ring.py starts 300
for b in 2 5 8 17; do python3 long.py $b 1200; done; $O/depthlaw 12; $O/throat2
for a in "1 5" "1 6" "1 7" "2 9" "2 10" "3 9"; do $O/turns $a 2; $O/turns $a 2 1; done; $O/turns 1 5 3; $O/turns 1 6 3; $O/turns 1 6 3 1; $O/turns 2 9 3; $O/turns 3 9 3; $O/turns 3 8 3 1   # t m j form; the slowest takes 2 to 3 minutes
```

`ring_B.md` was not read.
