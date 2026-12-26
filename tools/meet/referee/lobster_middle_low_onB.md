# Referee on reader B: the middle of a lobster from 32 places, and from 23 (26 Dec 2026)

**M32 stands.** **M23 stands** (and 17 places when both ends are on one side). Both with one small repair (R1) and three remarks on wording. No failing case was found.

Read: [`lobster_middle_low_B_26dec.md`](../../../notes/proofs/lobster_middle_low_B_26dec.md), all of it, with the weight on §2, §4 to §6 and §8. My programs ([`work_lobster_middle_low_onB/`](work_lobster_middle_low_onB/)) were written from the text before any code or table of B was opened. The status word is for the helm to enter.

## 1. Repairs and remarks

* **R1 (repair, §2, first bullet).** Part 1 of the Middle theorem is cited for q ≥ p + 2, but it has a proviso: no beginning or end with 25 or more nodes may be parity-type. An irregular word can have one: 2 2 2 1 1 1 1 1 2 2 2, 28 nodes. So the citation alone does not cover every irregular word. *Mend:* use the proof of Part 1, not its statement. Both pieces have at least 17 nodes on side 0, so at least 25 in all (F3), and are free by Lemma 1. One line.
* **R2 (wording, Lemma 2).** It needs p ≥ 1. For p = 0 the run M is empty: 0 0 1 0 0 1 0 0 1 0 0 1 with p = 0, q = 1 breaks Lemma A. Nothing here uses p = 0.
* **R3 (wording, §5, end pieces).** "h is 2, 3 or 4 (or 5, if q₁ = 0)" has to be read as: 2 to 5 if q₁ = 0. With h = 5 alone for q₁ = 0 I get 1,035 pairs left out; with 2 to 5 exactly B's 671. Both are right in the stack, because y is labelled by the list there, not by T.
* **R4 (remark, §10).** The tables are not a limit at 22: mine close at 21 too. Only the case D D′ of the room lemma stops at 22. The printed sums of the other cases are not the best ones (§3 below).

## 2. By hand

Every step of §2 to §6 and §8 was worked through again; I found no gap besides R1.
* **C0, C1, i\* ≥ 16.** Right at distance 23, with the sizes stated.
* **Stacks.** All link formulas derived again: four layers for n₀ = 0 and n₀ = 1, three layers with a core, the jump. The least sizes are right.
* **Lemma A, Lemma E.** Right. In Lemma E the step "without h the letter j + 2 is good" is what forces j + 1 = i\*, and it holds.
* **Lemma R.** Every bound derived again (b(y) ≤ 12; 14 ≤ 17; 20 ≤ 21). With q ≥ 23, B − q ≥ 24.
* **Order of the pieces, the table of A to D′, F3 with e, D D′.** Right.
* **"No two readings meet."** Not needed: a letter read twice is read consistently, and a layout needs only that its four pieces are in order, which the sizes give.
* **§8, table H is never reached through (S1).** The argument is right: 7 + k ≤ b(L) ≤ 3 + 2k contradicts k ≤ 3.

## 3. By program

| Part | What I ran | Result |
|---|---|---|
| Lemmas 2, A, E ([`brute.cpp`](work_lobster_middle_low_onB/brute.cpp)) | all 443,640 irregular words of 8, 10 or 12 letters, all p, q ≥ 1 for which C1 holds and i\* ≥ 7: 6,039,281 readings | 0 failures |
| §4 to §6, all claims, on long words | random and steep words, all pairs the cuts leave: 5,796,047 at 32; 7,217,436 at 23 | 0 failures; 50,653 and 164,349 readings without room, never both readings |
| Room sums ([`room_exact.py`](work_lobster_middle_low_onB/room_exact.py)) | the five printed sums added in fractions; and for each case the best bound from all inequalities of the text, with a rational certificate | printed sums right. Best bounds: A A′ 6, A B′ 14⅓, A D′ 16½, B B′ 13, B D′ 19.7, **D D′ 22** (whole numbers reach 22) |
| End pieces ([`tables.hpp`](work_lobster_middle_low_onB/tables.hpp)) | own search | 29,519 words, 251,039 labellings, 671 pairs left out: B's numbers |
| Endings | own list, made without Lemmas A and E; own trees, at 32, 23, 22 and 21 | 774 + 4,474 endings: B's numbers. All closed, 16,883 layouts (a few more or fewer, depending on the threads; B: 16,926) |
| Jump ([`jump.hpp`](work_lobster_middle_low_onB/jump.hpp)) | own search | closed at 17 with 54 layouts, at most 5 letters read (closed at 16 as well, open at 15) |
| §8 ([`s1.cpp`](work_lobster_middle_low_onB/s1.cpp)) | first writer's rule, 16,462,303 readings ended by (S1) | none heavy. With 4 nodes after the window in place of 19 there are 7,296, so the test does see them |

**Do the endings cover every word?** All branches are read in my trees, and the builder looks every word up in my list: no ending was ever missing.

**Whole labellings** ([`build.cpp`](work_lobster_middle_low_onB/build.cpp)): the proof followed literally, with my own program for Statement T; tested from the definition (places, sums, graceful differences, both ends).

| Words | distance | words | labellings, all right | first reading without room |
|---|---|---|---|---|
| random, and beginning 1 0 1 0 1 0 with end 0 1 0 1 0 1 | 32 | 31,688 | 90,449 (65,532 at exactly 32) | 1,169 |
| one word for each of my 16,883 layouts | 32 | 16,883 | 16,883 | – |
| random, and the same steep shape | 23 | 20,883 | 61,584 (44,961 at exactly 23) | 1,379 |
| one word for each layout | 23 | 16,883 | 16,883 | – |
| both ends on one side | 17 | 29,092 | 29,092 (5,778 at a jump) | – |

Word counts are added over runs with different seeds. In first runs about 1 pair in 1,000 was not built: my labelling program gave up on some pieces. The 17 pieces it named were all labelled after its search was widened, and none has failed since.

**B's own check**, run afterwards: ALL SUMS RIGHT, ALL SHOWN, 27 seconds.

## 4. Not checked

* Cited and taken as they are: Statement T, Lemma 1, F1, the Cut statement, Part 1 (all **Proved** before).
* The writer's two large tables and the original route (§8, last parts): not run again. M32 does not rest on them in B's proof.
* B's tests with `TESTS=1` and `TABLES=1`, the picture, the leads in §10, the literature.
* My trees and B's are different trees for the same endings. B's file `end.txt` was tested only by B's `check.cpp`; the statements do not need it, since mine closes too.

## 5. Commands

```sh
sh tools/meet/referee/work_lobster_middle_low_onB/run.sh DIR    # all of §3, about 4 minutes on 4 cores; needs numpy and scipy
```

The tables are made in 5 seconds, so none is stored.
