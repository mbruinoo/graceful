# Two brackets at a time always reach the star; short loop folds do not

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`twobr_A`](../../tools/meet/referee/twobr_A.md), [`twobr_B`](../../tools/meet/referee/twobr_B.md)). README §33 says which parts are **Proved**, with the repairs, and which are not.

**The question.** With a node v fixed on slot 0, towers of leaves and true pairs fail ([`pdtower`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdtower/WRITEUP.md)). Add the loop fold of [README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md). How small can the steps stay?

**What was found.**

1. **Two brackets per step are always enough, for every graceful line of every tree (§1).** *Argued for all sizes, five lines; not refereed.* Every line that is not the star has a step that moves at most two brackets, leaves a graceful line of a tree, and gives v at least one more child. So every graceful line with N brackets is at most N − deg(v) such steps from the star, and any two graceful trees on the same slots are joined by at most 2(N − 1) of them.
2. **Folds alone cannot be cut into smaller folds (§2).** *Argued, all sizes; not refereed.* The step size needed is exactly the longest loop, in any order. On a path with v at its end it is the order of 2 modulo 2N − 1 up to sign: s + 1 on 2^s + 1 nodes, but more than 0.79 N for infinitely many N. So no: the zigzag is not reachable by small unfolds.
3. **Leaves, pairs and folds of at most K nodes (§3).** K = 0 is enough for v of degree 3 or more to 12 nodes, K = 3 for the 14, 6, 1 spider that killed leaf-and-pair towers. On long paths every fixed K looks doomed: the share of lines with a tower falls faster and faster (*sampled; not proved*).
4. **One bracket at a time (Kotzig's conjecture): a recipe that has not failed (§5).** Longest bracket first, at most 4 jumps per round, on every line to 10 nodes and 11.7 million random lines to 48. The conjecture follows from one local statement about blocks, argued in part; not proved.
5. **What an induction would have to carry (§4):** not a bound on the step, but *coincidences*: two chosen nodes exactly as far apart as the slot of a third.

Item 1 is the two-bracket form of Observation D in [README §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (Kotzig's conjecture: one bracket jumping at a time joins all graceful trees). Kotzig's 1984 abstract announces a transformation "creating any graceful tree on n vertices from one such tree"; the paper has not been opened here and may contain this. **Not a claim of novelty.** What I expected first is in [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/loopstep/expected.md).

---

## 1. The two-bracket step

```
 slots        0   1   2   3   4   5   6   7        v on 0
 before       0-7  0-6  2-7  3-7  2-5  2-4  0-1    slots 1, 6, 7 hang on v
 mu = 2       the smallest slot NOT on v
 a  = 4       the node whose bracket has length mu = 2   (4 hangs on 2)
 x  = 3       the node whose bracket has length a  = 4   (3 hangs on 7)
 move 1       length 4:  3-7  becomes  0-4               a now hangs on v; the branch at x is loose
 move 2       length 2:  2-4  becomes  1-3               m = 3 is the smallest slot of the loose branch, m - mu = 1
 after        0-7  0-6  2-7  0-4  2-5  1-3  0-1    v has 1, 4, 6, 7
```

**Theorem (argued, not refereed).** Let L be a graceful line of a tree on slots 0..N with v on 0, not the star. Let μ be the smallest slot not hanging on v, a the node whose bracket towards v has length μ, x the node whose bracket has length a. Move the bracket of length a to (0, a). If x = a or a lies in the branch at x, stop. Otherwise let m be the smallest slot of the branch C at x and move the bracket of length μ to (m − μ, m). The result is a graceful line of a tree, and v has at least one more child.

1. Every slot c other than 0 owns one bracket, the one towards v, and π(c) is its length; π is a permutation of 1..N (README §30). π(c) = c for the slots on v. So π sends the slots *not* on v to one another: a and x are not on v.
2. *a in the branch at x (x = a included).* Taking away the bracket of x cuts off exactly its branch C. (0, a) joins C to v again.
3. *Otherwise.* Take away both brackets. The tree falls into three pieces: the one with v, the one with a, and C (all of C: a is not in it). (0, a) joins the first two. It remains to join C to the rest.
4. No node of C hangs on v: the descendants of x hang on nodes of C, and x is not on v. So every slot in C is at least μ, and m − μ ≥ 0. It is smaller than m, so it is not in C. So (m − μ, m) joins C to the rest.
5. The same two lengths are used again, so the lengths are still 1..N. v lost no bracket and gained (0, a). ∎

**Consequences.**
* At most N − deg(v) steps to the star. The step is fixed by the line, so the graceful trees on N + 1 slots form one rooted tree with the star at its root.
* Any two graceful trees on the same slots are joined by at most 2(N − 1) steps of at most two brackets. (Every graceful tree has some node on slot 0; call it v.)
* *One bracket is not enough if v has to gain each time.* Smallest case, 4 nodes: 0-3, 1-3, 2-3.

*Checks.* Each step tested from the definition: 0 wrong on every line of every tree to 12 nodes (1,112,032 lines at 12; one bracket was enough in 266,212 of them), and all the way to the star on random lines on 12, 30, 60, 120 and 200 nodes (1,375 lines, 18,254 steps).

*The tidier version fails.* "In every loop of π, some node goes straight onto v and the one before it in the loop takes over its length" has no exception to 12 nodes and **Fails** at 13 (32 loops where no two nodes can trade at all): parents of slots 1..12 are 11 10 12 8 3 9 6 3 2 4 0 0, loop 2 → 8 → 5. Every *line* still has some loop where it works (**Observation**, n ≤ 13, and about 49 million random lines on 14 to 50 nodes). In the theorem the loose branch may be hung by another of its nodes; that is what removes the exceptions.

**One bracket at a time** (Kotzig's conjecture) is not reached by this argument. See §5.

## 2. Folds only

*Argued.* A fold puts a set of loops onto v and leaves π alone elsewhere; an unfold is the reverse. So a loop of length k ≥ 2 is made in one piece or not at all, whatever the order: **the least step size that takes the star to L by unfolds is the longest loop of L.** With README §30 it is more than ½ log₂(n / leaves) − 2.3.

*A path with v at its end.* The zigzag is the only line: slot N is used up by 0 and N, so N − 1 must be 1–N, then N − 2 must be 1–(N − 1), and so on. Write a slot as c = N − j. Then π sends j to 2j or 2N − 1 − 2j: doubling modulo 2N − 1, up to sign. So the longest loop is the least k with 2^k ≡ ±1 (mod 2N − 1).
* N = 2^s: k = s + 1. That is as small as it gets.
* 2N − 1 = 5^s: 2 is a primitive root, so k = 2·5^(s−1) = 2(2N − 1)/5. **Linear, for infinitely many N.**

Checked on 4 to 199 nodes. Leaf steps do the same line with steps of one node. So folds and leaves are good at opposite things.

## 3. Leaves, pairs, and folds of at most K nodes

**Definition.** A step down is a leaf, a true pair, or the fold of one loop of at most K nodes. A tower for (T, v) is a chain of such steps from a graceful line of T (v on 0) to a star. After a fold the tree is no longer a subtree of T; the chain still ends because n never grows and the depths shrink.

**All rooted trees with a line**, least K by number of trees:

| n | v of degree 3 or more | v of degree 1 or 2 | v of largest degree |
|---|---|---|---|
| 10 | K = 0: 194 | 0: 519, 1: 2 | 0: 145 |
| 11 | 0: 501 | 0: 1334, 3: 2 | 0: 338 |
| 12 | 0: 1317 | 0: 3436, 1: 2, more than 3: 2 | 0: 810, 1: 1 |

With folds only, at 12 nodes and v of degree 3 or more: longest loop 1: 11 trees, 2: 906, 3: 371, 4: 26, and 6, 7, 8 once each.

**Paths, every line, v anywhere** (number of lines with a tower, added over all positions of v except the end; exact):

| n | lines | K = 0 | K ≤ 1 | K ≤ 2 | K ≤ 3 | share, K ≤ 3 |
|---|---|---|---|---|---|---|
| 12 | 663 | 15 | 38 | 93 | 207 | 0.31 |
| 14 | 4,955 | 21 | 67 | 246 | 1,027 | 0.21 |
| 16 | 27,959 | 15 | 55 | 365 | 2,794 | 0.1 |
| 18 | 255,347 | 27 | 83 | 749 | 11,042 | 0.043 |
| 20 | 1,748,671 | 17 | 26 | 602 | 25,471 | 0.015 |
| 21 | 5,225,911 | 17 | 26 | 658 | 42,380 | 0.0081 |
| 22 | 19,285,351 | 11 | 22 | 863 | 90,888 | 0.0047 |
| 23 | 59,457,495 | 13 | 33 | 965 | 153,811 | 0.0026 |

At 20 nodes K = 1 has no line for legs 15, 4 and 14, 5; at 21, 22, 23 it misses one, three and two positions. K = 2 has a line for every position at all the sizes listed.

**Beyond that, samples** (random search, not uniform; share of path lines with a tower):

| n | K ≤ 2 | K = 3 | K = 4 | K = 5 | K = 6 |
|---|---|---|---|---|---|
| 22 | .00007 | .005 | .028 | | |
| 26 | 5 of 2.8 million | .0004 | .005 | .022 | .053 |
| 30 | 0 | .00001 | .0006 | .005 | .016 |
| 34 | 0 | 1 in 3 million | .00007 | .0009 | .004 |
| 38 | 0 | 0 | 13 of 3.2 million | | |

The number of lines grows by about 3 per node. If the share falls by more than that per node, the number of lines with a tower goes down. K = 3 falls by about 2.4 per node from 26 nodes on, against 1.8 at 23, and the fall is getting faster for every K. **I expect every fixed K to fail on long paths; it is not proved**, and K = 1 or 2 can fail to turn up in a sample without being absent.

**Spiders that have no leaf-and-pair tower** (samples of 7 s): legs 14, 6, 1: 54 of 12,285 lines with K = 3; 15, 4, 4: 83 of 66,487; 15, 5, 1, 1: 20 of 5,628; 17, 4, 4: 5; 19, 5, 1: 3; 20, 4, 1: none with 3, 11 with 4. None with K ≤ 2 in any of them. Legs 24, 6, 1 and 24, 8, 1 (32 and 34 nodes): none with K ≤ 4 among about 1,000 lines each. That is only a sample.

**A search upward** (`up.cpp`, v of degree at most 8, K ≤ 3) keeps finding the same few shapes on long paths: legs nearly equal, nearly 1 : 2, or one very short leg, exactly the ones leaves and pairs already gave. At 60 nodes it finds no short leg from 4 to 19. It cannot say NO.

## 4. What an induction hypothesis would have to carry

* The steps can be kept at two brackets for ever, so **the size of the step is not the obstacle.** But the two-bracket theorem starts from a line of T. Read upward, T comes from T′ only if some line of T′ has two *coincidences*: slot(a) equal to the distance between x and its new parent, and length μ equal to the distance between a and its new parent.
* A hypothesis "T′ has a line with these two coincidences" gives T a line, and T then has to deliver two coincidences of its own for the next step. So a fixed number of coincidences does not feed itself; along a whole tower about N of them are needed.
* **How often one coincidence can be had** (`coin.cpp`): "for v of largest degree and T not a star, some line lets one bracket go straight onto v". Exceptions at 9 to 12 nodes: 1, 2, 2, 2, all of the shape *v with bare leaves and one branch that is a small star*. The step raises the degree of v, so v stays of largest degree. For a *chosen* branch the misses are 7, 9, 11, 15 of 211, 585, 1,631, 4,542 at 9 to 12 nodes.

## 5. One bracket at a time: how far the argument goes

*Kotzig's conjecture as told in README §3: any two graceful trees on the same slots are joined by moving one bracket at a time.* Hanging the shortest slots on v first gets stuck (6 nodes: `one.cpp` finds lines that cannot get 0–μ without disturbing the slots below μ). **Longest bracket first has not failed yet.**

```
 slots   0 . . s-1 | s . . . . . . . t | t+1 . . N
         outer     |  M: lam slots     |  outer         brackets N .. lam+1 already form a staircase on the outer slots
                      blocks = pieces of M left when the outer slots are taken away; each block hangs on the outer part by one bracket
```

Let λ be the longest bracket that breaks the staircase, M = s..t the λ slots inside, B the block hung by λ. There is at least one outer slot on each side.

1. *Goal (argued).* If s or t lies in B, one jump makes λ continue the staircase: taking λ away loosens exactly B, and (s, t + 1) or (s − 1, t) hangs it again. When all brackets are a staircase, right slides join it to the star ([README, Theorem 3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**).
2. *So the conjecture follows from one statement:* **if neither s nor t is in B, jumps of brackets of length at most λ can lower the number of blocks, or reach the goal.** One block is the goal.
3. *When one jump does it (argued).* Let a block E ≠ B hang by a bracket of length d. If some slot e of E has e + d or e − d in M but outside E, that bracket can join E to another block. So a stuck E is a union of whole classes modulo d.
4. *There is always a bracket that wants to leave (argued, pigeonhole).* Let E be the block of s. It owns |E| brackets, all shorter than λ, so s + c lies in M for each of their lengths c. E has only |E| − 1 slots besides s. So for some c the slot s + c is in another block. If s lies below that bracket, one jump takes s's part over to the other block.

What is missing: in 4, the case where s is *not* below the bracket c. Usually E can then be hung by another slot first (two jumps), but not always.

**Observation** (statement 2, computed): 0 failures on every line to 10 nodes (`suf.cpp`, `stair.cpp`: λ reaches its place in at most 6 jumps; `pot.cpp`: the block count drops in at most 4). On 11.7 million random lines on 10 to 48 nodes (`kot.cpp`) every line was brought to a staircase; a round needs 1 jump in about 92 % of cases and never more than 4, and the hard cases get rarer with size:

| n | lines | rounds of 1 jump | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 10 | 6,292,962 | 12,946,876 | 1,663,278 | 24,640 | 3,041 |
| 18 | 620,386 | 6,080,822 | 323,753 | 965 | 0 |
| 48 | 16,959 | 953,620 | 28,768 | 1 | 0 |

**A second reduction, by size** (argued). Say slot N (or 0) is a leaf. Taking it off leaves a graceful line with one slot fewer, and every jump there is also a jump here. So by induction all lines with N a leaf are joined, all lines with 0 a leaf are joined, and the staircases join the two kinds. What is then needed: *if neither end is a leaf, jumps can lower deg(0) + deg(N), or make an end a leaf.* **Observation:** 0 failures on every line to 10 nodes (at most 4 jumps) and on about 3.3 million random lines on 10 to 48 nodes taken all the way down (`endleaf.cpp`, `strip.cpp`; one round in 28 million needed 5). It is shorter to state, but here the harder rounds do not get rarer with size.

This is a stronger form of Observation D (it says in which order to go) and the best lead left here.

## 6. Commands

```sh
cd src/loopstep; mkdir -p out
for p in paths up show frac spid all lift swap swapr tight coin one suf stair pot pot2 kot endleaf strip; do g++ -O3 -march=native -w -pthread -o out/$p $p.cpp; done
for n in 8 9 10 11 12; do out/lift $n; done; python3 big.py 30 300; python3 big.py 200 3   # section 1
out/swap 13; out/swapr 30 6                                       # section 1, trades inside one loop
for n in 10 11 12; do out/all $n 3; out/coin $n; done             # sections 3, 4
out/paths 20 3; out/frac 30 6 8; out/spid 4 7 14 6 1              # section 3
out/up 12 2 11 0; out/up 60 3 8 8 1 999 5000                      # section 3: exact, then a search
out/show 14 5 2 2                                                 # two towers, step by step
for n in 7 8 9 10; do out/one $n; out/suf $n; out/stair $n; out/pot $n; out/endleaf $n; done; out/kot 24 7; out/strip 20 8  # section 5
```
