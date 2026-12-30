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
| always cut at the joint of most degree, best tie | no failure to 13 | S | star slicing |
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
| a piece of 2k edges at one node is a zero-debt cut mod k | k = 3 to 7 | mod k | payback |
| 2k+1 compatible equal-size branches over a rest with k edges are a zero-debt cut | Classical (Bell, Cummins 2019, Thm 3.1; joined by an edge each, rest k − 1 edges on a stem: Thm 3.3, weaker conditions on the branches) | exact | [notes](papers_read_12_graceful_pairings.md) |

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
| **three blocks, waiting numbers in at most two blocks** | **survives 17** (all 48,629 trees there) | `./state N3W2 17` |
| S+ with three blocks, lengths touching an end | Fails at 12 | `./state N3EP 12` |

* **A limit on the number of waiting joints cannot hold.** Cutting only at ends of longest paths leaves one waiting joint on each long leg of a spider until all legs are shortened. So the waiting numbers must be described as blocks.
* **The two 16-node trees that break "three blocks and touch an end"** (each builds with either condition alone, exhaustive; for the star-slicing session to check):
  `0-1 0-2 0-3 0-4 0-5 1-6 1-7 2-8 2-9 3-10 3-11 4-12 4-13 5-14 5-15` and `0-1 0-2 0-3 0-4 1-5 1-6 5-7 5-8 5-9 6-10 6-11 10-12 10-13 11-14 11-15`.
  So the earlier sentence "length 1 or the longest length stays" and "numbers left in three blocks" do not go together.
* **What the surviving state does not hold:** which waiting joint has which number inside a block, and anything about the part still to build. For unequal branches that is not bounded, so this is not yet a bounded state.
* Random trees of 20, 25, 30 nodes under `N3W2`: found 17, 12, 8 of 20 in 5 s each. The solver also misses large spiders with no condition at all, so a miss means nothing.
