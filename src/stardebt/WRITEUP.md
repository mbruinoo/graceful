# Star debts: slicing the end star off a longest path

**Found.** The step works once and cannot be repeated with a bounded list of debts, as far as measured. If only the node where the star
hangs has to be remembered, **two** debts serve every rest at every size checked. If one more node has to be remembered, the number of
debts needed grows by 6 with every node: 16, 22, 28, 34. One looser rule, on the whole slicing at once, has **no exception**
to 15 nodes: *each star's leaves have consecutive numbers, and the lengths left in the rest are always at most two blocks.*

A sharper rule, and the full table of what each star hands back: [`RECEIPTS.md`](RECEIPTS.md).

The idea, "partial grace", is the author's (30 Dec 2026). Everything here is an **Observation** at the sizes given; no step is proved.

![the example, the smallest break, and the count of debts](../../figures/stardebt.png)

## Words

| handle | plain meaning | example |
|---|---|---|
| star, rest, joint | the next-to-last node c of a longest path with its k leaves; what is left; the node of the rest where c hangs | 0-6; the other six nodes; 7 |
| star debt | the k + 1 numbers and k + 1 lengths the rest does not use, with c's number and the joint's number (these fix the lengths) | numbers 0, 6; centre 0; joint 7 |
| plain debt | the rest is graceful on its own, with the joint on its end | rest on 1 to 5, joint 5, star 0-6 |
| whole slicing | slice, find the longest path again, slice, until a star or one node is left; either end of any longest path may be taken | |

## 1. One slice

Every graceful labelling can be sliced and always pays exactly. So "a debt exists" says no more than "the tree is graceful"; content comes only
from a promise made for *every* rest. All graceful labellings of all trees were listed; a rest here is a tree with its joint marked.

* No single debt serves all rests from 8 nodes on. The plain debt misses 5 of 1,607 rests at 13 nodes (one-leaf stars).
  Its exceptions are the nodes that cannot carry 0 (README §38, Van Bussel's class).
* The least number of debts that serves all rests is **1 or 2 for every k, 7 to 13 nodes** (exact cover to 12 nodes; at 13 the plain
  debt and one other). The second debt is a different one at each size; no pattern was found.
* Some slice of every tree leaves the plain debt, to 13 nodes; at 14 nodes one tree has none.

## 2. Why one slice is not an induction

The plain debt asks the smaller tree to have the joint on 0. To get *that* by slicing again, the smaller tree must keep the joint in place while its own
star is sliced: two nodes to remember, then three, and so on. With one node held on 0 as well as the joint, the least number of debts is:

| stars with | 8 nodes | 9 | 10 | 11 |
|---|---|---|---|---|
| 1 leaf | 16 | 22 | 28 | 34 |
| 2 leaves | 13 | 20 | 28 | 35 |
| 3 leaves | 8 | 14 | 23 | 33 |

So a short list of allowed debts **Fails** as the hypothesis at these sizes, and the trend is up. This is the same wall as README §32 (steps that keep a node on 0), met from another side; that theorem itself is about leaves and pairs with nothing else moved and does not cover stars.

## 3. Rules for the whole slicing

120 one-sentence rules (on the rest's numbers, the rest's lengths, the star), each asked at every slice. Trees with no good labelling:

| rule | first exception | exceptions at 13, 14, 15 nodes |
|---|---|---|
| leaves of each star consecutive | none | 0, 0, 0 |
| rest's lengths in at most two blocks | none | 0, 0, 0 |
| **both together** | **none** | **0, 0, 0** |
| rest's numbers in at most two blocks | none | 0, 0, 0 |
| rest's lengths in one block | 11 nodes | 5, 9, 24 |
| star's centre has the least or greatest number left | 11 | 16, 41, 105 |
| rest's numbers and lengths each in at most two blocks | 13 | 1, 2, 17 |
| rest's numbers in one block (the rest is graceful by itself) | **7** (three legs of 2) | 773, 2,103, 5,661 |

A simple search ([`big.cpp`](big.cpp)) finds labellings obeying "both together" for 12 of 12 random trees at 20 nodes, 7 of 12 at 30, 2 of 12 at 40, 0 of 12 at
50 in 8 seconds each; without the rule 5 of 12 at 20 and none at 25. (Part of the gain is the program's: with the rule it places a star's leaves
as one block.) It also finds the spiders with legs of 2 at 17 and 25 nodes and legs of 3 at 25. It finds nothing for the binary tree on 31, the legs of
2 at 37 or legs of 3 at 40, nor for the path and comb on 40, where a zigzag obeys the rule; so a miss says nothing.

## 4. Against what we had

* **Longest edges first** (growth placements, README §7 to §23) orders the build by length and frees the shape; this orders it by shape and frees the lengths. The rule "one fresh node per edge"
  is not asked here. The word *debt* of README §23 is something else (unused numbers not under an arc).
* A pendant star as a removal step was tried once (ledger row 36), with the rest closed up, so nothing was owed.
* **Literature.** Two searches found no paper on this step under this or a similar name. Nearest: transfers of leaves (Hrnčiar and Haviar 2001),
  range-relaxed labellings (Van Bussel 2002), and the "missing differences" of [arXiv:2611.01340](https://arxiv.org/abs/2611.01340) (seen in a search summary only, not read).

## 5. Checks and commands

`g++ -O2 -fopenmp -std=c++17 -o chain chain.cpp && ./chain 13` (7 s; 14 nodes about a minute, 15 about ten; `./chain n FILE` dumps the debts for `hit.py` and
`second.py`); `pinned.cpp` is the same with one node on 0. [`check.py`](check.py) is a second program from the definitions; it agrees at 7, 8, 9 nodes on both
debt tables and on the rules it has. Expected results, written first: [`expected.md`](expected.md). Wrong there: 2 (two debts stayed enough) and the end of 4 (one rule on both numbers and lengths lived to 12 nodes).
