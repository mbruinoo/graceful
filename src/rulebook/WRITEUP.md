# A learned rulebook for star cutting

**Found.** A rulebook learned from the winning positions does not level off: each new size needs **about 0.28 new rules per new position type**
(226, 1,016, 3,046, 11,924 new rules for 9, 10, 11, 12 nodes). Feature rounds 2 and 3 cut the identical-looking clashes but not the growth. **What is already placed does not decide the next move:**
below, two 10-node trees have the same numbers placed and the same lengths owed, and share no move that can be finished. So a rule has to look at the part
of the tree still to come. Everything here is an **Observation** at the sizes given. The idea (many rules first, distil later) is the author's (30 Dec 2026).

![two positions with the same numbers placed and no move in common](../../figures/rulebook_pair.png)

## Words

| handle | plain meaning | example |
|---|---|---|
| star, joint | a next-to-last node of a longest path with its leaves; the node it hangs on | tree A: centre and one leaf, joint numbered 1 |
| the slicing rule | the leaves of each added star have consecutive numbers, on the same side of its centre as the joint, and the lengths used always form at most two blocks | used 6 and 5: the one block 5, 6 |
| cut order | cut the star with most leaves first (tie: by the code of the rest); building runs it backwards | |
| position | a tree, the stars already placed, and their numbers | tree A with the edge 1–7 |
| move | the number of the next star's centre, its leaves' numbers, and which leaf gets which | centre 6, leaf 3 |
| move description | a move said relative to the ends of the blocks of free numbers or owed lengths, so it means something in any tree | "centre at the top of the top free block" |
| features | 100 bounded facts about a position (capped sizes, remainders, shape near the joint, a few facts about the next stars) | "number of owed blocks" |
| rule, book | "if these features, then this move description"; the book is a decision tree of them | |

## 1. The table

All trees to 12 nodes, every position reachable by moves that can be finished ([`rulebook.cpp`](rulebook.cpp)); 65,902 positions at 12 nodes.
The cut order fails on 1 tree of 235 at 11 nodes and 5 of 551 at 12 (another order may serve them; not tried). The move descriptions express no
winning move in 4% of positions at 11 and 12 nodes; those are left out of the learning.

## 2. Rules needed per size (learned to 8, then extended one size at a time)

| nodes | new position types | book wrong on them, before adding rules | trees it builds unseen | new rules | total |
|---|---|---|---|---|---|
| 9 | 890 | 400 | 22 of 47 | 226 | 355 |
| 10 | 3,816 | 1,726 | 34 of 106 | 1,016 | 1,371 |
| 11 | 10,893 | 4,501 | 115 of 235 | 3,046 | 4,417 |
| 12 | 41,536 | 21,091 | 168 of 551 | 11,924 | 16,341 |

Three rounds of features (34, 80, 100), to 11 nodes: total rules 3,596, 3,928, 4,417; leaves with rows the features cannot separate 972, 297, 154.
Merging sibling rules (distilling) removed none. The learner is greedy, so the rule counts are upper figures, not the least possible.
A fresh book on all sizes to 12 has 13,045 rules and, played without backtracking, still builds only 340 of the 551 trees it was learned on.
Without backtracking it builds 7 of 100 random trees at 16 nodes and none of 100 at 20.

## 3. The pair

`python3 check.py` (second program, from the definitions). Trees, as edges: A `0-1 0-2 0-3 1-4 1-5 2-6 2-7 4-8 6-9`, B `0-1 0-2 0-3 1-4 1-5 2-6 3-7 4-8 6-9`.
Placed: the edge 6–9 in A, 4–8 in B, numbered 1 (joint) and 7. The next star has one leaf in both. Moves that can be finished (centre, leaf):
A (6, 3) and (6, 5); B (9, 2). None shared. This is under the slicing rule and this cut order. All 100 features agree, so no book over them can serve both.

## 4. Own lead: the book as a search guide. **It adds nothing over one line.**

Backtracking, 2,000 moves, 100 random recursive trees per size, book learned to 12 nodes:

| nodes | random order | the book's move first | longest new lengths first | longest, then the book's move |
|---|---|---|---|---|
| 16 | 25 | 80 | 89 | 86 |
| 20 | 8 | 61 | 73 | 69 |
| 24 | 0 | 47 | 55 | 52 |
| 30 | 0 | 14 | 18 | 19 |
| 36 | 0 | 4 | 8 | 7 |

The book beats random order by far, and the control shows why that is no news: trying the longest lengths first does as well or better.

## 5. Commands and limits

`g++ -O2 -fopenmp -std=c++17 -o rulebook rulebook.cpp && ./rulebook 11 12 100` (about two minutes on 4 threads; `FEATURES=34|80|100`, `DUMP=file` for the table).
13 nodes and random trees with a full solver were not run. The star-slicing solver notes were not in the branch, so this is its own program;
the rule used is the last line of [`../stardebt/RECEIPTS.md`](../stardebt/RECEIPTS.md), and the cut order here is fixed, not chosen per tree.
