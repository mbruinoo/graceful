# Rules for every size: what is still alive (1 January 2027)

Brief: [rules stocktake](briefs/2027-01-01_rules_stocktake.md). One Sonnet session, not refereed. Programs: [`src/rules/`](../src/rules). Numbers below are nodes.

## Result first

* **The attempt does not end: two rules are alive with a stated missing step**, R* (a leaf can be kept possible, root on 0) and Conjecture B (growth placements). A third, a counting rule tried here, survives testing but has no step at all.
* **Nothing new was killed among the first two** at larger awkward trees (up to 37 nodes, one SAT program; limits below).
* **The natural step for R sticks at 6 nodes.** "Take a ready labelling of the smaller tree and put one leaf back" Fails on the tree below: R holds there, but none of its ready labellings lets the one permitted leaf come off. Such trees number 1, 3, 6, 15, 18, 28 at 6 to 11 nodes. So a proof of R has to pick its labelling some other way at these.
* **Counting.** "Every tree has a leaf whose removal does not raise the number of graceful labellings" is an **Observation** for all trees to 15 nodes. It would give the conjecture. Counted as drawings (symmetric copies once) it **Fails** at 8 nodes.

![the smallest tree where the leaf-by-leaf step sticks, and its three ready labellings](../figures/rules_stocktake.png)

([script](../src/figs/rules_stocktake.py); it re-checks the labellings.)

## 1. The table

"v" is a chosen root, numbered 0. "Add a leaf" says what the induction would have to do.

### Alive

| rule, one sentence | checked to | how a leaf is added | exact step missing |
|---|---|---|---|
| **R\*** (and W3, which it implies): with v of 3 or more neighbours on 0, some graceful labelling has room for a new leaf on any chosen non-leaf p | R 20, W3 21, samples to 110 ([§38](../README.md#38-the-current-candidates-w3-r-and-the-legs-first-order)) | insert the leaf at that place; a leaf on v or p never lowers the number of ready labellings (Proved) | R for a leaf on a node that keeps another branch; some tip comes off alone when all leaves off v sit on nodes of degree 2 ("A and B", §38) |
| **MathWorld leaf extension, E, PD**: same idea, v of largest degree or not pinned; every leaf (or every node) is served | E 18 (two exceptions at 9 and 11), PD 18, extension 22 as reported ([§32](../README.md#32-the-zigzag-trap-no-tower-of-leaves-and-pairs), [§38](../README.md#38-the-current-candidates-w3-r-and-the-legs-first-order)) | as above | same as R; no separate step |
| **Conjecture B** (Horton; path-decreasing; three-run form): edges can be placed longest first, each on a fresh node | 29 (Horton), 26 three-run ([§4](../README.md#4-evidence), [§11](../README.md#11-blocks-and-holes-how-little-freedom-a-growth-placement-needs)) | glue at a node that can carry 1 ("anchor"); leaf rule Proved ([§7](../README.md#7-trying-to-prove-conjecture-b-by-induction-what-was-tried-where-it-breaks)) | make anchors at inner nodes from smaller trees |
| **A node can take 0**: every node of 3 or more neighbours (Van Bussel: all nodes outside one two-star family) | 26 and 25 ([`exhaust`](../src/exhaust/WRITEUP.md)) | leaf on the node that holds 0: free | keep 0 on p after adding a leaf elsewhere |
| **Levels**: a labelling with 2 levels (gracious, a conjecture in print), or 3 with a chosen leaf removable | 16 ([three levels](three_levels_27dec.md), [walls](walls_dimensions_26dec.md)) | none found | no step; bounded repair grows (3 to 8 moves) |
| **Slots** (at most 3 edges per node only): from some size the root takes every number balance allows | 21, samples 26 ([§41](../README.md#41-which-slots-the-balance-rule)) | joining rule | joining needs one more marked node than it returns; not all trees |
| **Jumps and slides** (Kotzig's conjecture, Conjecture A): all labellings are connected by small moves | 14 ([§3](../README.md#3-conjectures)) | none: moves keep the number of nodes | no route from smaller trees |
| **Mod k**: every tree is k-gracious | Proved to k = 7 ([§45](../README.md#45-every-tree-is-graceful-modulo-6-and-modulo-7)) | pieces cut and put back | a finite check per k; does not reach exact |
| **Counting** (new here): some leaf y has N(T) ≥ N(T − y), N = number of graceful labellings | 15, all trees (here) | would be automatic | the whole inequality: no injection is known to us |

### Dead (smallest counterexample)

| group | rules | dies at |
|---|---|---|
| a stronger property of every node | every node an anchor; anchor leaf always exists; degree 4 forces anchor | 6; 10; 24 ([§7](../README.md#7-trying-to-prove-conjecture-b-by-induction-what-was-tried-where-it-breaks)) |
| one labelling serving every leaf | par-universal; universal; last-leaf-always (LAST(2)); rule M | 12; 16; 22; 29 ([§27 to §29](../README.md#28-twins-a-leaf-that-comes-off-cleanly-can-be-doubled-in-place), [`bigpar`](../src/bigpar/WRITEUP.md), [`mine`](../src/mine/WRITEUP.md)) |
| any hypothesis with a frozen step (smaller labelling, add a leaf or pair, v stays) | all of them | Proved impossible, on paths and three-leg spiders ([§32](../README.md#32-the-zigzag-trap-no-tower-of-leaves-and-pairs)) |
| R strengthened | R* with a gap under all arcs; one labelling ready at all inner nodes; ready and any other leaf comes off | 6; 7; 11 ([§38](../README.md#38-the-current-candidates-w3-r-and-the-legs-first-order)) |
| a node near an end | within 1 of an end; farthest leaf near the other end; a few arcs not over the gap; within 3 of an end or gap | 15; 8; 15; 11 ([near end](near_end_28dec.md), [§44](../README.md#44-graceful-trees-obtained-by-joining-at-a-chosen-node)) |
| cut into a piece with a gap and join | any such step for near-end rules | 9: four legs of 2 nodes ([near end](near_end_28dec.md)) |
| two levels with a removable leaf; one labelling serving all nodes | | 7; 6 ([walls](walls_dimensions_26dec.md), [three levels](three_levels_27dec.md)) |
| building games and greedy orders | star slicing with length 1 kept; longest first; the bred rule | 16; 10; 14 ([board](star_cutting_board.md), [odd ideas](odd_ideas.md)) |
| a few moves from an easier tree; fixed reserve | | the number of moves or the reserve grows ([dead ideas](dead_ideas_audit.md), [reserve](../src/reserve/REPORT.md)) |
| counting, other forms | drawings; growth placements (N or drawings); every leaf instead of some | 8; 7; 6 (here) |

The full list of failures with their sources is the [dead ideas audit](dead_ideas_audit.md); this table groups them and does not repeat all of it.

## 2. What killed most of them

Three things, in our reading of the sources (not a count). **Long bare paths** kill every rule that keeps the old labelling and adds a leaf: paths and thin spiders have only zigzag-like labellings, and once left they cannot be re-entered (§32, Proved). **Several small equal branches at one node** (legs of 2, stars of stars) kill rules that need a gap under all arcs or one cut into two good pieces: such trees have no α-labelling. **Asking one labelling to serve every choice** dies by 6 to 16 nodes. Parity mattered for reserve methods and hardly elsewhere; stars themselves are easy. A new rule must choose its labelling afresh at each size, survive paths, and not need a gap under all arcs.

## 3. The best three, and the attempts to kill them

Ranked by how near the missing step is.

1. **R\*.** The order of building is Proved (legs first, leaves last), as are several cases of "a ready labelling survives". Missing: the ready labelling itself after an inner leaf.
2. **Conjecture B.** One precise lemma missing (inner anchors), with no idea for it since [§7](../README.md#7-trying-to-prove-conjecture-b-by-induction-what-was-tried-where-it-breaks).
3. **Counting.** No step; listed because a count that only goes up was asked for and this one survives. The "a node can take 0" row is at least as near; it was not re-tested here because it is already exhaustive to 25.

Expected results, written first: [`expected.md`](../src/rules/expected.md).

**R\*** (`sat.py R`). Equal legs, combs, binary trees, stars on a path or round a centre, 15 to 37 nodes; v of 3 or more neighbours, p inner. 372 requests (v, p) asked and found, none refuted; 10 not settled within 80 s each; many requests in the larger trees not asked, and nothing was settled for 5 or 8 stars of that shape at 31 and 33 nodes. E3's "nearly every request found" held only where the search finished. Exhaustive ranges are the repository's (to 20, 21), not re-run.

**Conjecture B** (`sat.py B`). The same trees: 396 roots found; 6 roots have no growth placement, all leg ends of three-leg spiders (3 × 8 and 3 × 12 nodes), so each tree still has one from other roots. A kill would need a tree with none; none seen.

**Counting** (`count.cpp`, all trees; `countone.cpp`, families).

| nodes | trees | least over trees of the best leaf's N(T)/N(T − y): labellings | trees where no leaf works: drawings | same, growth placements counted as labellings |
|---|---|---|---|---|
| 8 | 23 | 1.23 | 2 | 0 |
| 10 | 106 | 2.10 | 7 | 1 |
| 12 | 551 | 2.05 | 7 | 0 |
| 13 | 1,301 | 2.41 | 10 | 2 |
| 14 | 3,159 | 2.89 | 12 | 1 |
| 15 | 7,741 | 2.58 | not re-read | 0 |

* Smallest failure for drawings: `(((()()))(()()))`, 8 nodes: 16 drawings, each one-leaf-smaller tree 22 (checked by a second program).
* Families to 17 nodes (equal legs, combs, binary, brooms, stars round a centre, two busy nodes): 39 of 55 finished, each best ratio at least 2.4; 16 ran out of time. As expected for E2, except that the smallest ratios are **paths**, not stars.
* So the tightest case seen is the path, where the rule says the number of graceful labellings of paths never goes down as the path grows. Our path counts run 296, 648, 1,328, 3,200, 9,912, 25,592 (10 to 15 nodes). Whether that monotonicity is proved in print was not searched.
* Where it sticks by hand: putting a leaf on the opposite end of the line turns a labelling of T − y with p on an end into one of T, and that is all we have. Labellings with p inside have no partner. No literature search was made for the counting rule.

## 4. The step for R, on the smallest interesting tree (own lead)

Tree: v with a leg of 2 nodes (ending in z), a leaf, and p, which has one child. The new leaf y goes on p. To step from a smaller tree we may remove only z (removing the leaf on v leaves v with 2 neighbours; removing p's child makes p a leaf, where R is not claimed). R holds: three labellings have room for y. In none does z come off alone (picture; `stick.py` lists them).

So the sticking point is not "y does not fit" but "no ready labelling comes from the smaller tree by one leaf". Counted over all rooted trees: 1, 3, 6, 15, 18, 28 requests at 6 to 11 nodes (of 4, 18, 63, 204, 635, 1,936) are reached by no single-leaf step. Not tried: two-leaf steps, which §28 suggests may repair some.

## Words

| word | plain meaning | small example |
|---|---|---|
| ready at p | a new leaf can be put on p: numbers above its place move up one, and the result is graceful ([glossary](../GLOSSARY.md#ready)) | picture: y goes in |
| comes off alone | delete the leaf, close its number, still graceful ([glossary](../GLOSSARY.md#comes-off-alone)) | z never does above |
| request | a rooted tree with v and a marked node p | the tree in the picture |
| drawing | a labelling with identical copies (swapped leaves or branches) counted once | a star has 2 |
| N(T) | number of graceful labellings, copies counted separately | path of 3 nodes: 4 |
| anchor | a node that can carry 1 in a growth placement | an end of the top edge |
| tree names | brackets, v outermost, [ ] marks p | `((())()[()])`: the picture's tree |

## Run

From `src/rules`, binaries built outside the repository (`g++ -O2 -std=c++17`).

* `LAB=1 ./count 15` and `./count 15` (about 5 min each at 15; 25 s to 14).
* `python3 families.py 13 17 | ./countone 30`
* `BUDGET=250 python3 sat.py R 80 <families>`, `python3 sat.py B 15` (python-sat). Times are wall-clock, so how many requests are reached varies between runs.
* `python3 stick.py 11` (about 2 min to 10, several to 11).
