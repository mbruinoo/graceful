# Odd ideas: cheap tests first (started 30 Dec 2026, after the author's compression idea)

**Why this page.** The author asked what kept us from trying compression earlier. Our habits: a unit needs a named missing step before it starts; labellings were used to test a rule we already had, never looked at as data on their own; and we begin
from the literature. Each is sound for a unit and bad for a hunch. **The habit added:** an odd idea gets a pilot of at most 15 minutes with no brief, no missing step and no literature search. It must produce a number or a picture. Only a pilot that shows something becomes a unit,
and then the usual rules apply. At least one a day, taken from fields that are not graph theory. Results go here, dead ones too.

| idea | from | pilot | state |
|---|---|---|---|
| Choose one labelling per tree so the pile compresses best (the author) | information theory | 8.62 bits per tree at 10 nodes, random 22.58, floor 6.73 | done: chosen excess stays about 2 bits per tree from 7 to 14 nodes (Observation); no clearly new phrase ([write-up](../src/compress/WRITEUP.md)) |
| The tree with the fewest labellings is the hardest | adversary | star 2, then caterpillars, to 10 nodes: the *easiest* trees have the fewest. Already in the literature we read | dead |
| Melt and freeze | metallurgy | below, §1 | Observation; used in §2 |
| Breed small programs | evolution | below, §2 | Observation; goes on |
| Micro models that grow a tree leaf by leaf (the author) | machine learning | below, §3 | Observation; goes on |
| Signed counts | physics, algebra | below, §4 | two versions Fail, the rest open and weak |

# Pilots run live with the author, 30 Dec 2026 (all Observations)

**Common game (§2, §3).** Number 0 on a start node. A move gives a free node beside a numbered node a free number, so that the edge has an unused length. Moves are never undone. A tree counts as labelled if **some** start node works, so there are n tries: totals flatter everybody.
"No judgement" (first legal move) labels 1 of 1,301 trees at 13 nodes. Names of nodes are shuffled: ties matter ("longest edge first" went from 547 to 878 of 1,301 by renaming alone).

## 1. Melt and freeze ([`melt.cpp`](../src/compress/melt.cpp), [`melt_stats.py`](../src/compress/melt_stats.py), [picture](../figures/melt_outward.png))
How far out a node's number lies (0 middle, 1 an end), averaged. Share of the spread within a tree explained by number of neighbours / closeness to the centre / both: 0.85 / 0.68 / 0.92 (60 random trees, 24 nodes, frozen labellings);
0.87 / 0.77 / 0.93 (every labelling of 105 of the 106 trees on 10 nodes, the star left out). Among nodes with 2 neighbours the correlation with closeness is 0.86 and 0.83. Which node settles first is the number of neighbours only.

## 2. Bred formulas ([`breed.cpp`](../src/compress/breed.cpp), [GIF](../figures/bred_rule.gif), [chart](../figures/bred_players.png))
Bred on the 551 trees of 12 nodes; the other sizes unseen (random recursive trees from 16 nodes on).

| player | 13 (1,301) | 16 (400) | 20 (400) | 25 (400) | 30 (400) | 40 (300) | 50 (200) |
|---|---|---|---|---|---|---|---|
| longest edge first | 894 | 215 | 171 | 99 | 74 | 25 | 8 |
| length + longest − below | 1,212 | 282 | 229 | 202 | 140 | 69 | 32 |
| bred: length + longest − below + below × (up + leaf × longest) | 1,261 | 355 | 331 | 274 | 216 | 112 | 39 |
| bred: longest × (length × (length − below) + longest + 1.75 + parentleft − number + leaf) | 1,274 | 366 | 304 | 233 | 176 | 57 | 34 |
| network of 14 weights, blind | 1,050 | 300 | 252 | 230 | 188 | 94 | 52 |
| the same, ties by smallest branch | 1,186 | 293 | 265 | 225 | 203 | 104 | 60 |
| network of 14 weights, sees the tree | 839 | 194 | 137 | 99 | 54 | 18 | 6 |
| network of 96 weights, sees the tree | 1,059 | 250 | 177 | 131 | 66 | 30 | 14 |

*longest*: 1 if the length is the longest unused; *below*: share of the tree in the branch being entered; *up*: the new number is larger than its parent's. In words: **use the longest unused edge, and enter the smallest branch first; when the number goes up, any branch will do.**
Second program ([`check_bred2.py`](../src/compress/check_bred2.py), random ties): 106 of 106 and 233 of 235 trees at 10 and 11 nodes. Control (random formulas, no breeding): 539 of 551 against 546 on the breeding size, so most of the gain is in the game's features, not in evolution.

## 3. Micro models ([`micro.cpp`](../src/compress/micro.cpp), [`micro_train.py`](../src/compress/micro_train.py))
12,003 positions on trees of 10 nodes; the teacher marks moves that an exact solver can still finish (none given up). In play a model sees the features only, never a labelling. Blind: nothing about the part still to come. Fooled control: marks shuffled.
Picks a finishable move: sees the tree 0.895, blind 0.887, 96 weights 0.908, fooled 0.414 = blind luck 0.414. Weights of the blind model (scaled): longest +1.31, length +0.92, far out +0.71, parent far out +0.38, everything else under 0.13.
**The blind model beats the seeing one at every size.** Not explained; the seeing one likes parents with many children still open (+0.60), which may be the harm.

## 4. Signed counts ([`odd_ideas.py`](../src/compress/odd_ideas.py), [`signs2.py`](../src/compress/signs2.py))
Weights read off the drawing, 5 to 10 nodes. Crossings, starts and crossings + nestings, each mod 4, are never zero there, but the totals follow no pattern and by chance alone a zero is rare at these sizes. "Numbers times degree squared mod 2" is the plain count in disguise: its parity is that of the sum of the lengths.

## 5. The bred rule with ties settled at random ([`ties.cpp`](../src/compress/ties.cpp), [`misses.py`](../src/compress/misses.py), [picture](../figures/bred_misses.png))
The counts in §2 settle each tie once. Here one try = a random start node and random ties; every success is re-checked in the program. Rule 0: longest edge first. Rule 1: and smallest branch first. Rule 2: the bred rule (branch size ignored when the number goes up, and for a leaf at the longest unused length).

| trees | tries each | rule 0: labelled, chance of one try | rule 1 | rule 2 |
|---|---|---|---|---|
| all at 13 (1,301) | 1,000 | 1,301, 0.180 | 1,232, 0.471 | 1,301, 0.437 |
| all at 14 (3,159) | 400, misses 40,000 | 3,159, 0.152 | 2,943, 0.420 | **3,158**, 0.384 |
| all at 15 (7,741) | same | 7,741, 0.128 | 7,048, 0.372 | **7,739**, 0.336 |
| all at 16 (19,320) | same | 19,320, 0.110 | 17,209, 0.330 | **19,317**, 0.295 |
| 100 random at 50 | 1,000 | 74, 0.0015 | 56, 0.0060 | 99, 0.0068 |
| 100 random at 70 | 1,000 | 21, 0.0003 | 45, 0.0016 | 83, 0.0023 |
| 100 random at 100 | 1,000 | 2, 0.0000 | 19, 0.0004 | 47, 0.0007 |

Rule 2 also labels spiders 3x3, 5x2, 7x2, 9x2, 5x4, 8x3, 10x5, 4x12 (legs x nodes per leg) and complete binary trees on 15, 31, 63 nodes (200,000 tries); so does rule 0.
**Misses of rule 2** (sampling, not exhaustive): 14 nodes, a node joined to a star with 5 leaves, a star with 4 leaves and a leg of 2 (first written here, wrongly, as two equal stars); the same with one and with two more leaves at the middle (15, 16); spiders with legs 3,3,3,3,2 (15), 3,3,3,3,3 and 3,3,3,3,2,1 (16). Later work ([`BRED_RULE.md`](../src/compress/BRED_RULE.md)) confirmed these misses exhaustively, but to 20 nodes there are 75, not all from these two seeds, and 36 have no two equal branches. **Wording of rule 2, corrected:** the code also puts a leaf going up first.
**Relation to Conjecture B** (Horton 2003): a play in which the longest unused length can always be placed is a growth placement. Rule 2 falls back to shorter lengths when it cannot; how often a success needs that was not counted.

Follow-up (30 Dec): exhaustive results, one-exception finding and corrections in [BRED_RULE.md](../src/compress/BRED_RULE.md).
