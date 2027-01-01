# The reserve method at small sizes (1 Jan 2027)

[Brief](../../notes/briefs/2027-01-01_middle_case_small.md). One Sonnet session, one program, not refereed. **Observation** (sampled) throughout.

**Found.** No fixed reserve finishes: 10 edges works on every sampled random tree to 30 nodes, and none at 100. With a
reserve that grows with the tree (about a quarter to a third of the edges) the builder works at 100 to 400 nodes on most
kinds of tree, never on paths or three-leg spiders. The step that fails first is **numbering the rest**: the
longest-first rule cannot complete it, or leaves free numbers and missing lengths that no exchange can match.
The brief's end condition is met *for this builder* (the needed reserve grows on every kind). This is a limit of these
rules, not of trees: the [27 Dec scan](../../notes/reserve_scan_27dec.md), whose finish was an exact-cover solver,
needed less at 500 and 1,000 nodes (random trees, 60 and 120, with retries).

![a tree of 17 nodes with its reserve of 5 leaves in orange, beside its linear diagram](../../figures/reserve_middle.png)

([script](../figs/reserve_middle.py); it re-checks the labelling.)

## The builder ([builder.cpp](builder.cpp))

* **Reserve:** k edges in leaves, bare pendant paths of 2 nodes, bare inner paths of 2 nodes. Cores alternate a
  leaf-only reserve with a mixed one.
* **The rest**, two rules in turn: (a) longest length first, leaving some short lengths out on purpose, a long length
  that nothing can take going into the reserve (the rule `lfg` of [27 Dec](reserve.cpp)); (b) node by node in tree order,
  longest free length. A node of more than 4 neighbours starts at 0.
* **Finish:** swap numbers between reserve nodes only, with weights on the lengths still missing. If parity is wrong
  and the reserve cannot change it, one node of the rest is renumbered.
* **Fixed beforehand:** 40 cores per tree; 30·(2000k+50000) swaps per core. No solver, no search of the rest.
* The rules and constants were chosen in a pilot, mostly on random trees of 100 to 400 nodes. A first version had a bug
  (it opened a connected core twice); those numbers are discarded.

## Smallest reserve (edges) at which 9 of 10 trees finish

Ladder 6, 10, 16, 24, 36, 56, 80, 120, 180, 270, up to 0.6n ([coarse.py](coarse.py), [table](tables/middle_coarse.csv)).
Cells have a time cap (40 to 90 s), so large entries are upper bounds and "none" means none within cap and ladder;
at 1,000 nodes the largest cells reached only 2 to 7 of their 10 trees.

| kind \ nodes | 50 | 100 | 200 | 400 | 1000 |
|---|---|---|---|---|---|
| random | 16 | 24 | 36 | 120 | none (270: 3 of 3 reached in time) |
| random, at most 3 edges per node | 16 | 24 | 36 | 80 | 270 |
| binary | 16 | 24 | 56 | 56 | none |
| legs of 3 | 10 | 24 | 36 | 80 | 270 |
| legs of 2 | 16 | 36 | 56 | 180 | none |
| comb | 16 | 24 | 80 | 180 | none |
| √n legs of √n | 16 | 36 | none | none | none |
| a few busy nodes (5 hubs) | 24 | 56 | 120 | none | none |
| broom (half path, half star) | 24 | none (56: 6 of 7) | none | none | none |
| path; three-leg spider | none | none | none | none | none |

At 100 nodes, random trees with 24 edges aside: about one core in ten finishes (110 cores for 10 trees), so 40 cores
are enough. What marks out the winning cores was not studied.

## What the failures have in common (10 cells, 4 trees each)

* **Not near misses at large sizes:** most stuck finishes are short by 3 or more lengths.
* **Where the missing lengths sit:** the ones left uncovered average 0.14 to 0.38 of the largest length on most kinds,
  0.6 to 0.7 on paths and three-leg spiders (long lengths that the free numbers and their neighbours cannot reach).
* **The rest not completed:** none to about half of the cores, by kind.
* **Parity:** large for hubs and for binary and comb trees at 1,000 nodes (a fifth to a half of cores: the one-node
  repair fails); absent when the reserve mixes odd and even nodes.
* **The finisher matters too:** at 400 nodes, 80 leaves, 3 trees, 5 times the base budget finished 0 and 100 times
  finished 2. Large entries of the table would move with more swaps.

## A fixed reserve of 10 edges: tried and killed

Candidate: *every tree can be numbered by this builder with a reserve of 10 edges.* **Fails.**

* All trees holding such a reserve: 11 nodes 52 of 52, 12 nodes 233 of 234, 13 nodes 842 of 844 (6 edges: 235 of 235,
  549 of 551, 1,299 of 1,301; the four misses at 6 edges that were retried all finish). The misses at 10 edges leave
  almost nothing outside the reserve, and every finish is one length short. Smallest seen: 12 nodes, parents of nodes
  1 to 11 = `0 0 0 1 1 1 1 1 1 2 3`. The tree is not thereby hard: only this builder misses it.
* Random trees, 30 per cell:

| nodes | 20 | 30 | 40 | 50 | 70 | 100 |
|---|---|---|---|---|---|---|
| finished, 40 cores | 30 | 30 | 26 | 14 | 1 | 0 |
| finished, 400 cores | 30 | 30 | 30 | 30 | 9 | 0 |
| share of cores that finish (400-core run) | 73% | 23% | 5% | 1.6% | 0.09% | 0 of 12,000 |

The chance per core falls roughly geometrically with size, so more retries buy only a few more nodes.

## For a proof for all sizes

The step to replace is the numbering of the rest: it has to leave the free numbers and missing lengths spread so that
the reserve can reach them. Forbidding the rest a random set of numbers in advance (the simplest reading of "marks")
did worse in the pilot. [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf)
(Lemma 4.2, §§13 to 16; read in part, no code read or used) prepares the marks and the random placement together, with
weights; that balance is what these rules lack, and this run does not show it can be had at small sizes.

## Earlier work used

README §49; the [reserve scan](../../notes/reserve_scan_27dec.md) and `src/reserve/`;
[modulo k](../../notes/reserve_mod_k_30dec.md); ledger rows 343 and 350;
[Folz's Lean check](../../notes/folz_lean_check_1jan.md). `src/blurred/NO_STARS.md`, `SWITCHES.md`, `src/leafy` and the
building game are about large sizes or other moves; nothing was taken from them.

## Expected, written before each run, and how it did

* **Before any program:** random trees work at 50 to 200 nodes with about n^(2/3) edges; paths, combs, three-leg
  spiders fail in the rest; 10 edges dies between 50 and 200; needed reserve grows like a power of n; swaps come close
  to exact cover. *Combs did not fail; swaps are clearly weaker than exact cover.*
* **Before the table** (after the pilot): random works at 50, 100 with 16 to 36, struggles at 200, fails at 400 and
  1,000; combs and legs of 2 and 3 reach 100 only; path, three-leg, broom, hubs, √n fail from 100. *Too gloomy:
  random, combs, legs reached 400; hubs 200; √n 100. Right on paths, three-leg spiders, broom.*
* **Before the fixed-reserve runs:** nearly all small trees finish; 10 edges: all at 20 to 30, at most half at 50, none
  from 100; 400 cores move it a little. *Right, except that 400 cores moved 50 nodes from 14 to 30 of 30.*
* **Before the failure counts:** unfinished rests or finishes several lengths short; parity minor except with busy
  nodes. *Parity also large on binary and comb trees at 1,000.*

## Reproducing

```sh
cd src/reserve; g++ -O3 -std=c++17 -o /tmp/builder builder.cpp
python3 coarse.py /tmp/builder tables/middle_coarse.csv      # repeat until it prints "complete"; 3 processes
BM=5 /tmp/builder random 100 10 30 400                       # the fixed-reserve table
python3 small_trees.py 12 | BM=5 /tmp/builder file 12 10 100000   # all trees on 12 nodes
```

Counts move a little with machine speed (time caps).
