# Referee B on closed builds: §2 and §5 stand, the two-ended rule TE fails at 36 nodes

Report on [`src/closed/WRITEUP.md`](../../../src/closed/WRITEUP.md), 22 Dec 2026. All code here is my own ([`work_closed_B/`](work_closed_B/)); nothing from `src/closed` was run or copied, and referee A's report was not read.

| claim | verdict |
|---|---|
| §2 Lemma 1 (take the hole out) | **NO GAP FOUND** |
| §2 eight steps, Lemma 2 (only x and y) | **NO GAP FOUND** |
| §2 last node comes off alone iff every step was on x or y; then all come off in reverse | **NO GAP FOUND** (the write-up only points at T1; written out below) |
| §2 "the same as chains of sorted-gap inserts beside the last node" | **NO GAP FOUND** |
| §2 the machine with two stacks | **NO GAP FOUND** |
| §5 Theorem (class built with no search) | **NO GAP FOUND**; statement and proof match |
| §5 closing remark "only a leaf, or an even node served on the way, may be passed" | **FALSE** as worded, not used in the proof |
| §5 novelty | the simplest case is **Classical**; see below |
| §4 TE | **FALSE**: S(1,3,31), 36 nodes, from its centre |

## 1. TE fails

**Fails.** The spider with legs 1, 3 and 31 (36 nodes) has no two-ended build from its centre. The centre is its only node of degree 3 or more, so three forms fall together: "every node of degree ≥ 3", "every node of largest degree", and "some node of degree ≥ 3".

```
        o                         leg 1
        |
 o-o-o-(v)-o-o-o- ... -o-o        legs 3 and 31.   v on 0: no TE build
```

*How sure.* Two programs exhaust the space and agree.
* [`te.cpp`](work_closed_B/te.cpp): 4,211 dead states. It keeps the unused labels, the shortest length left, and for each open node its label and what still hangs there. Dead states are stored as 128-bit hashes.
* [`second.py`](work_closed_B/second.py): 6,815 states, level by level, exact sets, no hashing by hand, no pruning, no reordering. 34 of the 35 brackets can be placed, never the last.

The space is this small because a long bare leg leaves almost no choice. That is why an exact NO is cheap for thin trees even at 60 nodes.

**It is a family, not an accident.** Every S(a,b,c) from its centre, 4 to 64 nodes: no failure up to 35 nodes, then 11.

| nodes | 36 | 39 | 48 | 51 | 53 | 54 | 57 | 60 |
|---|---|---|---|---|---|---|---|---|
| legs without a build | 1,3,31 | 1,3,34 · 1,4,33 | 1,3,43 | 1,3,46 | 1,4,47 | 1,4,48 | 1,4,51 | 1,3,55 · 1,4,54 · 1,5,53 |

`second.py` confirms five of these: 1,3,31 · 1,3,34 · 1,4,33 · 1,3,43 · 1,5,53. Trees with more leaves fail too. For example at 54 nodes: a leaf, a leg of 47, and a stem of 2 edges ending in a node with 2 leaves.

**Where it comes from: the bare path.** A path from an inner node already fails at 16 nodes (the write-up has this), and the failures spread: 5 of 14 starts at 28 nodes, 11 of 19 at 37, 17 of 25 at 49. One leaf on such a node is a nearly bare path, so it fails later. I expect more leaves or longer side legs to delay the failure, not to prevent it; that is a guess.

**What held (exact, nothing undecided).**

| trees | starts | NO |
|---|---|---|
| all trees on 9 to 13 nodes, every node of degree ≥ 3 | 5,572 | 0 |
| two nodes of degree 3, every shape on 19, 21, 23, 25, 27 nodes | 20,131 | 0 |
| the same on 29, 31, 33, 34, 35 nodes, an end with a leg of 1 | 36,825 | 0 |
| the same, 500 random at each of 36, 39, 48, 60 nodes | 3,995 | 0 |
| path through v with 2, 3, 4, 5 or 6 leaves on v, 19 to 64 nodes | 4,140 | 0 |
| v with one long leg and two small branches (7 nodes or fewer in all), 19 to 35 nodes | 1,088 | 0 |
| the same, 36, 39, .., 60 nodes | 576 | 13 |
| v with one long leg and three small branches, 24, 27, .., 60 nodes | 390 | 0 |
| killer trees of [`universal.py`](../../../src/mine/universal.py) to 64 nodes | 74 | 0 |
| brooms, 20 to 60 nodes | 396 | 0 |
| lobsters with a long spine, 24 to 50 nodes (140 random) | 442 | 0 |

36 is the smallest failure among three-legged spiders. I do not know that it is the smallest of all: trees on 19 to 35 nodes were tested only in these families.

**What can be saved.**
* *"Some node can start"* is not refuted. S(1,3,31) can be built from 34 of its 36 nodes, all but the centre and its leaf. It still implies the conjecture, but gives no control of v.
* *Three blocks instead of two*: all 11 spiders above are built, as are all three-legged spiders to 64 nodes. But the path fails again from 52 nodes (12 of 926 starts, 4 to 60 nodes). So I expect a fixed number of blocks to lose in the end: **Conjecture**, on two data points (16 for two blocks, 52 for three).
* *Degree 4 or more*: no failure seen here, by a thin test.

*Edits needed in the write-up.* Its title, finding 2 and §4 should say **Fails** at 36. The counts to n = 18 and n = 20 agree with everything I saw and can stay as an Observation with its bound. My runs agree with its other marks: TE has no failure at 9 to 13 nodes, exactly two starts fail on the 16-node path, and the 10-node tree in §4 fails from node 7.

## 2. The two stacks, line by line

Notation as in §1 of the write-up: hole X = [p, P], lengths left [q, Q], r left of each, x = p − q, y = P + q = p + Q.

* **Lemma 1.** A bracket over the hole loses r when the hole is taken out. The long ones Q+1..m become q..m − r and the short ones stay 1..q − 1. Together 1..m − r, once each, connected. Correct.
* **Eight steps.** The new label must be p or P, or X splits; the length must be q or Q. Two sides each makes eight, and p − Q, P + Q, p + q, P − q are the four parents other than x and y. With r ≥ 2 the hole left behind is not empty, so "crosses" has a meaning. All eight rows are right.
* **Lemma 2.** Both ends of a placed bracket lie outside the hole and the hole only shrinks, so crossing never changes. Short and long never change either. One wrong row therefore spoils every later stage with a hole. At r = 1, p = P and q = Q, so every parent is x or y. The start has no brackets and is separated. Correct.
* **Last node.** Written out: let the last node sit on p = P with length q = Q. Taking it out and closing up lowers exactly the brackets over p by 1. The rest must become 1..m − 1. Going up from 1, no length below q may drop (0, or a repeat). Going down from m, every length above q must drop. So it works iff the brackets over p are exactly the longer ones, i.e. the stage with r = 1 is separated, i.e. (Lemma 2) all earlier steps were on x or y. Then every stage is separated. Lemma 1 at two successive stages gives lines that differ by that one node, so all come off in reverse. Correct, both directions.
* **Sorted-gap inserts.** After a node goes in, the new hole is the gap on one side of it. By the *Gap evolution* row of [README §26](../../../README.md) both gaps beside a new node are sorted, and they are the two choices of stack. Correct both ways.
* **The machine.** |L| = p and |H| = m − P give a = |L| − q and b = |H| − q. The new label P has length Q from x (other stack, q unchanged) and p has length q from x (own stack, q up by 1). The mirror image holds for y. So m never enters. *Small print worth adding:* a finger may stand at −1 or lower, where there is no node; that finger then cannot be used, and b = −1 at the start is such a case.

Check ([`sec2.py`](work_closed_B/sec2.py)): every closed build with 3 to 9 brackets, 24,248 of them at 9, 10,036 of which let the last node go. Lemma 1, Lemma 2, both directions of the consequence, the peeling in reverse and both fingers were tested at every stage, by deleting and closing up. No exception.

## 3. The class of §5

**Which trees, exactly.** Root v, deepest leaf at depth h ≥ 2. Call a non-leaf node *low* if all its children are leaves, *high* otherwise.
* Low nodes: all at depth h − 1, and every node at depth h − 1 with children is low. Any number of children.
* High nodes: an odd number m of non-leaf children, of which E < m have an even number of children, and exactly E leaves. So m + E children in all.
* The root: E is even. (It is high, since h ≥ 2.)

So a high node has an even number of children iff E is odd. Leaves lie at depth h, and at any depth 1 to h − 1 (depth 1 needs E ≥ 2 at the root). The write-up's "The leaves of (3) sit at any depth from 1 to h" should say h − 1. If the root has one child, that child has an odd number of children and v is itself an end of the tree.

**The proof, step by step.** NO GAP FOUND.
* *Room.* m + E children with m odd gives E ≡ k(p). For k = 1, E is odd and at most m − 1, which is even, so E ≤ m − 2 and (E + 1)/2 ≤ (m − 1)/2. For k = 0, E/2 ≤ (m − 1)/2. The odd places need (E − k)/2 ≤ (m + 1)/2, which is clear. This is where "at least one with an odd number" is used.
* *Movement.* While tᵢ is served its own finger stays put. The other starts on tᵢ₋₁ (at −1 for i = 0) and ends k(tᵢ) + 1 higher. The entries after tᵢ₋₁ on that stack are the skipped leaf, if any, and then tᵢ₊₁. The root skips nothing, by (4), which is needed because it has no parent to lend a leaf.
* *Order.* Each parent adds its children to each stack in one stretch, in list order, and parents act in list order. So the stacks fill as planned, also where tᵢ₊₁ has a different parent from tᵢ.
* *Counts.* The first child stands opposite its parent, because all group sizes m are odd. Opposite p: (m + 1)/2 + (E + k)/2 = (c + k + 1)/2, the forward steps. The rest, (m − 1)/2 + (E − k)/2 = (c − k − 1)/2, are the back steps.
* *Low nodes last.* By (1) they come after all high nodes in the list. Their leaves go on top of everything still to be reached, so any split of them will do.

**Attempts to break it** ([`sec5.py`](work_closed_B/sec5.py)). Membership is read from (1) to (4). The recipe is written from the text, and every label, bracket, closed-up stage and the final shape are re-checked.
* Every rooted tree on 3 to 15 nodes (87,811 at 15): 135 are in the class and the recipe is right on all of them. To 11 nodes a full search of the machine agrees.
* 300 random members at each h = 2 to 6 and 60 at h = 9, largest 6,824 nodes: all right (closed-up stages checked below 400 nodes).
* The 20-node example is in the class, has the stated shape, and is closed at every step.

The class is small: 12 of 1,842 rooted trees on 11 nodes, where the machine builds 1,441. The conditions are sufficient and far from necessary; the write-up does not claim otherwise.

**The remark that is wrong.** "Only a leaf, or an even node served on the way, may be passed." The machine may pass any node and come back by back steps, as the write-up's §6 says itself ("must be passed and revisited later"). Suggested wording: "passed *for good*, while the other finger stays on one node".

**Credit.** With E = 0 everywhere and every low node odd, the class is "all leaves at one depth, every non-leaf node with an odd number of children". For v the middle of the tree that is **Classical**:
* Superdock, [New graceful diameter-6 trees by transfers](https://arxiv.org/abs/1402.6570), Theorem 4(c), read in the paper. It also puts v on 0, and it allows even low nodes with no extra leaves, unless their number is 3 mod 4.
* Balbuena, García-Vázquez, Marcote and Valenzuela, *Trees having an even or quasi even degree sequence are graceful*, Appl. Math. Lett. 20 (2007) 370–375. Seen only through search results; the paper would not open here.

When some high node has E > 0, neither statement covers the tree if E ≥ 2 there, or if E = 1 below the root (that node then has an even number of children). By (4) the root never has E = 1, so none of these is covered by those two statements with this root. The smallest have 10 and 11 nodes; those are graceful anyway, having diameter at most 5 (Hrnčiar and Haviar, **Classical**). I did not search further. What is new to the notebook in every case is the stronger ending: one node at a time, each stage graceful, all peeling in reverse.

## 4. Running it

```sh
cd tools/meet/referee/work_closed_B            # trees.py needs networkx
g++ -O3 -march=native -o /tmp/te te.cpp
python3 second.py 1,3,31                       # NO, under a second
python3 second.py 1,3,31 3                     # three blocks: a build
for n in $(seq 4 64); do python3 trees.py sp3 $n; done | BRIEF=1 /tmp/te       # the spider table; BX=3 for three blocks
for n in $(seq 4 60); do python3 trees.py path $n; done | BRIEF=1 /tmp/te      # paths, every start
python3 near.py 36 60 3 7 3 | BRIEF=1 /tmp/te  # one long leg, two small branches
python3 sec2.py 9; python3 sec5.py all 15; python3 sec5.py rand 6 300 7 5
```
`N` = exhausted, `Y` = build found, `?` = stopped (never happened in these runs).
