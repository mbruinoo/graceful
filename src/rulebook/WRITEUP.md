# A learned rulebook for star cutting

**Found.** Neither the rules nor the exceptions level off. Under rule S (the slicing rule without "one-way"), with longest lengths first as the default, the trees that still need an exception
in every cut order number **0 up to 9 nodes, then 2, 6, 21, 53** at 10 to 13. In a learned book, new rules per size keep growing: 125, 547, 2,141, 8,473 at 9 to 12 nodes (supported by two trees or more),
and most trees of each size still need a rule of their own. Longest lengths first with backtracking also does as well as the learned book, or better, from 16 nodes on.
**What is already placed does not decide the next move:** below, two 10-node trees have the same numbers placed and the same lengths owed, and share no move that can be finished.
Everything here is an **Observation** at the sizes given. The idea (many rules first, distil later, exceptions allowed) is the author's (30 Dec 2026).

![two positions with the same numbers placed and no move in common](../../figures/rulebook_pair.png)

## Words

| handle | plain meaning | example |
|---|---|---|
| star, joint | a next-to-last node of a longest path with its leaves; the node it hangs on | tree A: centre and one leaf, joint numbered 1 |
| rule S | the leaves of each added star have consecutive numbers, and the lengths used always form at most two blocks | used 6 and 5: the one block 5, 6 |
| S+ (one-way) | rule S, and the leaves are on the same side of the centre as the joint | |
| longest first | among the allowed moves take one whose new lengths are the longest; ties free | |
| default, exception | longest first; a tree it cannot finish | |
| cut order | which end star is cut at each step; building runs it backwards. "Fixed" = most leaves first | |
| position | a tree, the stars already placed, and their numbers | tree A with the edge 1–7 |
| move | the number of the next star's centre, its leaves' numbers, and which leaf gets which | centre 6, leaf 3 |
| move description | a move said relative to the ends of the blocks of free numbers or owed lengths, so it means something in any tree | "centre at the top of the top free block" |
| features | 100 bounded facts about a position (capped sizes, remainders, shape near the joint, a few facts about the next stars) | "number of owed blocks" |
| rule, book | "if these features, then this move description"; the book is a decision tree of them | |

## 1. Longest first as the default: the exceptions (`./rulebook exc 13`)

Number of trees that **cannot** be built. "Fixed" is the most-leaves-first cut order; "every" means no cut order works.

| nodes (trees) | S, any move, fixed | S, any move, every | S, longest first, every | S+, any move, every | S+, longest first, every | S with length 1 kept, any move, every |
|---|---|---|---|---|---|---|
| 8 (23) | 0 | 0 | 0 | 0 | 3 | 0 |
| 9 (47) | 0 | 0 | 0 | 0 | 10 | 0 |
| 10 (106) | 0 | 0 | 2 | 0 | 29 | 0 |
| 11 (235) | 1 | 0 | 6 | 0 | 64 | 0 |
| 12 (551) | 2 | 0 | 21 | 0 | 160 | 0 |
| 13 (1,301) | 2 | 0 | 53 | 0 | 374 | 0 |

* The helm's candidate (S, and the edge of length 1 is in the rest after every cut) has no exception to 13 nodes (it fails on one tree of 16: [`SLICE2.md`](../stardebt/SLICE2.md)) here, a second program's count beside theirs to 15.
* With S+ instead of S, keeping the length 1 **Fails**: `0-1 0-2 0-3 1-4 1-5 2-6 2-7 3-8 3-9 4-10 5-11` (12 nodes) and four trees at 13 build in no cut order (both programs).
* Keeping the length 1 does not go with longest first (1,062 exceptions of 1,301 under S at 13): it is not a default to use with it.

**Sorting the exceptions into families: not achieved.** The 29 exceptions to 12 nodes are all confirmed by the second program. At 13 nodes 41 of the 53 are a smaller exception with one leaf added,
but the two at 10 nodes are different trees (below), longest paths run from 5 to 8 nodes, and no end piece common to them was found (only leaf deletion and two counts were tried).

![the two smallest exceptions](../../figures/rulebook_exceptions.png)

## 2. The learned book

All trees to 12 nodes, every position reachable by moves that can be finished, fixed cut order. A leaf of the book is "plain default" (longest first, one fixed tie-break), a rule (supported by two
trees or more) or a single-tree rule. Learned to 8, then extended one size at a time. Rule S, `ANYSIDE=1 FEATURES=100 ./rulebook 11 12 1`:

| nodes | new leaves: plain default | new rules | new single-tree rules | trees of this size needing their own |
|---|---|---|---|---|
| 9 | 98 | 125 | 134 | 28 of 47 |
| 10 | 420 | 547 | 754 | 74 of 106 |
| 11 | 1,399 | 2,141 | 2,770 | 188 of 235 |
| 12 | 5,020 | 8,473 | 10,506 | 458 of 551 |

Under S+ the same shape: rules 84, 366, 1,351, 4,935; trees needing their own 27, 71, 167, 428. Under S+, three rounds of features (34, 80, 100) to 11 nodes: total leaves 3,689, 4,168, 4,309;
leaves with positions the features cannot separate 1,033, 334, 160. Richer features remove clashes, not growth. The learner is greedy, so counts are upper figures, not the least possible;
the learner's move descriptions express no winning move in about 3% of positions, which are left out. Without backtracking the S+ book learned to 12 nodes builds 11 of 100 random trees at 16 nodes and none at 20.

## 3. The pair

`python3 check.py` (second program, from the definitions; rule S+). Trees, as edges: A `0-1 0-2 0-3 1-4 1-5 2-6 2-7 4-8 6-9`, B `0-1 0-2 0-3 1-4 1-5 2-6 3-7 4-8 6-9`.
Placed: the edge 6–9 in A, 4–8 in B, numbered 1 (joint) and 7. The next star has one leaf in both. Moves that can be finished (centre, leaf):
A (6, 3) and (6, 5); B (9, 2). None shared. This is under the fixed cut order. All 100 features agree, so no book over them can serve both.

## 4. Own lead: the book as a search guide. **It adds nothing over one line.**

Rule S+, backtracking, 2,000 moves, 100 random recursive trees per size, book learned to 12 nodes:

| nodes | random order | the book's move first | longest first | longest, then the book's move |
|---|---|---|---|---|
| 16 | 21 | 79 | 90 | 84 |
| 20 | 8 | 58 | 73 | 66 |
| 24 | 0 | 47 | 55 | 51 |
| 30 | 0 | 12 | 18 | 19 |
| 36 | 0 | 7 | 9 | 7 |

The book beats random order by far, and the control shows why that is no news. Longest first with backtracking is as good or better.

## 5. Commands and limits

`g++ -O2 -fopenmp -std=c++17 -o rulebook rulebook.cpp`. Exceptions: `./rulebook exc 13` (prefix `ANYSIDE=1` for S, `L1=1` to keep the length 1), seconds. Book: `./rulebook 11 12 100`
(about 75 s; `ANYSIDE=1`, `FEATURES=34|80|100`, `DUMP=file`). Second program: `python3 nobuild.py "EDGES" [L1] [anyside] [longest]`. Families: `python3 families.py OUTPUT_OF_exc`.
Not run: the learned book past 12 nodes; a book under S on random trees; a book that learns the cut order (the order is free only in section 1).
The star-slicing solver notes were not in the branch, so this is its own program; the rules are those of [`../stardebt/RECEIPTS.md`](../stardebt/RECEIPTS.md).
