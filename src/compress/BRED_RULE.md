# The bred rule and its misses (30 Dec 2026)

**Found.** Every tree on up to 20 nodes (all 823,065 at 20) gets a [graceful labelling](../../GLOSSARY.md#graceful-labelling) from the [bred rule](../../GLOSSARY.md#bred-rule) with **at most one move outside the rule** (Observation). With no exception the rule misses no tree to 13 nodes, then 1, 2, 3, 2, 11, 14, 42 trees at 14 to 20 nodes,
under every start node and every way of settling ties (exhaustive; the 75 missed trees checked by two programs). No state that stays bounded as trees grow was found, so this is not yet an induction.

![the smallest missed tree, labelled with one exception](../../figures/bred_exception.png)

## Words
| word | meaning | example |
|---|---|---|
| play | start with 0 on one node; repeatedly give a free node next to a numbered one a free number, making an unused length; nothing is undone | |
| up, down | the new number is larger, smaller than its neighbour's | 0 then 13: up |
| branch size | the number of nodes in the part of the tree the move steps into | a leaf has size 1 |
| the rule | use the longest unused length that fits. Then, in order: a leaf going up; otherwise any move up or a leaf going down; otherwise down into the smallest branch. If the longest unused length does not fit: prefer a long length, taking off the branch size for a move down | |
| exception | one move, at the longest length that fits, that the rule would not allow | the orange edge above |
| growth placement | a play that always uses the longest unused length (README §2) | |

**A correction to the wording so far.** "Smallest branch first, but going up any branch will do" leaves out that the code puts a leaf going up first and lets a leaf going down tie with the moves up. Without that clause the rule is worse: 12, 24, 96 trees missed at 13, 14, 16 nodes.
The smallest miss was described as two stars of 5 leaves; it is a star with 5 leaves and a star with 4.

## 1. The misses (`bredx.cpp`, `./bredx miss bred`; second program `check_miss.py`; list in `bred_misses.txt`)
| nodes | 4 to 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|
| trees missed | 0 | 1 | 2 | 3 | 2 | 11 | 14 | 42 |

They do **not** all grow from two seeds: 36 of the 75 have no two equal branches (other than single leaves) at any node, for instance the 17-node tree with branches of 5 and 4 leaves and a path of 2 (`desc.py`). Every one needs exactly one exception, always a move **down** (`./bredx violate`, one program for the kind of move; `check_miss.py` confirms one is enough).
What the exception is varies: a leaf although a leaf up was there, or a larger branch although a smaller one, a leaf or an upward move was there.

## 2. Growth placements
| trees missed | 10 | 13 | 14 | 16 |
|---|---|---|---|---|
| the rule, never a shorter length | 1 | 41 | 178 | 2,286 |
| any move, never a shorter length (Conjecture B, Horton) | 0 | 0 | 0 | 0 |

So the rule needs its fall-back to shorter lengths. On 200 random trees of 30 nodes about 1 in 80 of its successful tries is a growth placement; of 50 nodes, none seen.

## 3. A clause for equal branches ("bundle")
A move down into a branch that has an equal free sister ties with the moves up. Misses: 1, 1, 1, 2, 5, 7 at 14 to 19 (against 1, 2, 3, 2, 11, 14), and no new ones to 18 (checked against the lists). It does **not** remove the misses. It is not the Bell and Cummins bundle, which numbers the sisters together; that was not coded.

## 4. Starts and ties
Chance that one try succeeds, by start node (random ties):

| start | 16 nodes (all trees) | 30 (random) | 50 (random) |
|---|---|---|---|
| anywhere | 0.30 | 0.066 | 0.015 |
| end of a longest path | 0.46 | 0.089 | 0.017 |
| neighbour of that end | 0.47 | 0.100 | 0.020 |
| centre | 0.13 | 0.044 | 0.013 |

**One fixed settling does not scale.** Best of 660 (5 starts, two tie orders out of 12): 1,970 of 3,159 trees at 14, 9,906 of 19,320 at 16, then 36, 10, 3 of 200 random trees at 30, 50, 100. All 660 together: 3,089 at 14, 176, 137, 51 of 200. Best at small sizes: start at or next to the end of a longest path, prefer down, then the larger branch.

With random ties (1,000 tries, 200 random trees of 30, 50, 100 nodes) the rule labels 200, 200, 161; any move at the longest length that fits: 200, 191, 71. These are uniformly random labelled trees, not the trees of the table in [odd ideas](../../notes/odd_ideas.md), so the counts differ.

## 5. The state during a successful play (`./bredx state`)
Most blocks seen during a play; for each tree the smallest such figure over up to 20 successful plays; mean (worst).

| nodes | 16 | 19 | 30 | 50 | 70 | 100 |
|---|---|---|---|---|---|---|
| unused lengths | 1.2 (2) | 1.4 (4) | 1.8 (2) | 2.2 (3) | 2.7 (3) | 3.5 (6) |
| free numbers | 1.6 (4) | 1.8 (5) | 2.4 (3) | 3.2 (4) | 3.9 (5) | 5.1 (9) |
| numbers of waiting nodes | 1.8 (3) | 1.9 (4) | 2.0 (3) | 2.5 (3) | 2.9 (4) | 3.4 (5) |

Small, but growing with size. At 70 and 100 successful plays are rare, so the minimum is over few plays and reads high.

## What this leaves
The missing step is still missing: nothing found that stays true and does not grow, and no fixed settling of ties. The new lead is the single exception: **does every tree label with at most one (or a bounded number of) exceptions?** Not tested above 20 nodes, where an exhaustive search of one tree is costly.
**Prior work searched** (web, short): randomised backtracking and local search for graceful trees (Aldred and McKay; Fang, arXiv 1003.3045; Horton) were found; no longest-length-first rule with a branch-size preference was seen. Horton's thesis is unread.
