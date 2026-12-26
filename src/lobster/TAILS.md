# Long tails with a leg on every second spine node

**Found.** Take a long tail with a leg of 2 nodes on every second spine node. Its two spine ends can be put on any two allowed places, at every length, as long as one of them is within 3 places of an extreme (argument in §2, not yet refereed). One labelling with a repeatable block of 8 arcs settles infinitely many lengths. Follow-up to [SCAN.md](SCAN.md) §5.

![the same block of 8 arcs used once, then twice](../../figures/lobster_tail_repeat.png)

## 1. The statement

Words as in [SCAN.md](SCAN.md) ("Words"). A **tail word** is a + body + e: a and e have at most 3 steps (letters 0, 1, 2), the body is 2 0 2 0 … or 0 2 0 2 … with at least 4 steps, and 0 0 0 does not occur.

> **Tail statement.** Take a tail word with n ≥ 19 nodes, first spine node on place p, last one on place q. Suppose one of p, q is at most 2 from the bottom of its side (or one of them at most 2 from the top), and p, q are not both below 4 (nor both within 4 of the top). Then some [α-labelling](../../GLOSSARY.md#alpha-labelling) does it, unless the mod 2 rule with forcing (SCAN.md §2) excludes it.

**Status.** Observation at 19 to 72 nodes. For all n ≥ 19 there is a complete computer-assisted argument (§2), by one hand and one program: **not** Proved in this repository's sense until a referee, a clean second write-up and a second program have passed it.

## 2. The argument

By turning the labelling inside out and reading the word backwards we may take p ≤ 2 and q ≥ 4.

**(a) q ≥ 12: cut.** For n ≥ 47 the word is cut into two shorter tail words of at least 19 nodes, both used inside the statement, and joined by Kotzig's rule (SCAN.md §4).
* 47 to 54 nodes: a program finds such a cut for every pair ([`tshift.cpp`](tshift.cpp); run to 60, none missing). For q ≤ 15 it also asks that the second piece y has one of its two places at most 2.
* From n to n + 8: put 4 more steps in the body. If q ≥ 16, take the cut of (p, q − 4) at n nodes and lengthen x: its last place and G_x both grow by 4, and y is untouched. If 12 ≤ q ≤ 15, take the cut of (p, q) and lengthen y, whose places stay.
* This needs: *if a pair is allowed for a tail word, it stays allowed after 4 more body steps, with q or with q + 4; and conversely away from the extremes.* Reason: the new steps add 4 places to each side, all for nodes with an odd number of neighbours on one side and all for two-nodes on the other. So what is known mod 2 stays known; the sum of 4 places in a row is even; 4 more on q changes nothing mod 2; and (n − 1)(n − 2)/2 changes by 8n + 20, even. Forcing only gets weaker when an extreme moves away. ([`tperiod.cpp`](tperiod.cpp): 15,974,738 comparisons at 19 to 60 nodes, no difference.)

**(b) 4 ≤ q ≤ 11, n ≥ 73: repeat a block.** Build the labelling from sum 0 upwards (longest arc first). Both spine ends are at the bottom, so two strands climb and meet at the top. What the rest of the building can see is a short *state*: the next sum, the empty places, the places of nodes that still miss a neighbour, the sums already taken, all relative to the first empty places, and which nodes of the first unfinished steps are placed. If one state occurs twice and the strands have used 4 body steps in between, that part can be repeated any number of times. So one labelling gives n, n + 8, n + 16, ….

[`tailall.cpp`](tailall.cpp) does this for all tail words with 73 to 80 nodes, 8 sizes in a row, hence all n ≥ 73: 121,856 pairs. A new bottom only has to reach a state from which a repeating top is known. Each composed labelling is written out at three lengths and tested from the definition; none was rejected.

Three of the 121,856 pairs did not get a repeating labelling: 0 2 1 2 (0 2)… 0 2 1 with (1, 11) at 75 nodes, 1 1 1 (2 0)… 1 1 2 with (11, 2) at 73, and 1 0 2 2 (0 2)… 2 2 2 1 with (1, 11) at 73. They follow by a cut as in (a), which also carries over from n to n + 8 (`Q0=11 ./tshift 73 75`: no pair with q ≥ 11 is without a cut).

**(c) Small sizes: search** ([`tail.cpp`](tail.cpp)). 19 to 26 nodes: all 113,691 allowed pairs outside the corner. 27 to 46: all pairs of the statement. 47 to 72: the window q ≤ 11. Together 998,164 pairs, none impossible, none open (10 needed a second, longer search, [`again.cpp`](again.cpp)).

What is computer-checked and what is argued: (c), the cuts at 47 to 54 and the labellings of (b) are by program; that a repeated state may be repeated for ever, and the step n to n + 8 in (a), are arguments.

## 3. What it gives for all lobsters of class K

The size method (SCAN.md §4: a long word is known only by its side sizes) was stuck at words ending in such tails. With the tail statement as an input ([`induct.cpp`](induct.cpp) `TAIL=1`, [`far.cpp`](far.cpp) `TAIL=1 FULLT=1 BEST=1`), first end on 0, 1, 2, last end on every q from:

| nodes | 50 | 56 | 60 | 63 | 64 | 72 | 78 | 90 | 100 | 105 |
|---|---|---|---|---|---|---|---|---|---|---|
| without the tail statement | 17 | 20 | 22 | 22 | 0.36 n | 0.36 n | 0.36 n | 0.36 n | 0.36 n | does not close |
| with it | 15 | 18 | 18 | 20 | 20 | 24 | 27 | 30 | 32 | 34 |

**Observation**, one program. It is **not** a proof for all sizes: the threshold still grows about like n/3 (at most 0.346 n at 64 to 105 nodes), and a slope below 1/3 is what SCAN.md §5 asks for. The words where it is stuck now have a body 2 0 2 0 … between other ends, mostly 1 0 1, 2 0 1 0 1 or 1 2 1 0: at these sizes the tail piece is one already known exactly, and the loss is on the unknown side.

**Not tried:** the same repeat-a-block method for the comb body 1 1 1 … (a caterpillar), and for words where each strand may read any letters. The second would be a statement for all lobsters of class K.

## 4. Against the open questions in Luiz's thesis

Wording from the thesis (2018), sent by the parent session; the definitions of "Y-leg" and "forbidden end" are not in our notes and nothing below uses them.

* **Conjecture 4.2 (Brankovic et al.), p. 91:** "All trees with maximum degree three and a perfect matching have an alpha-labelling." True for every lobster to 18 nodes with a perfect matching (1,601 trees; **Observation**, [`noalpha.cpp`](noalpha.cpp)). None of the lobsters without an α-labelling in our lists has a perfect matching. Members of our infinite family have 4k + 3 nodes, an odd number, so they cannot be counterexamples.
* **Question 4.3 (Brinkmann et al.), p. 92:** "Do all trees with at least 15 vertices, maximum degree three, and without alpha-labellings belong to family F?" In our lists (all lobsters to 18 nodes, no 0 0 0 to 20, class K to 25) the only trees with 15 or more nodes and no α-labelling are the words 0 0 2 0 2 0 2 0 0 (15 nodes) and the next one of the same family (23). Both are excluded by the parity rule. That they are in F as defined there is our reading (F is a parity family), not checked against p. 91.
* **Question 7.2, p. 161** (two forbidden ends, no Y-legs, not in F, at least 15 vertices: is there an α-labelling?). Yes for every such lobster in our lists, whatever "forbidden end" means, because every lobster there with 15 or more nodes has one except the two above. **Observation**, same bounds.
* **Question 7.3, p. 161:** "Does every lobster G with at least 15 vertices, maximum degree three and with Y-legs have an alpha-labelling?" In the same lists: every lobster in which some side node carries two leaves (our letter 3) has one, at 15 to 18 nodes, and to 20 without 0 0 0. If "Y-leg" means that, the answer is yes to those sizes. We do not know that it does.

None of this goes beyond the search of Brinkmann et al. (all trees of maximum degree 3 to 36 nodes). The tail statement is about chosen places, not existence, and does not answer any of the four.

## 5. Not checked

* No second program for (a), (b), (c); all use the parity code of [`solve.h`](solve.h). No referee.
* That the state in (b) contains everything that matters is argued, and tested at two extra repeats for each labelling, not more.
* Pairs with both ends at least 3 from both extremes are not in the statement. They were all met at 19 to 26 nodes and in samples at 27 to 48; cutting leaves a thin strip p ≈ q.

## 6. Commands

```sh
cd src/lobster; for f in tail tshift tperiod tcut tailall induct far; do g++ -O2 -march=native -pthread -o $f $f.cpp; done; g++ -O2 -march=native -o noalpha noalpha.cpp
./tail 19 26 3000000 0; BASE=47 ./tail 27 72 1000000 0 3        # about 25 minutes on 4 cores
K=2 ./tshift 47 60; ./tperiod 19 60; K=2 ./tcut 60 63
PRE=80 SP=8 ./tailall 73 80 5 10 600 11                          # about 50 minutes
LAST=150 LIKE=120202020202020202020202020202020222 PRE=80 SP=8 ./tailall 73 80 5 10 600 11 1   # one of the four pairs it leaves
Q0=11 K=2 ./tshift 73 75                                         # the other three
TAIL=1 LIFT=R DUMPR=dumpK ./induct tab/L 25 63 2; FULLT=1 BEST=1 TAIL=1 ./far dumpK 63 39 100 3 64 105
./noalpha 18
```

Scratch store: `lobster/lob_tails.tgz` (logs of all runs above, induction table to 63 nodes with the tail statement, thresholds to 105 nodes). The library of repeating tops is rebuilt by the command.

Picture: [`lobster_tail_repeat.py`](../figs/lobster_tail_repeat.py).
