# Referee on reader B's proof of the middle statement for lobsters (26 Dec 2026)

**Verdict: stands.** One line to repair, and it is only a pointer (§6). The three new parts hold, and the damaged layouts that B's check let through are right layouts: I built all 14,592, not a sample. I found no gap, no counterexample and no pair of the statement without an argument.

Under review: [`lobster_middle_26dec.md`](../../../notes/proofs/lobster_middle_26dec.md). My programs: [`work_lobster_middle_onB/`](work_lobster_middle_onB/), output [`result.txt`](work_lobster_middle_onB/result.txt).

| Item of the brief | Verdict |
|---|---|
| (1) window lemma by hand (§4) | **stands** |
| (2) 38 nodes and more by hand (§6) | **stands** |
| (3) the six sums in `room.txt` | **right**; largest value exactly 124 |
| (4) damaged layouts that passed | **14,592 of 14,592 are right**; no hole found |
| (5) the join, the 12 repairs, `run.sh` | **stands**; 12 of 12 made; ALL SHOWN in 16 seconds |

## 1. Window lemma

*By hand.* Read line by line.
* (a) The four cases are all there are: the last letter of a window has 1 or 2 nodes on side 0, and it has 2 only if it is a 2 on side 0.
* (b) W_{i+1} never ends before W_i. So once p nodes on side 0 are left, the next letter g decides, and the letter h after it if g = 0.
* (c) Seven bad windows give six letters to which (b) applies, and these are a regular stretch of 6.

*By brute force, from the statement* (`windowB.cpp`): every word of the stated length, every window, every p, q ≥ 3.

| letters | regular stretches barred from | words | light windows | (a) fails | (b) fails | longest run without a good letter |
|---|---|---|---|---|---|---|
| 13 | 6 | 1,140,563 | 481,055,624 | 0 | 0 | 6 |
| 14 | 6 | 3,319,377 | 1,830,940,095 | 0 | 0 | 6 |
| 14 | none barred | 3,421,584 | 1,884,822,944 | 0 | 0 | 11 |

So 7 cannot be made smaller: 0 0 2 0 2 0 0 1 2 0 2 0 2 with p = q = 7 has six bad windows in a row. The barred stretch is needed.

*The two older programs.* Both run again: 296 states, longest bad run 6 (so 7 windows). With stretches of at most 9 letters both give 10 (so 11). They agree with the hand lemma and its remark.

## 2. 38 nodes suffice

*By hand.* I recomputed every number of §6 (39, 79, 31, 63, 118; 936, 920; 13; 20; 82, 66) and found each one right. The tight one is condition 1: |y| ≥ 2 + 38 − 21 + 1 = 20. At 37 the same count gives 19, so 38 is where this argument stops.

*Trying to break it* (`conc.cpp`, mode S). Words: random, two halves of different slope, periodic, and nearly regular (such as 2 0 2 0 2 1 repeated). p and q are fitted to a window with 38 to 145 nodes after it. The window must be the last heavy one, and C1 must hold.

| distance C | cases | seven light windows missing | no good letter | conditions 1, 2, 3 fail | condition 4 fails |
|---|---|---|---|---|---|
| 1,000 | 1,868 | 0 | 0 | 0 | 0 |
| 125 (§9, a remark only) | 10,630 | 0 | 0 | 0 | 175, all with R larger than §6 allows |

In 205 of the cases at 125 I tried to build the whole labelling from the four pieces: 193 built and right, 0 wrong, 12 where the search for a piece gave up.

*Against referee A.* `endA S 38 145`: 16 start cases, 446 closed, **0 open**. The two agree.

## 3. The six sums

`roomB.py`, whole numbers and fractions only. It writes each inequality from the text of §5, adds them up, and also makes the three mirrored cases and tests that the mirror sends each hypothesis to a hypothesis. All nine come out as in B's table: 6, 184/3, 93, 14, 1193/13, **124**. I also derived the six "no room" lines and the overlap (86 against 81) by hand.

## 4. The damaged layouts

`dump.sh` runs B's own check with B's own damage and prints the layouts; the counts are B's (204,162 damaged, 189,570 refused). `conc.cpp` reads a layout from its text, takes a concrete word with those letters (F and W of at least 60 letters), works out every place, labels every piece, and tests the whole labelling with graceful numbers.

| Layouts | Built and right | Wrong |
|---|---|---|
| damaged and accepted, **all 14,592** | 14,592 | 0 |
| undamaged, 1 in 60 | 6,812 of 6,812 | 0 |
| damaged and refused, 1 in 40: 4,740 | 144 | the rest cannot be built |

* In the main run two of the 14,592 stopped at a long piece that my search did not label. On other words with the same letters both were built.
* The 144 are refused for safe reasons: a cut beside a letter not read (80), a small piece not in the table (63), a place that is no pair of T in general (1). Too strict does no harm.
* One word per layout is a test, not a proof for all sizes. That is the job of the formulas in `check.cpp`, which I read and found to test what §7 says.

**A fault in an older test program, not in the proof.** At first four layouts came out wrong, one of them undamaged. The cause was in referee A's `buildA.cpp`, whose piece search I borrowed: its store of found pieces joins word, side and place without a separator, so (word …0, side 1, place 2) and (word …, side 0, place 12) share an entry. My copy has the separator, and then nothing is wrong. Neither `endA.cpp` nor B's check uses that store. Referee A's counts of built labellings stand, because each was tested whole.

## 5. The join

* **One side.** q ≥ p + 2: §2.1. q = p + 1: §2.2 or, at a jump, §2.3. p > q: read backwards. Irregular words need no condition on parity (Lemma 1).
* **Opposite sides.** Either one cut works, or C0 and C1 hold for both readings. Then either some reading has a heavy window among its seven, or both have only light ones, and the room lemma gives room in one of them.
* **After a heavy window.** R has at most 118 nodes: 38 and more by §6, 0 to 37 by §7. §6 gives at least 920 and 936 nodes of F on the two sides; §7 needs 700.
* **§7's hypothesis 2** follows from "last heavy window" and C1, as said.
* **The splits.** `check.cpp` expands all three letters at every step and goes through every start case (sizes of R, da, db, both sides).

**The 12 repairs:** all made. First referee: 1, 2 and 5 in Part 1 and §2.3; 3 in §2.3; 4 in §0; 6 in §0 and §2. Second referee: 1 and 2 in §7; 3 and 4 in §5; 5 in §4; 6 in the statement and §8.

## 6. The line to repair

* **§10, second referee, item 6:** the source for q = p + 1 at a jump is not named in §2.3, as it says, but in the table of §8. Name `jumpA.cpp` in §2.3 or change the pointer.

§8 can now say of the 14,592 that each was built on a concrete word.

## 7. A small lead

With 28 to 37 nodes after the last heavy window the hand step did not fail either: 0 of 1,704 cases. Only condition 1 (y of 20 nodes) stops the argument at 38, so a finer count could shorten the end table further. Status: **Observation** on these sampled cases.

## 8. Not checked

* Statement T, F1, F2 and the program part of Lemma 1 are taken as they stand; I only ran them.
* `jump.txt`: only through `check`, not with a program of mine. `make_end.cpp` was read only for the format; the end tables were fetched, not made anew. `build.cpp` and `TESTS=1` were not run.
* In §4 the pieces are found with referee A's search; the final test of the whole word is mine.
* The remark "125 instead of 1,000" and "21 instead of 36" (§9) were not refereed. The figures and the literature were not looked at.

## 9. Command

`sh tools/meet/referee/work_lobster_middle_onB/run.sh DIR` (3 minutes on 4 cores), after `sh notes/proofs/check_lobster_middle/run.sh DIR`, which fetches the tables. The runs of the older programs: `windowA 6`, `windowA 10`, `endA S 38 145 40 12` in `work_lobster_middle_A/`, and `src/lobster/middle/slide_small.py`.
