# Referee on reader B's proof of Statement D: lobsters with forked branches (27 Dec 2026)

**Verdict: stands, with two small repairs to the wording. I found no gap and no counterexample.** The new step from 54 nodes closes in my own program with nothing open. One claim can be made stronger: the corollary in §10 holds for pieces of 22 nodes, not only 26.

| Item of the brief | Verdict |
|---|---|
| (1) The step from 54 nodes: overlapping strands, which letters count as evidence | **stands** |
| (2) Base at 41 to 53 nodes | **stands**: every word at 44 to 53 nodes closed by my own program (0 open); 41 to 43 by sample |
| (3) The three impossible pairs | **stands**: impossible by a second complete search that keeps no memory of failed states |
| (4) §10, the cut into two large pieces | **stands**, and 26 can be replaced by **22** (§4 below) |
| Opening and machine-only list | the opening is in the field's idiom; the list **stands with repairs** (§5) |

Under review: [`lobster_deg3_27dec.md`](../../../notes/proofs/lobster_deg3_27dec.md). My programs: [`work_deg3_onB/`](work_deg3_onB/), written from the text. My reader had closed the pairs with q up to 13 before I opened reader B's `check.cpp`. They share no code; afterwards I took over one idea from it, which end to read next, for speed only. I read `check.cpp` and `lob.h` line by line and found no error in them.

## 1. The step from 54 nodes

| | reader B | mine (`stepB`) |
|---|---|---|
| pairs of places not closed | 0 of 286 | **0 of 306** |
| readings | 215,348,272 | 1,101,641,084 |
| most nodes read; most from one end | 73; 44 | 73; 44 |

I run q = 30, 31, 32, 33 for the large q, one for each remainder mod 4; reader B runs 30 and 31. That is why there are 306 pairs and not 286.

**Overlap.** The letters read from the front really are the first letters of w, and those from the back the last ones, whether or not the strands meet. A tool takes away at most n − 22 nodes, so its own two parts are disjoint. Whether w or a rest is excluded is asked of three letters at each end, the kind of the inner letters and the sizes mod 4. None of these uses that the strands are apart. So the argument is right.

**Evidence.** The dangerous case is a letter read from the front that is not an inner letter of the rest, because it is already one of the last three. Reader B counts a letter only if the nodes up to its end, plus the last three letters of the rest, fit into n. The count is made at n = 54, and larger n only gives more room. I used the same criterion, derived separately.

**A second trap, avoided.** A rest can have inner letters all 1 or 3 while w has not: the odd letter out may lie in the part taken off, or near the end of the rest. Then w is not excluded although its rest is. `check.cpp` handles this: it tests w with all letters up to the third letter of the rest, not with the kind alone. The text says "either w is excluded itself", which is correct.

**How a class is evaluated.** My program does not use the short formula of Lemma 2. For each class it writes down whole words with 8 to 15 inner letters and applies the full rule to the tree. Words of one class never disagreed.

**Does the reader notice a gap?** With one block in 100 left out, 11 of 51 sampled pairs of places stay open.

**Whole labellings, tested from the definition** (`buildB`, by the two tools down to small pieces; three quarters with a regular middle):

| nodes | words | labellings built and tested | excluded pairs | not built |
|---|---|---|---|---|
| 54 to 74 | | 14,425 | | |
| 75 to 120 | | 4,386 | | |
| together | 4,940 | 18,811 | 949 | 0 |

Of these, 5,558 have q at the top place of its side and 1,343 have both places at most 4. Two pairs needed a second, longer attempt.

## 2. The base

Each piece used was tested from the definition: 604,139 blocks, 29,923 cut pieces, 622,290 labellings of reader B, **0 wrong**. The 386 for words of 41 to 46 nodes are 257, 96, 25, 6, 1, 1, as in the table of §5.

`stepB base n` reads every word of n nodes and uses D only at 22 to n − 1 nodes:

| nodes | readings | (word, pair) read whole | of these excluded | left, then given a labelling | open |
|---|---|---|---|---|---|
| 44 | 999,627,290 | 12,671,609 | 22,206 | 397 | 0 |
| 45 | 993,397,622 | 7,582,277 | 6,087 | 68 | 0 |
| 46 | 999,485,249 | 4,686,336 | 7,883 | 40 | 0 |
| 47 | 990,852,638 | 3,191,859 | 1,400 | 10 | 0 |
| 48 | 1,009,034,807 | 2,230,243 | 1,721 | 0 | 0 |
| 49 | 1,034,409,757 | 1,903,419 | 823 | 0 | 0 |
| 50 | 1,032,222,646 | 1,331,700 | 777 | 0 | 0 |
| 51 | 1,057,353,533 | 1,182,277 | 434 | 0 | 0 |
| 52 | 1,074,867,651 | 725,319 | 319 | 0 | 0 |
| 53 | 1,079,495,518 | 711,789 | 162 | 0 | 0 |

"Left" are pairs that neither tool reaches with my tables. Reader B has fewer (6, 1, 1 at 44 to 46), probably because my tables at 17 to 21 nodes were closed with a narrower use of blocks (only pairs of D asked of the middle). Each of mine got a labelling, tested from the definition: by direct search at 44 to 46 nodes, by the two tools down to small pieces at 47. Reader B's labellings at these sizes were not used. At 47 to 49 nodes the run itself left 4,683, 40 and 6 pairs. I then closed my tables at 17 to 21 nodes under joining and blocks, and let blocks ask a table for any pair, and tried these pairs again: 10, 0 and 0. The excluded pairs in the table are those met in whole words, so they depend on the order of reading.

*Sample at 41 to 53 nodes:* 2,500 words, 9,466 labellings built and tested, 534 pairs excluded, none left. The last one, 1 3 3 3 3 3 3 3 3 3 0 2 on (0, 5), 42 nodes, came from direct search.

## 3. The three impossible pairs

* **The equations** 2(s + t) + p + q = 42 and r + 2(s + t) + p + q = 56 are right, and so are the lists of {s, t}.
* **Without the equation:** my search on 3 1 3 1 3 1 3 ends with no labelling after 134,555,285 positions for (2, 4) and 89,012,121 for (3, 5). It stores nothing, which closes the reservation of referee A about the 128-bit key for these two. All 25 other pairs that are not excluded are possible.
* **With the equation:** taking the smallest missing edge sum first, the search has only **192** positions for (2, 4) and **160** for (3, 5), and 1,452 for 3 1 3 1 0 1 3 1 3 on (2, 3). The same program finds labellings on (2, 6), (3, 7) and on (2, 4), (2, 5), so it does not refuse everything.

*Lead.* 352 positions is short enough to write out by hand. That would take the first two exceptions off the machine.

## 4. The corollary of §10

The proof is right: the places d and A − 1 − p are at least 1, so each piece is asked for a pair of D, and at most two of the four values of d are ruled out. No parity exclusion remains, by Lemma 1.

**22 nodes are enough.** The bound 26 is there only to avoid the exceptions.
* 3 1 3 1 3 1 3 has only the inner letter 1, so it is never a piece here.
* 3 1 3 1 0 1 3 1 3 can be a piece. Its exception concerns only the places 2 and 3. If the other place asked of it is 2 or 3, then d = 2 and d = 3 are both ruled out, and d = 1, 4 stay. Otherwise only one value of d is ruled out.
* If neither piece is exceptional, at most two values are ruled out. If one is, it rules out {2, 3} and the other piece rules out one value, or also {2, 3}. **So some d in {1, 2, 3, 4} is always left.**

Hence there is no counterexample at 25 nodes, if D holds. The computation agrees:

| smallest piece | trees | labellings built and tested | p = A − 2 and q = g + 1 | one side, q − p = 5 | both pieces of the smallest size (labellings) | excluded | not built |
|---|---|---|---|---|---|---|---|
| 26 | 1,060 | 3,180 | 1,060 | 581 | 828 | 0 | 0 |
| 25 | 1,000 | 3,000 | 1,000 | 478 | 959 | 0 | 0 |
| 22 | 1,500 | 4,500 | 1,500 | 769 | 1,038 | 0 | 0 |

At 25 and 22 nodes 3 1 3 1 0 1 3 1 3 was one piece in every ninth tree, and both pieces in every eighteenth. The hardest pairs, such as this word twice on (14, 11), needed a longer search and were then built.

## 5. Repairs

1. **§7, "What stays with the machine".** Add two entries: the test of the lists of pieces (blocks, cut pieces, labellings), and the tables to 21 nodes, with the complete lists to 14 nodes. The step and the base rest on both. Also "q − g ≥ 5 (tested)" of §4.
2. **§10.** Replace 26 by 22, with the three lines above.

**One entry can leave the machine: the smallest side.** *A side with a spine end on it has at least n/3 nodes.* Read the word from that end in pairs of letters x y, with x on the side in question. The pair has (x + 1) + (y + 1) nodes. The side gets 1, 1, 2, 3 of them from x = 0, 1, 2, 3 and 0, 1, 1, 1 from y = 0, 1, 2, 3. In all 16 cases that is at least a third; equality for 1 0 and 1 3. A last single letter gives at least half. So 22 nodes give 8, 26 give 9, 41 give 14 and 54 give 18: the numbers the program finds. (`sidemin.py`: the bound is reached at every n to 119.)

**The opening** says what is proved, by whose method, what is nearest in the literature and what is unread, once each. It does not overclaim. The words "every size and every part has at least two separate programs" are now true of the step from 54 nodes as one statement too.

## 6. What is not independent, and what I did not check

* My reader takes the blocks, the cut pieces and the labellings at 15 to 21 nodes from the writer's and reader B's lists. It tests each one, then uses only that it exists. My own complete tables go to 16 nodes; from 17 to 21 I closed the lists under joining and blocks.
* I had read the text, so the plan (kind of middle, size mod 4) is not mine.
* The base at 41 to 43 nodes: sampled only. At 22 to 40 nodes: not run by me. It rests on the writer and referee A. My step and base use D there.
* Reader B's `check` was read, not rerun; `lone` was rerun and gives the numbers of §6. `tests.cpp` was not run.
* No literature search.

## 7. Two mistakes of mine, corrected

My reader first left out cuts of a single letter and rests asked for a place above 5, and reported open pairs. Both are allowed by the text; with them nothing is open. Later I saw that it did not refuse the exceptional pairs as rests of 22 to 25 nodes. I added the refusal and ran the step again: the number of readings is the same to the last digit, so no branch had used one. All base runs in §2 have the refusal.

## 8. How to run

`SCRATCH_URL=… sh tools/meet/referee/work_deg3_onB/run.sh DIR`: step about 5 minutes on 4 cores, one base size 2 to 6 minutes, closing the tables 4 minutes (2 GB).
