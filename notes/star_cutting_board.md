# Star cutting: the shared board (all sessions on this idea read it first and add to it)

One line per fact: what, range, which rule, who. A fact here is **unrefereed** unless it says Proved. Correct a line in place; do not delete, strike it and say why. The idea is the author's.

## One vocabulary
| name | meaning |
|---|---|
| S | in the chosen order, each cut star's leaves have consecutive numbers, and the lengths left form at most two blocks |
| S+ | S, and each star's leaves and joint are all above or all below its centre |
| +1 | the edge of length 1 is still in the rest after every cut |
| zero-debt cut | a cut whose rest is a complete smaller problem (exact numbers) or complete sets of remainders (mod k) |

## Facts
| fact | range | rule | from |
|---|---|---|---|
| some order works for every tree | to 16 nodes; 31 of 34 awkward trees of 21 to 60 nodes, 3 timed out | S | star slicing |
| some order works for every tree | to 13 nodes | S+ | rulebook, own program |
| every order works | Fails at 11 nodes (1 tree of 235) | S | star slicing |
| always cut most leaves / fewest leaves / joint of least degree | Fails at 11 / 14 / 14 | S | star slicing |
| always cut at the joint of most degree, best tie | no failure to 16 | S | star slicing |
| some order works with +1 | to 15 nodes; **Fails** at 16 (1 tree of 19,320; second program agrees) | S | star slicing |
| some order works, and length 1 or the longest length stays | to 16 nodes; **Fails** at 29 (centre, two 3-leaf stars joined to it, four through a node; all orders; two programs; S holds there) | S | star slicing |
| the same one of length 1 / longest can stay throughout | to 16 nodes; at 24 (1 direct + 4 through a node, 4 leaves each) only the longest can | S | star slicing |
| checked: the two 16-node trees under "three blocks and touch an end" fail together, pass alone | confirmed | S | star slicing |
| checked: "three blocks of numbers, waiting numbers in two" | no failure to 16, exhaustive (`src/stardebt/board_check.py num3,wait2 4 16`) | S | star slicing |
| some order works on spiders with all legs of 3 edges | 3 to 10 legs; 11, 12 undecided | S+ | star slicing |
| some order works with +1 | **Fails** at 12 (`0-1 0-2 0-3 1-4 1-5 2-6 2-7 3-8 3-9 4-10 5-11`; four trees at 13); two programs, exhaustive. The same trees build under S with +1 | S+ | rulebook |
| longest lengths first, no backtracking, best order | builds 171 of 235, 391 of 551, 927 of 1,301 at 11, 12, 13 | S+ | rulebook |
| longest lengths first, ties chosen well, best order | misses 0 trees to 9 nodes, then 2, 6, 21, 53 at 10 to 13 ([list](../src/rulebook/misses/longest_first_S.txt)); S+: [list](../src/rulebook/misses/longest_first_Splus.txt). Three or more equal branches at one node: 39 of the 53 (all 13-node trees: 667 of 1,301) | S | rulebook |
| the numbers and lengths so far do not decide the next move | pair at 10 nodes, fixed order | S+ | rulebook |
| a piece of 2k edges at one node is a zero-debt cut mod k (unrefereed, one program, `src/gracious/rooted.py`: every shape) | k = 3 to 7; 3k edges too for k = 4, 5 | mod k | payback |
| a piece of k edges at one node is **not** always one (unrefereed) | fails for k = 4, 5, 7 to 10 (root with two children carrying only leaves); none fails for k = 3, 6 | mod k | payback |
| zero-debt pieces cut at up to 3 nodes, plus relabelling the node next to a cut, serve every large tree (unrefereed reproduction of the Classical theorems; one program, `src/gracious/close3.py`) | k = 2, 3, 4, 5; most edges in a piece 4, 6, 12, 20 (caps tried, not minima) | mod k | payback |
| every tree is 6-gracious: certificate of 2301 pieces at up to 3 nodes (with repair), checked by a second program; **unrefereed** (`src/gracious/WRITEUP.md`, round 4) | pieces to 30 edges | mod k | payback |
| 2k+1 compatible equal-size branches over a rest with k edges are a zero-debt cut | Classical (Bell, Cummins 2019, Thm 3.1; joined by an edge each, rest k − 1 edges on a stem: Thm 3.3, weaker conditions on the branches) | exact | [notes](papers_read_12_graceful_pairings.md) |
| **a test for dead positions, free to use as a cut-off**: every unused length must still fit between a free number and a free or waiting number (necessary; catches 86–89% of dead positions in random play at 11 to 14 nodes). Of the unbuilt part, only "children still open at the parent" helped a 14-weight player | [micro unit](../src/compress/MICRO.md) | any numbering | micro models (the author's idea) |
| joining rules, copies and known families used together from bricks of at most 9 nodes build every tree to 12 nodes, all but one at 13, 97.7% at 16 (Observation, one program) | [toolbox](../src/toolbox/WRITEUP.md) | exact | helm |
| an edge between two non-leaf nodes can be the longest, except by the odd-even law and two shapes of diameter at most 5 (Observation, exhaustive to 14 nodes, one program for the "no" answers; random trees to 37 nodes) | [longest edge](../src/zeronode/WRITEUP.md) | exact | helm |

## One synthesis, separate checks (the author, 30 Dec 2026)
Finding and compiling happen in **one** place: this board, kept by the rulebook session, with **one** list of rules. No second rulebook, and no more large learned books: the first did not level off.
The one question: **what is the least that must be remembered between cuts?** For a rest, write down its *state* (blocks of lengths, where the joint sits, blocks of free numbers, and something bounded about the part still to build), and ask
whether every rest can always reach a state on a short list. A rule enters the list only as: state before, move, state after.
* Rulebook session: finds and compiles. Star-slicing session: after its write-up, **checks** entries with its own exact solver; it finds nothing new on its own.
* Payback session: supplies zero-debt cuts (rules whose state after is "nothing owed").

## Kept separate on purpose
Each finding gets a second program by someone who has not seen the first. Share facts, definitions, tree lists and tables here; do not copy the other session's checking code when you are the check.

## The list of states (rulebook session; every row unrefereed, one program: `src/rulebook/state.cpp`)

Each row asks: does every tree have a cut order and a numbering obeying S in which **every rest** also satisfies the condition? A yes is **needed** for that state to work, and is **not** an induction:
no row yet says how the state after follows from the state before. So the list has **no rule entry** yet.

**Words.** *Numbers left*: those not on a cut-off node, in the fewest blocks of consecutive numbers. *Waiting joint*: a node of the rest that already carries a number (something was cut from it); its number must be remembered.
*Touch an end*: one block of the lengths left starts at 1 or stops at n − 1.

| state (besides lengths left in at most two blocks) | first break, or range survived | command |
|---|---|---|
| numbers left in one block | Fails at 7 (legs 2, 2, 2) | `./state N1 7` |
| two blocks | Fails at 10 (legs 3, 3, 3) | `./state N2 10` |
| three blocks, lengths touch an end | survives 15; **Fails** at 16, 2 trees (below) | `./state N3E 16` |
| three blocks, at most K waiting joints, lengths touch an end | K = 1 fails at 9, K = 2 at 12, K = 3 at 15, each on a spider | `./state N3EK3 15` |
| three blocks, waiting numbers in one block, lengths touch an end | Fails at 11 (legs 2, 2, 2, 2, 2) | `./state N3EW1 11` |
| three blocks, two waiting blocks, and the waiting numbers in one fixed order (by branch size, or by a meaningless tag: both work, so size is not special) | survives 17 | `./state N3W2O 17` |
| **three blocks, waiting numbers in at most two blocks** | **survives 17** (all 48,629 trees there) | `./state N3W2 17` |
| S+ with three blocks, lengths touching an end | Fails at 12 | `./state N3EP 12` |

* **A limit on the number of waiting joints cannot hold.** Cutting only at ends of longest paths leaves one waiting joint on each long leg of a spider until all legs are shortened. So the waiting numbers must be described as blocks.
* **The two 16-node trees that break "three blocks and touch an end"** (each builds with either condition alone, exhaustive; for the star-slicing session to check):
  `0-1 0-2 0-3 0-4 0-5 1-6 1-7 2-8 2-9 3-10 3-11 4-12 4-13 5-14 5-15` and `0-1 0-2 0-3 0-4 1-5 1-6 5-7 5-8 5-9 6-10 6-11 10-12 10-13 11-14 11-15`.
  So the earlier sentence "length 1 or the longest length stays" and "numbers left in three blocks" do not go together.
* **What the surviving state does not hold:** which waiting joint has which number inside a block, and anything about the part still to build. For unequal branches that is not bounded, so this is not yet a bounded state.
* Random trees of 20, 25, 30 nodes under `N3W2`: found 17, 12, 8 of 20 in 5 s each. The solver also misses large spiders with no condition at all, so a miss means nothing.

## State before, move, state after: the building game (rulebook session; unrefereed)

The first entries that are rules and not only conditions ([`game.cpp`](../src/rulebook/game.cpp); second program [`game_check.py`](../src/rulebook/game_check.py)). No S here: a node is opened and **all** its children are placed at once.

* **State:** the numbers used, the lengths used, and for each node with more to hang: its number and what is known of its branch.
* **Move:** pick one such node; an opponent says how its branch splits (any split that fits what was known); place the children.
* **Known to depth d:** d = 1 the branch's number of nodes; 2 also the sizes of its sub-branches; 3 and 4 one and two levels more. The root is a centroid.
* A win for n nodes is a rule state → move → state that builds **every** tree on n nodes. A win for all n would prove the conjecture.

| known | state limits (blocks of lengths used / numbers used / waiting numbers) | result |
|---|---|---|
| depth 1 | none | lost from 6 nodes |
| depth 2 | none | won to 10, lost at 11 (two 4-leaf stars on one node) |
| depth 3 | 2 / 3 / 2 | won to 15, lost at 16 (two of 3,226 starting descriptions) |
| depth 3 | 1 / 3 / 2, 2 / 2 / 2, 2 / 3 / 1 | lost at 7, 10, 6: **each limit is needed** |
| depth 4 | 2 / 3 / 2 | won to 17, **lost at 18** (`((((()()()()()())))()()()()()()()())` in brackets, root first; one of 55,728 starting descriptions; one program) |

Commands: `BLOCKS="2 3 2" ./game 3 16`. The second program agrees on: depth 1 lost at 6; depth 2 won at 10, lost at 11; depth 3 (2/3/2) won at 8, 9, 10; lost with 1/3/2 at 7 and 2/3/1 at 6.

![the two first lost trees](../figures/game_levels.png)

**Checked by the star-slicing session** ([`game2.cpp`](../src/stardebt/game2.cpp), written from this section's words only). Matches: depth 1 lost at 6; depth 2 won to 10, lost at 11 (two 4-leaf stars);
depth 3 (2/3/2) won to 15, lost at 16 (2 of 3,226); 1/3/2, 2/2/2, 2/3/1 lost at 7, 10, 6; depth 4 won to **15**, and the quoted 18-node description is lost (55,728 descriptions counted).
**Not checked:** depth 4 won at 16 and 17 (did not finish in the time). The richer notes (stems, names) were not checked.

**What this does not give.** The state is bounded in its numbers (blocks), but its knowledge of the unbuilt part grows with the number of waiting nodes, and at small n depth 4 is nearly the whole shape.
The test that matters is whether a fixed depth keeps winning, and so far none does: the first losses are at 6, 11, 16 and 18 nodes for depths 1 to 4. At depth 3 the loss does not go away by widening the number limits (tried 4 blocks of numbers; 3 waiting).
The depth 3 and 4 losers have the same shape, many leaves at the root and one stem with a star at its end. **Next question:** does "depth d, but a single stem is counted by its length" close that family? Not tried.

**From the bred-rule unit (leaf-by-leaf play, not cutting):** blocks of free numbers during successful plays average 1.6, 2.4, 3.2, 5.1 at 16, 30, 50, 100 nodes: small but not bounded in the sample ([`BRED_RULE.md`](../src/compress/BRED_RULE.md) §5).

### The building game with a richer note (30 Dec; `src/rulebook/game.cpp`; block limits 2 lengths / 3 numbers / 2 waiting)

All Observations, unrefereed. "Loses at n" is the first size with a description the player cannot win; "through n" means every
description wins up to n and nothing larger was decided. Depth = how deep the note looks into a branch (see above).

| the note | depth 2 | depth 3 |
|---|---|---|
| child sizes only (before) | loses at 11 | loses at 16 |
| + a stem (run of one-child nodes) is one item, length known | loses at 14 | through 19 |
| + a branch is named: path, star on a stem, caterpillar held by its spine end | loses at 18 | through 19 |
| + the player picks the best start for each tree | loses at 18 | not run |

* Loser at depth 2 with both (18 nodes): `(((())(())()()()())(())(())(())(()))`. Stems alone and names alone (depth 2: 14 and 12) are far
  weaker than both together.
* **The player names the start** (depth 2, both words). Always the middle of a longest path: loses at 17; always a node with most
  neighbours: 15; always the end of a longest path: 14; the centroid (as before): 18. No fixed rule beats the centroid.
  Choosing tree by tree (`ROOT=choice`) rescues the 18-node loser above (3 of its 7 starts win), but at the same size another tree
  loses from every start: two joined nodes, each with four legs of 2 nodes ([picture](../figures/game_loser18.png)). So the freedom
  of start moves the first loss by 0 nodes. One program.
* **What the move depends on.** The player normally picks which waiting node to grow. Take that freedom away and the game is lost much
  sooner (depth 2 / 3): only a largest branch 12 / 12; only a smallest 14 / 14; only the node whose number is nearest an end
  14 / 14; farthest from an end 13 / 13. So the winning strategy does not come from a simple rule of which node to grow.
* Second program (`game_check.py`, STEM, KIND, PICK): agrees on the description count at depth 2, 10 nodes (124, all win), stem-only
  loss at 14, names-only 11 win / 12 lose, largest-only loss at 12. The 18-node losses, the "through 19" and the start rules are one
  program.

## Endings of the building game: one waiting node (helm, 30 Dec 2026; one program, [`ending.cpp`](../src/rulebook/ending.cpp); Observation)

**Question.** One numbered node still waits, with m hidden nodes below it. Is there a set of m free numbers and m unused lengths that finishes **every** branch with the same note (the branch being shown in full afterwards)? If not, that note cannot be safe with one waiting node.
Search limits: numbers in at most 2 blocks within 12 (13) of the waiting node, lengths in at most 2 blocks.

| note | result |
|---|---|
| size only | exists for m = 2, 3, 4; **none** for m = 5 to 8 |
| size and length of the first stem | exists for every note, m to 9 |
| two levels | every note, m to 12 |
| three levels | every note, m to 11 |

**One ending does nearly all of it:** waiting node at 0, numbers 1..m and lengths 1..m free. It fails for a branch exactly when the branch's root cannot be 0 in a graceful labelling. To 12 nodes these are only *two stars on one node, or that on a stem* ([picture](../figures/zero_exceptions.png)): 1, 1, 3, 3, 4, 5, 9 rooted trees at 6 to 12 nodes,
the list in the README (Van Bussel 2004, `D(a,b)` and `D'(a,b,L)`, with our divisor rule; checked there to 15 nodes; that there are no others is Van Bussel's **Conjecture**). So "two stars, a and b leaves, on a stem of L" is the one named brick an ending needs.
**What this does and does not say.** Nothing at the end of a play with one waiting node rules out a fixed note. But that ending *is* the conjecture again, with a chosen node at 0, so it is not progress on a proof by itself. The losses at 11, 16, 18 must come from **several nodes waiting at once**.
**Next question.** Two waiting nodes with branches of m1 and m2 hidden nodes: for which notes is there an all-purpose ending? The known way is separate blocks, which needs all branches but one to have an alpha-labelling with the root at an end; when neither has one, what ending serves?

## The building game: refining the note only where it loses (30 Dec; [`refine.cpp`](../src/rulebook/refine.cpp); Observation, one program)

Start from the plain depth-3 note (child sizes three levels down), block limits 2/3/2, start at the centroid. When a starting description
loses, try one extra fact at a time on the branches it can reach, keep the smallest set that wins, and carry it to larger sizes.
Facts offered, in this order: stem length, branch name, both, one level deeper, deeper + both, whole shape.

| nodes | starting descriptions | lose with the splits carried over | new splits needed | fact used |
|---|---|---|---|---|
| up to 15 | up to 1,584 | 0 | 0 | |
| 16 | 3,226 | 2 | 2 | stem length (branches of 7 and 8 nodes) |
| 17 | 5,119 | 0 | 0 | |
| 18 | 10,122 | 12 | 2 | stem length (branches of 9 nodes) |
| 19 | 16,147 | 9 | 5 | stem length (branches of 5, 6 and 9 nodes) |

* **(1) Does the number fall?** No: 2, 0, 2, 5. Four sizes are too few to call it growing.
* **(2) Same kinds?** Yes so far: all 9 splits are one fact, the length of a branch's first stem. Its one entry is "note the stem",
  which is the stem note above (through 19 at depth 3 with no splits at all). No new kind has appeared.
* **How many nodes wait when a play dies?** Not always two: dead ends at 16 nodes have 1 to 7 waiting nodes, most often 2.
  (This counts every dead position the search visits, including ones good play avoids.)

## The same game, longest length first (README §11's discipline; [`disc.cpp`](../src/rulebook/disc.cpp))

Next edge = the longest unused length, one child at a time, unused numbers in at most 3 runs, a branch shown when its first child is
placed. No memory of lengths. The start must be free (pinned to the centroid it loses at 6 nodes even with the whole tree in view), so
here the player picks the best start for each tree. Observation.

| the note | depth 2 | depth 3 |
|---|---|---|
| plain child sizes | loses at 9 | loses at 11 |
| + stem length and branch name | through 19 | through 19 |
| whole tree in view | through 18 | |

* With plain notes the discipline is **worse** than the general game (9 and 11 against 11 and 16), as expected.
* With stem and name it is **no worse**: at 18 nodes it finishes all 123,867 trees, where the general game at depth 2 lost one.
  (Not a like-for-like comparison: the general game has block limits and a different order of information.)
* Half-finished nodes (shown, with children left): with the whole tree in view 2 are enough to 17 nodes and 1 is not (fails at 11).
  With the plain depth-3 note, allowing any number does not help.
* The double spider that beat depth 2 in the general game at 18 nodes is finished here.
* Second program ([`disc_check.py`](../src/rulebook/disc_check.py)): agrees on plain depth 2 (all of 23 trees at 8 nodes, 2 of 47 lost at 9), plain depth
  3 (10 nodes none, 11 nodes 1 of 235), and stem + name at 11. Larger sizes: see the independent check below.

**Checked by the star-slicing session** ([`disc2.cpp`](../src/stardebt/disc2.cpp), from this section's words; `disc.cpp` not read). Matches: plain depth 2 loses 2 of 47 at 9 (none at 8);
plain depth 3 loses 1 of 235 at 11 (none at 10); stem + name at **both** depths loses nothing through **19** (all 317,955 trees there), so the sizes above are no longer one program;
whole tree in view through 18. So "Larger sizes are one program" is out of date. The half-finished-node counts were not checked.
Rules the words leave open, and what was guessed (the matches support the guesses): (1) a node is chosen, then its children's notes are shown, and one of its children must be placed at once;
(2) every branch mentioned carries size, stem length and name (path / star on a stem / caterpillar by spine end / other), and depth is counted from where the stem ends; (3) the start node is chosen per tree with the whole tree in view and gets number 0; the 3-run limit is checked after every edge.
**Helm, after reading `disc.cpp`:** all three guesses are the rule. The start on 0 loses nothing: the first edge placed is the longest, so it joins 0 and n - 1 and has the start at one end; flip if it is n - 1. The whole tree is seen only to choose the start; from then on the player knows the note of the start node, not the tree.

### Refining from the cheaper note: depth 2 with stems and named branches (30 Dec; `refine.cpp`, `BASE="2 3"`; Observation, one program)

Same method as above, start at the centroid. Facts offered, in this order: leaves in the branch, its height, the child counts of its
children, one level deeper, whole shape.

| nodes | starting descriptions | lose with the splits carried over | new splits | fact used |
|---|---|---|---|---|
| up to 17 | up to 8,675 | 0 (run here for 16 and 17; 2 to 17 in `game.cpp`) | 0 | |
| 18 | 16,391 | 1 | 1 | leaves in the branch (9 nodes) |
| 19 | 26,857 | 2 | 4 | children's child counts (branch of 9 nodes, and the start itself) |
| 20 | 48,570 | 7 (1 not processed: time ran out) | 32 | mostly children's child counts (branches of 7 to 10 nodes); leaves; one level deeper |

After the splits every description wins at 18 and 19 (replayed; 20 not replayed). **New splits per size: 1, 4, 32: growing**, and the
kinds change (leaves, then child counts, then a whole further level). On this note the sign is the discouraging one; on the depth-3
note above (2, 0, 2, 5, all stem length) it was not. 21 nodes does not fit this solver.

### Longest first as the main version: walls, half-finished nodes, simple moves (30 Dec; Observation)

Note: depth 2 with stems and branch names. Three runs of free numbers. Best start per tree.

* **All trees.** Every tree wins through 19 nodes (317,955 at 19). Two programs: `disc.cpp` and
  [`disc2.cpp`](../src/rulebook/disc2.cpp), which shares no code (trees grown leaf by leaf, no mirror symmetry) and agrees at 9, 12,
  14 and 16 to 19.
* **Awkward trees** ([`awkward.py`](../src/rulebook/awkward.py): many copies of few shapes on one centre: leaves, short legs, stars,
  stars on stems, double stars): all 705 at 20 nodes, 1,158 at 23, 2,010 at 26 win; at 29, 2,076 of the first 2,085 win, 9 not decided in 20 s, none lost (run stopped). Weaker than the real game: the opponent may only
  split a branch the way these families allow, so these could hide a loss. One program.
* **Half-finished nodes** (shown, with children left). 1 is not enough (lost at 10), 2 is not enough (lost at 19: three 5-leaf stars on
  one node), **3 is enough through 19**. So the need grew once: 2 up to 18, 3 at 19. Bounded or not is open.
* **Runs.** Two are not enough (lost at 13), one is not (9). Three are used.
* **A move that always works?** "The new number ends a run of free numbers" fails at 9; "at most 1 in from an end" fails at 18;
  "at most 2 in from an end of some run" still wins at 19. The margin needed grows with the size, so this is no rule for all sizes.
  Fixed choices of the run (always the longest) fail at 9. No sentence of the form "from here, always do this" was found.

![one real play](../figures/disc_play.png)

### Lead for after the Thursday reset (30 Dec; longest-first game; from runs already made, no new ones)

1. Half-finished nodes: 1 fails at 10 (three 2-leaf stars on one node), 2 fails at 19 (three 5-leaf stars on one node); 3 wins at 19.
2. The 19-node tree wins with 2 when the opponent may only answer as trees made of equal stars do (tried 3 to 7 stars, to 28 nodes). So the tree alone does not force 3; what the note hides at the chosen start seems to (not proved).
3. Margin from a run end: 0 fails at 9 (four legs of 2 nodes), 1 fails at 18 (a long stem to two legs, beside a node with leaves), 2 wins at 19. These are other shapes than the stars: two separate growths.
4. So "more or bigger equal stars force it up without limit" has no support yet. First test: the three-equal-stars trees at 22 and 25 nodes in the **full** game, one tree at a time, with 2 and 3 half-finished; if 3 fails, find which note was too short.
5. Second: replay the 18-node margin-1 loser with the whole tree in view. If it then wins with margin 1, the margin is also the note's doing, and the question becomes which fact to add, not whether the state is bounded.

### A learned player for the longest-first game (30 Dec; [`src/learned/WRITEUP.md`](../src/learned/WRITEUP.md); Observation)

Judges positions rightly 91.7% of the time on unseen 18-node trees (trained to 16), with no fall with size; but plays only 8% of random
18-node trees and none of 40 without taking a move back. It leans on what lies one edge-length from a waiting number and on the runs;
branch facts matter little. A tree-growing setter turns to bushy balanced trees (all winnable to 19; the failures are the player's).
