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
| some order works, and length 1 or the longest length stays | to 16 nodes | S | star slicing |
| some order works with +1 | 1 tree at 12 and 4 at 13 with no solution found; under check | S+ | rulebook |
| longest lengths first, no backtracking, best order | builds 160 of 235, 356 of 551, 857 of 1,301 at 11, 12, 13 | S+ | rulebook |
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
