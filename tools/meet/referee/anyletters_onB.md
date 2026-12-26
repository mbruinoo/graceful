# Referee on reader B's proof of Statement T: lobsters with any letters (26 Dec 2026)

**Verdict: stands with one repair, and the repair is to a sentence, not to the argument.** The four new items hold, and every case of the statement falls under a written argument or a named computation. I found no counterexample and no missing case.

Under review: [`lobster_anyletters_26dec.md`](../../../notes/proofs/lobster_anyletters_26dec.md). My programs: [`work_anyletters_onB/`](work_anyletters_onB/), written from the text, sharing no code with the other three (I had read `check.cpp` first). Output: [`result.txt`](work_anyletters_onB/result.txt).

| Item of the brief | Verdict |
|---|---|
| (1) 47 nodes and more by hand, with Lemma 2 (four more letters) | **stands** |
| (2) cuts with d = 5 only for q ≤ 11 | **stands**; see the repair |
| (3) places up to 5 are never the top | **stands**; a short proof by hand is in §3 |
| (4) the five repairs of referee A | **all made, all right** |
| Join of hand argument and computation; hypotheses of the cut rule | **stands** |

## The repair

**§6: "No computation is covered by one program only", and in the opening "Each of these now has three separate programs".** For q ≥ 12 this was not so. The proof allows only d ≤ 4 there. The writer's `far.cpp` and referee A's `stepA` and `parityA` allow d = 5 for every q, so they show a weaker thing; only `check.cpp` had the rule the proof needs. My `far.cpp` is now the second program for it, and it agrees (§2). Suggested wording: "For q ≥ 12 with d ≤ 4: `check` and the second referee's `far`; the writer and referee A allowed d = 5 there."

## 1. Item 1: the step for 47 nodes and more

**Lemma 2.** I read it line by line and tested it on every word of 5 to 28 nodes that has a stretch of at least 11 nodes: 252,578 (word, stretch), 76,201,149 comparisons, 8,150 of them with an excluded pair. **No failure.** The hypotheses are needed: without "P is not the top" it fails 66 times to 20 nodes, without "Q is not the top" in part 1 78 times, with Q = 0 in part 2 66 times.

**The step itself.** Points I tried to break:
* *Near and far case.* With c ≥ 17: far means q ≥ 16 and q − 4 ≥ 12, so t and t⁻ are both cuts with d ≤ 4. In the near case the end is not the top of w⁻, M⁻ or M″⁻.
* *Down.* The rest asked from M⁻ exists, is a pair of T and is excluded, so (w⁻, p, q⁻) really is among the cases of (i), or of (ii) with fewer nodes.
* *Up.* The tool reads the same letters of w. The least number of nodes of R⁻ left after a tool is **11 exactly** over all words a R e of 39 to 54 nodes, so the bound 39 − 28 is reached, and Lemma 2 needs no more than 11.
* *Sides of M⁻.* 17 is right; over all words a R e of 39 to 54 nodes the smallest side is 18 and the sides differ by at most 4.

## 2. Item 2: d = 5

The reason given is right: from (5, Q) with 1 ≤ Q ≤ 4 the step to Q + 4 leaves T. For q ≤ 11 the far case cannot occur, so d = 5 does no harm there. `check.cpp` applies the rule in all three places it must (`walk`, `tool`, `sweep`).

My program, with its own search for the labellings of the pieces:

| q ≥ 12, cuts only | d ≤ 4 | d ≤ 3 |
|---|---|---|
| step: branches left open | 0 | 0 |
| words of 19 to 46 nodes with an excluded pair | 259 | 259 |
| parity part, rests to 46 nodes: cases that fail | 0 of 371,126 | 0 of 510,640 |
| the same to 62 nodes (not needed) | 0 of 903,390 | not run |

So even d ≤ 3 is enough for q ≥ 12.

## 3. Item 3: at least 7 nodes on a side with a spine end, by hand

Take a side with S nodes, and call a spine node *on* or *off* as it lies on that side or not. A letter on the side gives it at least one node, and gives the other side no more than it gives this one. A letter off the side gives the other side at most one node more than it gives this one. So the other side has at most S + (number of off letters) nodes. On and off alternate.
* *A spine end is on the side:* there are at most as many off letters as on letters, so at most S. Hence n ≤ 3S, and n ≥ 19 gives **S ≥ 7**.
* *No spine end on it:* at most S + 1 off letters, so n ≤ 3S + 1 and **S ≥ 6**. ∎

This holds for every size and does not use "no 0 0 0". It can replace the count to 60 nodes in §1. Checked on all words of 19 to 21 nodes: the smallest are 7 and 6.

## 4. Item 4: referee A's repairs

1. *Different places:* in the definition of a pair of T and in the rules; also in `restOK` and `walk`.
2. *First and last three letters of every rest:* §5 (ii), right (see §1 above).
3. *Why a cut:* §5 (ii), far case, right.
4. *19, not 20:* right.
5. *The tail theorem is not contained:* right. My complete search finds 0 0 1 0 0 2 0 2 0 2 0 2 0 with (0, 4) impossible, and not excluded. The two statements differ only in that pair and its turned forms, wherever both speak.

## 5. The join

* **Pairs.** Reading backwards and turning inside out bring every pair of T to p ≤ 4, p ≤ q, and q ≥ 5 if p = 0. With q from there to 29, "30 and more", and the two cases of sides, that is 276 cases, as said.
* **Sizes.** 19 to 25, 26 to 37, 38 and more: no hole. Every rest has at least 19 nodes and fewer than n. At 26 to 37 nodes the largest side has 25 nodes, so q ≤ 26 in the program is enough.
* **Excluded rests.** At most 24 nodes: all words are listed. From 25 on: Lemma 1, whose proof is right. The program takes all ends of at most 3 letters.
* **Branches left open at 26 to 37 nodes.** The two ends read cannot overlap (together at most 2n − 38 < n nodes), and `fill` takes every middle that would have stopped the reading.
* **The cut rule (Kotzig 1973, Lemma 5).** The sums are x: 0 to |x| − 2, joining edge |x| − 1, y: from |x| on. Both pieces need an α-labelling with the ends on the stated places. For x this is a tested labelling; for y it is the induction. Pieces of one spine node are handled (p must be z − 1 − d).

**Does `check.cpp` test what the proof says?** Yes. `run.sh` ended with ALL SHOWN (0 open), with every number of §§4 to 6 that I compared; `TESTS=1` ran to the end too (3.5 minutes for both). I also damaged the program in three ways, and each time it reported open cases:

| Damage | What it reported |
|---|---|
| parity count turned round | "an excluded pair is met"; millions of branches open |
| forcing left out | open pairs in the small words |
| cuts not allowed as "another tool" | open cases at 38 nodes and more |

## 6. Not checked

* The base and the block tables were not made anew, as the brief says. For q ≤ 11 the step and the parity part were only run with reader B's program.
* `make.cpp` and `below.cpp` were not read; the table of §8 was only run again with their program, except that my own search also finds that 0 0 2 0 0 1 2 2 2 with (0, 6) is impossible and not excluded.
* The damaged programs were stopped after 100 seconds, after they had reported.
* The figure, and the literature: no search.

## 7. Command

`sh tools/meet/referee/work_anyletters_onB/run.sh DIR` (about half a minute, no tables needed).
