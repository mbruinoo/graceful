# Referee A on the middle statement for lobsters, sections 3 to 6 (26 Dec 2026)

**Verdict: stands with repairs.** I found no gap and no counterexample. The end check now has a full second program: **all 146 sizes of the rest R (0 to 145 nodes), 0 branches open.** It treats the large sizes as unknowns, not as four chosen numbers, so its result holds for every large size directly. From 36 nodes of R on, one layout is enough: the four-piece statement of §3. The repairs are to the text, not to the argument (§1). My own lead: 1,000 can be **250** (§6).

Under review: [`MIDDLE.md`](../../../src/lobster/middle/MIDDLE.md) §3 to §6. Statement T is taken as **Proved**; Part 1 as refereed ([report](lobster_middle_cut_A.md)). Programs: [`work_lobster_middle_A/`](work_lobster_middle_A/). The window, room and end programs were written and working before I opened the writer's code, and share nothing with it.

| Part | Verdict |
|---|---|
| §3 four-piece statement (hand) | **NO GAP FOUND**, read line by line |
| §4 window lemma | second program: the same 296 states, longest bad run 6, so 7 is right |
| §5 C0, C1, the bounds 145 and 50, the overlap argument | **NO GAP FOUND**; the numbers are generous |
| §5 room lemma, nine linear programs | redone in exact fractions: largest value 156 |
| §6 end check | second program: 146 of 146 sizes, 0 open |
| "No pair is excluded" | right (§5 below) |

## 1. Lines to repair

1. **§6 must say that the check uses "W is the *last* heavy window".** Every later window is light, and an end of the word with at most p nodes on side 0 has at most q on side 1 (C1). The text derives b(W) from this but does not list it among the facts the program uses. It cannot be left out: without it my program left thousands of branches open even at 14 letters, for example `1201..1021[2010..2212]2020..`.
2. **§6, "Why the large sizes do not matter".** The arithmetic is right (5,374 is the smallest combination, coefficients up to 3). But the paragraph reasons about what the program does with four stand-in numbers. The second program removes the need: cite it.
3. **§5, overlap.** "against F3" needs its numbers. If N is not longer than y′, then at most e₁ ≤ 50 nodes on side 1 follow y′M′, so at most 101 on side 0; but A − p − e₂ ≥ 951. The same for the other end.
4. **§5, reading 1, "M and N are long".** Give the numbers. At the last i, either the end of the word from i on has at most q + 40 nodes on side 1, or it has at most p + 32 on side 0. So at least 950 nodes of one side come before the window. This also shows that seven windows exist.
5. **§4, "The endless one, by hand"** treats only one of the two ways to be bad (no run with exactly p). The other way (a run with p exists but has q or more on side 1) is covered only by the program. Say so.
6. **The statement** should say that the two places are different if both ends are on one side. For q = p + 1 at a jump of the count, its source is the first referee report.

## 2. Section 3 by hand

I derived the three links again from "place + place = free sum": g = a(y) + a(x) − 1, d₁ = x_s + y_s, h = d₂ + x_v, as in the text. Each piece is asked for a pair of T:
* **N**, (g, 0): g ≥ 6 by F2, and g exists by condition 4.
* **M**, depths (d₁, d₂): d₁ ≥ 6, it exists by condition 3, and d₂ ≤ 4.
* **y**, (h, q₁): h is 2 or 3 and not q₁, or h = 5 when q₁ = 0. In that case x_v ≥ 1 is needed, for d₂ ≤ 4, and condition 2 gives it.

Condition 3 is needed in both halves because s can be either side.

## 3. The bounds 145, 50 and 156

* **145.** Going back six windows from the last allowed i, the end grows by at most 11 nodes on a side. So a heavy window among the seven leaves at most 39 nodes of R on side 1, hence at most 118 in all, or at most about 70 if the other condition stopped i. 145 is safe.
* **50.** By the same count the errors e₁, e₂ lie between 30 and 40.
* **156.** My exact values, errors up to 50:

| | A′ | B′ | D′ |
|---|---|---|---|
| **A** | 9 | 229/3 | 586/5 |
| **B** | 229/3 | 14 | 1481/13 |
| **D** | 586/5 | 1481/13 | 156 |

All are at or below the writer's table. Even with errors up to 200 the largest is 606, still under 1,000.

## 4. The end check, second program

[`endA.cpp`](work_lobster_middle_A/endA.cpp). The word is F W R. Every size is a formula in the unknowns p, q (window) and the two counts of F. A place is accepted only if its bounds hold for **all** values from 700 on, with no upper limit. Small pieces (at most 18 nodes) must have a labelling that the program finds itself; no table of the writer is used. Pieces from 19 nodes on go by T. If a piece of 19 to 29 nodes has unread letters, it is compared with the list of all words with an excluded pair.

*The branches cover every word:* at each step the program picks a place next to letters already read and splits into the letters 0, 1, 2. A child is dropped only if it breaks a rule: 0 0 0, a regular stretch of 6, counts of R that no legal word has, or a contradiction with "last heavy window" and C1. As a test, the readings of real long words (§5) were never refused.

| nodes in R | start cases | closed | open | layouts used |
|---|---|---|---|---|
| 0 to 12, one by one | 488 | 17,961 | 0 | stacks and core |
| 13 to 22, one by one | 984 | 333,673 | 0 | also two five-piece stacks and two cores with three middle pieces |
| 23 to 40, one by one | 3,120 | 72,832 | 0 | the same list |
| **36 to 145, all at once** | 16 | 448 | 0 | the same list; the four-piece stack alone also closes it, in 166 branches |

Core: at most 12 nodes. Most letters read: 30. The counts differ from the writer's because layouts and reading order differ.

*Does the program notice a missing layout?* Yes: with stacks only and no core, R = 8 has 18,634 open branches at 12 letters.

## 5. Whole labellings, and parity

[`buildA.cpp`](work_lobster_middle_A/buildA.cpp) follows §2 to §6 literally on long words, builds the whole labelling (T's pieces by my own cuts and blocks) and tests it from the definition. Words: random, periodic, one constant slope, stretches of 5 regular letters broken by one letter, two halves of opposite slope. Places: random, exactly at the distance C, or fitted to a window near the end of the word.

| nodes, about | C | labellings built, cut / four pieces / near the end | wrong | argument fails | piece not found by my search |
|---|---|---|---|---|---|
| 4,400 and 5,200 | 1,000 | 661 / 6 / 6 | 0 | 0 | 19 |
| 4,300 and 4,400, pairs without a cut | 1,000 | – / 30 / 27 | 0 | 0 | 0 |
| 2,100 and 2,400 | 150, 400 | 1,189 / 22 / 69 | 0 | 0 | 24 |
| 2,100, pairs without a cut | 200 | – / 124 / 182 | 0 | 0 | 3 |
| 800, pairs without a cut | 60 | – / 70 / 358 | 0 | 0 | 3 |

The last column is a limit of my search, not of the statement: each such piece is a pair that T promises. Words below about 4,000 nodes have no pair at C = 1,000 with the ends on opposite sides, so the smaller words use smaller C.

**Parity.** An excluded pair needs a word that is regular except for three letters at each end. Without a regular stretch of 6 such a word has at most 29 nodes (F4, checked by hand). So no word of the statement has an excluded pair, and no piece of 30 nodes or more has one. By program: of the 259 words of 19 to 46 nodes with an excluded pair of T, exactly one has no regular stretch of 6, and it has 19 nodes.

## 6. My own lead: 250 instead of 1,000

> The middle statement holds with both ends at least **250** places from the extremes.

Status: **Conjecture** (argued here by one writer, not refereed).

*Reason.*
* The room lemma needs 157.
* The overlap argument needs 250 − 50 > 101.
* If y has fewer than 90 nodes, conditions 3 and 4 ask for at most 62 nodes on a side; at least (250 − 1)/2 are there.
* The end check then has p, q ≥ 250 and at least 250 − 1 − 97 = 152 nodes of F on each side. With these bounds all 146 sizes close again, 0 open, with the same branch counts as in §4.
* Same side: 16, and 36 for q = p + 1.

At 100 the same check does not close within the time I gave it, because the front need not be longer than R there.

## 7. Not checked

* Statement T, and Part 1 (§2), are taken as they stand.
* I did not run the writer's `nearend.cpp`, `check_near.py`, `zones.cpp` or `follow.py`; the writer's branch counts are not reproduced. `slide_small.py` I did run, after my own: it gives 296, 5, 6 and 10 as printed in the text. `room_lp.py` did not run here (no scipy).
* I read about 40 lines of `nearend.cpp`, only after my end check was working; I did not audit it.
* In my end check a small piece counts as met only when a labelling is found, but the program does not write these labellings out. Only the ones used in §5 were tested from the definition.
* q = p + 1 on one side was not built in §5.
* §7 and §8 of `MIDDLE.md`, and the lead there on regular stretches of 6 to 9 letters, except the number 11: my window program also gives 11.

## 8. How to run

```sh
cd tools/meet/referee/work_lobster_middle_A
g++ -O2 -o /tmp/windowA windowA.cpp && /tmp/windowA 6            # window lemma;  10 = regular stretches of at most 9 letters
python3 roomA.py 50                                              # room lemma, exact fractions
g++ -O3 -march=native -pthread -std=c++17 -o /tmp/endA endA.cpp
/tmp/endA S 36 40 12                                             # all R from 36 to 145 nodes at once, 1 second
for n in $(seq 0 40); do /tmp/endA $n $n 40 12; done             # R of n nodes; about 7 minutes on 4 cores, most of it for 13 to 18
BIG=250 BIGF=152 /tmp/endA S 36 40 12                            # section 6
g++ -O2 -march=native -pthread -std=c++17 -o /tmp/buildA buildA.cpp
/tmp/buildA 28 4400 1000 24 11 1                                 # words, nodes, C, pairs per word, seed, mode (2, 3: only pairs without a cut)
g++ -O2 -std=c++17 -o /tmp/factsA facts.cpp && /tmp/factsA       # the 259 words; excluded pairs are never met (8 to 11 nodes)
```
`types.txt` lists the stack orders used (S = stack, C = with a core: layer of each piece, then the free sum each cut edge takes). A shorter list can only leave branches open.
