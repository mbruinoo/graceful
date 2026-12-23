# Out of the zigzag trap by a rule: a small live core, and rings laid round it

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`ring_A`](../../tools/meet/referee/ring_A.md), [`ring_B`](../../tools/meet/referee/ring_B.md)). README §34 says which parts are **Proved**, with the repairs, and which are not.

**The question.** [README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) shows that towers which only put in leaves (or true pairs) cannot reach long paths. [`src/renumber`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/renumber/WRITEUP.md) found by search that leaves plus *3-steps* (same tree, at most 3 brackets change place) can. What is the rule?

Paths and thin spiders are of course known to be graceful. The point here is a **step** that works where frozen steps provably fail, and what it has to carry. No literature search was made; no claim of novelty. Opening a throat to glue something in is the classical method of Huang, Kotzig and Rosa (README §29).

## What was found

1. **The rule.** Let the growing leg end in a **core**: its last m nodes fill m neighbouring slots, a bracket of length m joins them to the rest, and every other bracket passes over all of them. Work only inside the core. After a fixed number of leaves the core has turned into *a ring with the old core inside it*. Then do the same again, inside. Nothing outside is touched, ever.
2. **What it carries is one number, the depth t**: how many slots lie between the core and the node it hangs on. The ring puts t back exactly. t = 0 is the zigzag, where frozen steps go on for ever; t ≥ 1 is the trap.
3. **Theorem (argued below, with a finite table checked by [`check.py`](check.py); not refereed).** For each depth t = 1, …, 8 there is such a turn: 2t + 1 leaves, with 3-steps in between. So: *take any tree R that has a line with a gap under every bracket (a throat), and any node w with t ≤ 8 slots between it and the throat. A bare leg on w can be grown for ever by leaves and 3-steps; v stays on slot 0.*
   In particular, from the single edge, for every b = 2, …, 17 and **every** a ≥ a₀(b): the paths with legs a, b and the spiders with legs a, b, 1 (a₀ between 9 and 19, §4). That contains a, 8 and a, 7, 1, the two families on which frozen towers provably fail.
4. **Tested with no search** to 300 nodes for each b (1,000 for b = 2), and on 240 random trees R to 150 nodes: about 145,000 lines, each tested from the definition, 0 wrong.
5. **Not done: one rule for all b at once.** The table is one turn per t, found by search and then fixed. For a zigzag leg b the depth is ⌊b/2⌋. Better start lines keep the depth at 3 or less for every b from 2 to 17, so there the first three turns are enough; whether that goes on is open (§6).
6. **Bushy trees.** The state ("there is a core") exists for most but not all. Of the rooted trees with v of largest degree, 21 % have no line with a core of 2 or more nodes at 9 nodes, 15 % at 13. Smallest failures apart from the stars: `((())(())(()))` and `((()())(())())`, 7 nodes. On the hard shape (v between four big branches, 24 nodes) 25 of 26 trees have one. So it is not the property that closes the induction, but it says where bare legs stop being a problem. (§7)

What I expected first is in [`expected.md`](expected.md). Wrong: that lines with few breaks from the zigzag are the right picture, and that 3-steps come only every 3 to 6 leaves (it is every one or two).

## 1. What the search towers do

Expected: a 3-step every 3 to 6 leaves, or rare ones that jump back to a zigzag. Seen (`tower.cpp`, 60 to 300 lines kept per pair of legs, few 3-steps preferred; `mine.py`):

| legs | leaves | 3-steps | longest bracket a 3-step touches, as a share of n (mean, n ≥ 20) | lines with a core of 4 or more nodes (n ≥ 20) |
|---|---|---|---|---|
| 24, 9 | 32 | 16 | .24 | 1 of 24 |
| 20, 20 | 39 | 22 | .24 | 0 of 39 |
| 30, 5 | 34 | 21 | .26 | 9 of 31 |
| 30, 12 | 41 | 26 | .26 | 3 of 45 |
| 40, 5 | 44 | 33 | .24 | **29 of 53**, always depth 2 |
| 40, 8 | 47 | 38 | .23 | 1 of 61 |
| 60, 5 | 64 | 51 | .12 | 0 of 93 |
| 25, 10, 1 | 35 | 15 | .36 | 1 of 31 |

* **Neither rare nor periodic.** The first 3-step comes near 11 nodes, when the line leaves the zigzag; after that there is one for every one or two leaves, at irregular places. (These are upper bounds: the search keeps few lines.)
* **They touch short brackets.** The long brackets on the outside stay as they are for tens of nodes. The leg that grows is the long one, at its inner end.
* **A clean core is not typical.** Only the tower for 40, 5 shows one regularly. The rule below was read off that tower and then *built*; it is not a description of what every tower does.
* In the picture a 3-step cuts the leg in up to four pieces and joins them again with the same three lengths. In the turns for t = 2 to 8, about 40 % of the 3-steps leave the tip on its slot (every slot keeps its number of brackets); in the others the tip moves.
* Lines with few breaks from the zigzag are common (at most 3 breaks for every pair that finished with even a ≤ 24, b ≤ 12; none with 3 for legs 40, 5). But 3-steps do not lead from one to the next: with at most 6 breaks allowed the search found no tower for 20, 9 or any larger pair tried.

## 2. Two worked examples

One turn at depth t = 1. Digits: nodes of the growing leg, 1 next to the node it hangs on. Only the slots between the bars ever change.

**(a) Path with legs a, 2.** The other leg is v–y–x. The leg hangs on v; between v and the core lies one slot (x), so t = 1.

```
              v x | 2 5 4 1 3 | y                 legs 5,2     leg on slots 5 2 6 4 3
 leaf 6       v x | 2 5 4 6 1 3 | y               legs 6,2     6 2 7 4 3 5
 3-step       v x | 2 6 4 5 1 3 | y                            6 2 7 4 5 3
 3-step       v x | 4 2 5 6 1 3 | y                            6 3 7 2 4 5
 leaf 7       v x | 4 2 7 5 6 1 3 | y             legs 7,2     7 3 8 2 5 6 4
 3-step       v x | 4 2 6 5 7 1 3 | y                          7 3 8 2 5 4 6
 leaf 8       v x | 4 2 8 6 5 7 1 3 | y           legs 8,2     8 3 9 2 6 5 7 4
 3-step       v x | 4 6 2 7 8 3 1 5 | y                        8 4 7 2 9 3 5 6
 3-step       v x | 2 6 4 7 8 5 1 3 | y                        8 2 9 4 7 3 5 6
        =     v x 2 | 6 4 7 8 5 | 1 3 y           the start again, mirrored, inside the ring 1 2 3
```

Read the last line: nodes 1, 2, 3 are the ring (slots 8, 2, 9). The new core is 4 … 8 on slots 3 … 7. It hangs on node 3 at slot 9, one slot (node 1) lies between: t = 1 again. In the first line the core reads 2 5 4 1 3 from the left; in the last, 5 8 7 4 6 from the *right*, which is 2 5 4 1 3 with 3 added to each name. The next turn is the same moves in the mirror.

**(b) The same turn under a different tree.** v carries a leaf w, a branch v–u–x with two leaves y, z on x, and the leg. v and x have degree 3, the largest. The throat of the outside is between x and y; one slot (x) lies between v and the core.

```
              v x | 2 5 4 1 3 | y z u w           outside: v-w, v-u, x-u, x-z, x-y
 leaf 6       v x | 2 5 4 6 1 3 | y z u w
 3-step       v x | 2 6 4 5 1 3 | y z u w
 3-step       v x | 4 2 5 6 1 3 | y z u w
 leaf 7       v x | 4 2 7 5 6 1 3 | y z u w
 3-step       v x | 4 2 6 5 7 1 3 | y z u w
 leaf 8       v x | 4 2 8 6 5 7 1 3 | y z u w
 3-step       v x | 4 6 2 7 8 3 1 5 | y z u w
 3-step       v x 2 | 6 4 7 8 5 | 1 3 y z u w
```

Between the bars nothing is different. The outside does not matter; only the one slot between v and the core does.

## 3. Why it works for all sizes

*Core coordinates.* Number the m slots of the core 0 … m − 1, going towards the side where the node w lies on which it hangs. Its first node stands on some number t. The joining bracket has length m, so w is at t + m: exactly t slots lie between the core and w. **That is the depth.**

**Lemma 1 (the outside is blind).** *Take out the core, put in any other path on m′ slots with own lengths 1 … m′ − 1 and first node on the same t. The line is again graceful.* The outside brackets pass over the core, so each becomes m′ − m longer; they had the lengths above m, now they have those above m′. The joining bracket has length m′. ∎
So a 3-step inside is a 3-step of the whole line. A leaf that goes in at the tip of the core at a gap g > t, by the sorted-gap rule of the core alone, goes in by the same rule in the whole line: all outside brackets and the joining bracket are longer and pass over it.

**Lemma 2 (ring).** *Let H be a core of m nodes and depth t. Put M = m + 2t and*

`t, M−t+1, t−1, M−t+2, …, M, 0` *(2t + 1 nodes), and then H, mirrored, on t + 1 … M − t.*

*This is a core on m + 2t + 1 nodes with depth t, and H is a core inside it with depth t again.*
The ring brackets have lengths m + 1, m + 2, …, m + 2t. The next bracket goes from 0 to M − 2t = m, length m. The ring brackets pass over H. H hangs on slot 0, and the t slots 1 … t lie between. ∎
(A second form with 2t + 2 nodes, `t, M−t, t−1, …, 0, M` with M = m + 2t + 1, does the same without the mirror. All the turns in the table use the first.)

**Theorem.** *If leaves at gaps g > t and j-steps lead from a core X to ring + X, then every line with core X can be grown for ever.* One turn gives the ring with X inside; by Lemma 2 this X is a core of the whole line with the same t; by Lemma 1 the turn can be made again. ∎ Every size on the way is met, as leaves go in one at a time.

**The induction hypothesis carries:** *the leg ends in a core, at depth t, in one of the finitely many shapes of the table for t.* That is all.

**The table** ([`cert/`](cert), one file per t, found by `core.cpp` and `cyc.cpp`, checked by `check.py cert`):

| t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| nodes of X | 5 | 9 | 9 | 11 | 13 | 15 | 17 | 19 |
| leaves in a turn | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
| 3-steps in a turn | 5 | 15 | 21 | 25 | 25 | 28 | 39 | 50 |

Not made short: for t = 1 a core of 6 nodes does with 1.5 steps per leaf, for t = 3 one step per leaf is possible (`core.cpp`). **With 2-steps** no turn was found: none exists for t = 1 with X of 5, 6, 7 nodes, t = 2 with 9, 10, t = 3 with 9 (one ring, steps inside the core only).

## 4. Which trees this gives

* **Any R with a throat, any w at depth 1 … 8.** This extends the path law (§29) by a step: frozen, a leg grows for ever only at depth 0.
* **Legs a, b and a, b, 1.** R = the zigzag v, N, 1, N − 1, …; v is at depth ⌊b/2⌋. A leaf on v goes on the last slot at any time. Each start line is joined to the single edge by an explicit tower of leaves and 3-steps ([`base/`](base), made by `down.cpp`, checked by `base.py check`, which also tests that the tower ends on a line of the turn):

| b | 2, 3 | 4, 5 | 6, 7 | 8, 9 | 10, 11 | 12, 13 | 14, 15 | 16, 17 |
|---|---|---|---|---|---|---|---|---|
| from leg a₀ = | 9 | 12 | 9 | 11 | 13 | 15 | 17 | 19 |

  Smaller a are not claimed here (for legs up to 40 and 8 they are in `src/renumber`: all but 2, 2 and 4, 4).
* **Three long legs.** For all 72 pairs b ≥ c ≥ 1 with b + c ≤ 17 except 2, 2 the path with legs b, c has a throat line with v on 0 (`starts.py spider`; each line checked), of depth at most 8. So S(a, b, c) can be grown for every a from the core size on. These start lines are not joined to the single edge.

## 5. The depth cannot be traded away

**Depth law (argued; listed for n ≤ 11 by `depth.py`, 0 wrong).** *(i) In a path of K nodes with every bracket over one gap, the depths of the two ends add up to ⌈K/2⌉ − 1. (ii) If a core of depth t has a smaller core inside it, with more than t nodes, that one has depth t too.*

*Argument.* Give each node its distance to the gap, 1, 2, 3, … on each side. A bracket is as long as its two distances together, less 1 (in (ii): plus m′ − 1, m′ the nodes inside). Every node counts twice except the two ends. The nodes alternate between the sides, so their distances are 1 … l and 1 … h with l, h at most 1 apart. Adding up all lengths, for (i):
l(l + 1) + h(h + 1) − d − d′ − (K − 1) = K(K − 1)/2. For K even this gives d + d′ = K/2 + 1, for K odd d + d′ = (K + 3)/2; depth is distance less 1. For (ii) the same sum over the k nodes outside the smaller core and their k − 1 brackets, of lengths m′ + 1 … m′ + k − 1, gives the same d + d′ with K = k. The first node stands on number t; as m′ > t it is on the side of number 0, so d = l − t, and l = k/2 or (k + 1)/2. Hence d′ = t + 1. ∎

* So laying long brackets first never brings a leg back to depth 0. This is the zigzag trap seen from the inside, and why one has to re-number in every turn.
* By (i), while two legs grow at once their depths together rise by one for every two nodes. A turn with bounded depth can feed one leg only. So a rule for all a *and* b must handle growing depth, or put the end of the finished leg far out.

## 6. All b at once: what is missing

* **Depth at most 3 is enough for b = 2 to 17.** *Observation.* The path with legs 1, b (for b = 17: legs 2, b) has a throat line with v on 0 and the end of the *short* leg at depth 1, 2 or 3; hang the growing leg there ([`starts.txt`](starts.txt), by SAT). Example b = 9: short leg 7, long leg 10 1 9 4 5 3 6 2 8, depth 2. Then the turns for t = 1, 2, 3 serve every b and a. Grown to 300 nodes, 0 wrong. For b = 18, 21, 26, 30 the solver ran out of time: open. *If such a line exists for every b, three turns serve all paths.* But those would be infinitely many start lines, and joining them to one another is the same problem again.
* **A uniform turn in t?** Among core lines with at most B breaks, the least step size with which leaves lead from the outward zigzag all the way to a ring round it (`corefam.cpp`): 4 for t = 3 (B = 4), 6 for t = 4 (B = 4), 6 for t = 5 (B = 5). For larger t only a lower bound (`stepsize.cpp`, B = 4): 7 for t = 6, 11 for t = 7. The number of such lines (B = 4) stays between 12 and 23 for each size looked at, t = 6, 8, 10. So short descriptions exist, but the steps between them seem to grow; I would not bet on a rule with few breaks *and* bounded steps.
* With 3-steps and no bound on breaks a turn was found for every t from 1 to 8. t = 9 to 12: my search did not find one in the time given (undecided).

## 7. Bushy trees

All rooted trees with v on slot 0 of largest degree that have a line, every line (`nest.cpp`). "Core": any branch of m ≥ 2 nodes on m neighbouring slots, joined by length m, everything else passing over.

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| rooted trees | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 |
| no line with a core | 3 | 5 | 13 | 28 | 64 | 140 | 292 |
| no line where a leaf comes off alone inside a core | 4 | 9 | 19 | 42 | 92 | 200 | 428 |
| largest core has at least half the nodes | 5 | 16 | 26 | 80 | 167 | 477 | 1,055 |

* A core exists exactly when T without some branch C has a throat line with v on 0, at a depth that suits C. So "every tree has a line with a core" **fails** (stars; then 7 nodes, see above). The share without a core falls slowly.
* **Hard shape** ([`src/pdfind` §5](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md): v between four or five big branches; `hard.py`, SAT, C of at most 5 nodes, each line checked): four branches, 24 nodes: 25 of 26 yes, 1 open; four branches, 32 nodes: 4 of 4 that were run; five branches, 24 and 32 nodes: 2 yes, 2 open. No tree was refuted.
* What Lemma 1 says for bushy trees: *all work on a branch can be done inside its core, blind to the rest.* What does not carry over is Lemma 2: a star has only depth 0, so a branch with hubs has its own list of possible depths, and rings are made for bare legs.

## 8. What to do next

* The throat line with a leg end at small depth, for every b (§6): a clean question about paths alone.
* For bushy branches: which depths can the root of a branch C take, and does taking a leaf off keep one of them? Lemma 1 makes this a question about C only.
* A referee should read §3 and §5 and write an own checker for `cert/` and `base/`.

## 9. Commands

```sh
cd src/escape; mkdir -p out cert base; pip install python-sat
for p in tower minbr corefam stepsize core cyc down nest; do g++ -std=c++17 -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done
python3 check.py cert cert/*.txt; for t in 1 2 3 4 5 6 7 8; do python3 check.py grow cert/t$t.txt $((2*t)) 300; python3 check.py grow cert/t$t.txt $((2*t+1)) 300 leaf; done
for b in $(seq 2 17); do python3 base.py check $b < base/b$b.txt; done; for s in 1 2 3; do python3 check.py hang 150 80 $s; done
python3 check.py grow cert/t1.txt 2 1000; python3 check.py start starts.txt 300; python3 depth.py 11            # up to here: checks only, about a minute
out/tower 3 60 1 24 9; out/tower 3 300 1 30 5; out/tower 3 150 1 40 8 > out/t_40.8; python3 mine.py out/t_*      # section 1
BMAX=6 out/tower 3 400 1 20 9; out/minbr 24 12 3 5                                                               # lines with few breaks
out/core 1 5 3; out/core 1 6 3; out/core 3 8 3 400; out/core 2 9 2; ./runcert.sh 8 19 21 1; ./join.sh 4 8         # turns, start towers (a file that exists is kept)
out/corefam 3 4 6; out/corefam 4 4 7; out/corefam 5 5 7; out/stepsize 6 4                                         # section 6; the third takes minutes
python3 starts.py path 2 14; python3 starts.py spider 17
for n in 7 8 9 10 11 12 13; do out/nest $n; done; python3 ../pdfind/fam.py heavy4 24 26 1 | python3 hard.py 4 4   # section 7
```
Searches that stop on a clock may vary a little from run to run.
