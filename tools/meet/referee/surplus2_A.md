# Referee A: every place of every node, one side up to two ahead (Theorem U₂)

**Verdict: stands. No gap, no counterexample, no repair needed**

| Item | Verdict |
|---|---|
| What carries over from Theorem U ([`SURPLUS2.md`](../../../src/catpos/SURPLUS2.md) §1) | **holds** (§1) |
| Cut lemma, by hand (§2.1 to 2.5) and sizes (§2.6) | **holds**, every step re-derived; no repair needed (§2) |
| Cut lemma for all sizes from 65 nodes on, without the hand proof | **holds** by my own finite check, with a sharper bound (§3) |
| 16 to 30 nodes, every node on every place | **holds**: only the parity exception is missing (§4) |
| 31 to 64 nodes, every demand | **holds**: 0 open (§4) |
| 65 to 97 nodes, small pieces | **holds**: 0 pairs left (§5) |
| Hand-over between `fill.cpp` and the window check, from 63 nodes on | **holds**: my own programs do not have this seam (§5) |

This is referee A only; reader B is still to come, so the statement stays a **Conjecture** until then. My programs are in [`surplus2_A/`](surplus2_A/), written from the text of `SURPLUS2.md` and [`wide_24dec.md`](../../../notes/proofs/wide_24dec.md). No code from the writer, reader B or the earlier referee A was used. I opened parts of the writer's `cuts.cpp` and `fill.cpp` only after all my runs at 65 to 97 nodes, to explain one difference (§5).

## Words

| word | meaning | example |
|---|---|---|
| word | the spine as letters: 1 = spine node with a leaf, 0 = without | 1 0 1: 5 nodes |
| demand | a place for v and a wish for each of the two end spine nodes (a parity, and "not on the first 5" or "not on the last 5" places) | |
| open | a demand that is allowed and that no join and no search has met | |
| cut 27 \| 38 | the tree cut at one spine edge into pieces of 27 and 38 nodes | |
| good piece | 31 nodes or more, or 18 to 30 nodes with no open demand for the node in question; at least 7 nodes on each side | |

## 1. What carries over

Read again with the new class in mind. The joining rule, turning inside out, the count mod 2 and the zigzag speak about one tree. Lemma 1 uses U1 to U5 and "no 0 0 0" only. The step from the Claim to the theorem uses the tight shapes only. A stretch of a word in U₂ is in U₂. The table of tight shapes needs no proof of completeness: a missing shape would show as an open demand, and there is none from 31 nodes on. No excluded demand was ever met by a labelling (each program tests this).

## 2. The hand proof, line by line

I re-derived the four tables of misses, the four kills and (F), the "Room" count (22 nodes on O, 11 steps on both sides of the balance point), and every bullet of 2.1 to 2.5, including those marked "as in [B]", which I checked for hidden use of the surplus bound. All right. Points I tried hardest to break:

* **2.1, miss 6, s = e + 2.** Right cuts at s + 1 and s + 2: the misses 4 and 1 are right, and b = 0 does exclude K1′ both times.
* **2.2 (i), K3 with K1′ and X ≥ 2.** K1 at A gives X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ 1. Right.
* **2.3, K2 or K4 after a cut at e − 1.** The three sub-cases cover everything, and in the last Y_e ≥ 1 is what makes the miss ≤ 4.
* **2.4, step s − 1 bare.** The stretch s − 3 … s + 1 lies inside 2 … L − 1 by "Room", so (S₂) applies.
* **2.5 (ii), (iii) with V = 1.** New against [B]; X ≥ −1 and Y ≥ −1 are right.
* **2.6.** 89 and 97 are right.

*Test* ([`lem2.cpp`](surplus2_A/lem2.cpp)): my own transcription, `lemma2s2.cpp` not opened. Every miss, bound and "this step is bare" that the text states is tested as well as the cut.

| words | pairs | failures |
|---|---|---|
| random, 34 to 60 letters, 20,000 per length | 69,498,048 | **0** |
| all of 22 letters, 11 steps on both sides of the balance point | 13,611,829 | **0** |

72 branches occur, among them all the new ones. Largest |R_x − R_y|: 8 for v on E, 6 for v on O, as stated.

## 3. A cut exists, for all sizes at once

[`win.cpp`](surplus2_A/win.cpp) does not use the hand proof. It looks at 6 steps on each side of the balance point and replaces each far part by what U1 to U5 need of it (about 340 states without v, 700 with v). **5,865,598,694 states, none without a cut**, and **|R_x − R_y| ≤ 5 is enough** (with 4 it fails). So the bound 8 in the lemma can be 5, and by the count of 2.6 both pieces have at least 31 nodes from 95 nodes on, not only from 98.

* *Reduced rule against U1 to U5 taken literally:* 18,455,151 pairs in random words with bound 8/6 and 1,847,166 with bound 5: no difference, no state outside the list.
* *Controls that must fail, and do:* surplus 3 in place of 2 (900,890 states without a cut); 4 and 5 in place of 5 and 6 in U2 (1,209,239).

## 4. The base, 14 to 64 nodes

* [`tab.cpp`](surplus2_A/tab.cpp), to 30 nodes: complete lists of labellings to 18 nodes, then joins and search. My tables keep more than the demands: the exact place of the joining node. Open demands fall from 42,450 at 19 nodes to 318, 134 and 55 at 28, 29 and 30; an open demand is never used. The numbers of labellings to 12 nodes agree with a separate plain count ([`small.py`](surplus2_A/small.py)).
* *16 to 30 nodes, the theorem itself:* every node on every place; missing is only the parity exception (20, 26, 30, 38, 42, 51, 56 places at 17, 19, …, 29 nodes, the writer's numbers).
* [`dir.cpp`](surplus2_A/dir.cpp), 31 to 40 nodes, all words: every cut, both orders of the pieces, exact places for pieces to 30 nodes; the rest by search. **Neither Lemma 1 nor Lemma 2 is used.**
* 41 to 64 nodes: [`sweep.cpp`](surplus2_A/sweep.cpp) lists the words that have a node without a cut by U1 to U5 into good pieces (Lemma 1 is used here), and `dir.cpp` settles every demand of every node of these words. Control: at 36 and 38 nodes the list is the same as the one found by going through every word, node and cut ([`brute.cpp`](surplus2_A/brute.cpp)).

| nodes | words gone through whole | pairs of word and node in them | demands left after joins, met by search | open |
|---|---|---|---|---|
| 31 | all 49,020 | 1,519,620 | 2,180,640 | 0 (8 by `perm.cpp`) |
| 32 | all 70,942 | 2,270,144 | 1,855,520 | 0 |
| 33 | all 102,404 | 3,379,332 | 1,542,934 | 0 |
| 34 | all 147,931 | 5,029,654 | 1,021,144 | 0 |
| 35 | all 213,396 | 7,468,860 | 681,346 | 0 |
| 36 | all 307,777 | 11,079,972 | 451,378 | 0 |
| 37 | all 443,687 | 16,416,419 | 307,614 | 0 |
| 38 | all 639,075 | 24,284,850 | 236,102 | 0 |
| 39 | all 920,548 | 35,901,372 | 160,744 | 0 |
| 40 | all 1,324,452 | 52,978,080 | 119,856 | 0 |
| 41 | 645,879 | 26,481,039 | 70,404 | 0 |
| 42 | 450,671 | 18,928,182 | 53,818 | 0 |
| 43 | 275,239 | 11,835,277 | 26,984 | 0 |
| 44 | 255,447 | 11,239,668 | 10,776 | 0 |
| 45 | 256,657 | 11,549,565 | 3,380 | 0 |
| 46 | 300,511 | 13,823,506 | 208 | 0 |
| 47 | 317,766 | 14,935,002 | 58 | 0 |
| 48 | 277,495 | 13,319,760 | 1,044 | 0 |
| 49 | 249,694 | 12,235,006 | 228 | 0 |
| 50 | 209,234 | 10,461,700 | 79,606 | 0 |
| 51 | 174,071 | 8,877,621 | 145,124 | 0 |
| 52 | 157,717 | 8,201,284 | 319,096 | 0 |
| 53 | 144,649 | 7,666,397 | 944,474 | 0 |
| 54 | 178,757 | 9,652,878 | 623,968 | 0 |
| 55 | 169,750 | 9,336,250 | 1,556,662 | 0 |
| 56 | 160,284 | 8,975,904 | 2,591,076 | 0 |
| 57 | 135,617 | 7,730,169 | 3,935,210 | 0 |
| 58 | 103,319 | 5,992,502 | 1,936,420 | 0 |
| 59 | 74,659 | 4,404,881 | 523,000 | 0 |
| 60 | 46,522 | 2,791,320 | 6,988 | 0 |
| 61 | 19,548 | 1,192,428 | 156 | 0 |
| 62 | 4,073 | 252,526 | 276 | 0 |
| 63 | 10 | 630 | 0 | 0 |
| 64 | 3 | 192 | 0 | 0 |

31 to 40 nodes: all words of the class. 41 to 64 nodes: the words with at least one node without a good cut; every node of these words is gone through, not only that one. Labellings of long words are searched in two steps from 57 nodes on: only the piece of 16 to 48 nodes that holds v is searched, the other piece answers from the table, and the whole tree is the fallback (never needed).

At 31 nodes eight demands of one word, 0 0 1 0 1 … 0 1, stay open in the normal search. [`perm.cpp`](surplus2_A/perm.cpp) meets them (places of the smaller side first, then the sums); the labellings are in [`settled31_all8.txt`](surplus2_A/settled31_all8.txt). One of them is, read backwards, the hardest demand of the earlier [referee A](wide_A.md) (§4 there).
The demand numbers agree where I compared them: at 33 nodes 837,336,622, the writer's 837,336,694 less the 72 excluded. (My count at 31 and 32 nodes is too high: it counts demands at the two ends four times. This does not touch the result.)

**Correction note (28 Dec 2026, ledger rows 351, 352; sentence and table above changed 29 Dec after a third run, again 8).** With the committed programs `dir.cpp` leaves **8** demands of that word open at 31 nodes, not 3: the same 8 in two runs (run-all check; a rerun of 31 nodes alone). `perm.cpp` meets all 8; the labellings are in [`settled31_all8.txt`](surplus2_A/settled31_all8.txt), tested from the definition by [`check_settled31.py`](surplus2_A/check_settled31.py). `OPEN` means a search budget ran out, not that a demand is impossible. The saved log [`out/dir_31_40.txt`](surplus2_A/out/dir_31_40.txt), and the counts in this section, come from an earlier version of the program (it counts 379,133,996 demands and 5,652 excluded at 31 nodes; the committed one 352,180,592 and 5,460, and it searches one piece first).

## 5. 65 to 97 nodes

By §3 every pair has a cut with |R_x − R_y| ≤ 5. If both pieces have 31 nodes or more, nothing is left to do. Otherwise one piece has at most 30 nodes; read so that it is the left one. `sweep.cpp` goes through all these pairs, with my own list of open demands. **0 pairs left at every size from 65 to 97.** (These runs rest on §3. A run at 65 nodes without that shortcut was stopped by its time limit and says nothing.)

*The writer's word at 65 nodes.* The writer lists 0 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 1 0 1 … 1 0 1 as having a node (the last spine node) without a cut. It has one: 27 | 38 nodes, miss 3. The writer's `cuts.cpp` treats an end spine node *with* a leaf as tight, which the table of shapes does not ask. That is on the safe side, so nothing is wrong. My joins meet all 32,860 demands of this word without a search.

## 6. Whole labellings, and sizes above 64

* No program keeps sums in a mask: they are counted in arrays. Masks hold *places of one side* only, and every program stops if a side has more than 62. Words are lists of letters; they are packed into a number only as keys for pieces of at most 30 nodes.
* Every labelling found by search is tested from the definition before it counts: every place once, every sum once, v and the wishes.
* A demand met by a join is not written out as a labelling. As a control, [`build.cpp`](surplus2_A/build.cpp) follows Lemma 1 on random words and builds the whole labelling: **55,000 of 55,000** random allowed demands (40,000 at 65 to 97 nodes, 15,000 at 98 to 118), each tested from the definition.

## 7. Own lead: is the surplus condition needed at all?

[`lead.cpp`](surplus2_A/lead.cpp): all words without 0 0 0 that are *outside* U₂, every allowed demand, by search only.

| nodes | words | allowed demands | open |
|---|---|---|---|
| 24 | 146 | 614,564 | 8 |
| 26 | 443 | 2,203,500 | 0 |
| 28 | 1,275 | 7,398,452 | 0 |
| 30 | 3,523 | 23,589,952 | 0 |
| 31 | 5,697 | 40,811,760 | 0 |

The 8 at 24 nodes belong to 4 words (v = the spine node at step 14, counted from 0; places 4 and 6). `perm.cpp` did not meet them in 12 seconds each either; whether they can be met is not settled. The search says nothing about impossible demands.

**Observation** (26, 28, 30 and 31 nodes; other sizes from 25 on not run): every allowed demand is met without the surplus condition, not only every place (compare [`wide_A.md`](wide_A.md) §6). This suggests that the condition belongs to the proof, not to the truth. So a proof for surplus 3 or more should not look for a stronger demand but for a better cut: `win.cpp` with surplus 3 leaves 900,890 of 13,550,402,460 states without one.

## 8. Not checked

* Reader B's part. No reading of the writer's logs or programs beyond the two places named above.
* The 41 to 64 node table rests on Lemma 1 for the pairs with a good cut; from 65 nodes on Lemma 1 and the finite check of §3 (or the hand proof) are used.
* 31 nodes by search alone, without joins: not done for this class.
* The literature paragraphs; no new search. The picture `wide_cuts.png`.
* At 40 nodes the control of `sweep.cpp` was stopped for time.

## 9. Tables and commands

[`run.sh`](surplus2_A/run.sh) lists all runs; logs in [`surplus2_A/out/`](surplus2_A/out/). In the scratch store: `surplus2_refA/open_14_30.txt.gz` (all open demands, 19 to 30 nodes). The tables themselves (1.4 GB) are not kept; `tab 18 30 t30 20 100` rebuilds them in about 25 minutes on 4 cores.
