# Lobsters: putting both spine ends in the middle, and why the block catalogue is finite

**Found.** [Statement T](proofs/lobster_anyletters_26dec.md) (**Proved**, computer-assisted; README §43.1) puts the two ends of the spine on chosen places only when one of them is within 4 of an extreme. Cutting the lobster into a few pieces, asking T for each piece and stacking the pieces reaches places in the middle, at every size:

1. **One cut** settles most middle pairs, by a short argument (§2). If both ends are on the same side, at least 17 places from the extremes and at least 2 apart, one cut always works (pieces not parity-type).
2. **Four or five pieces** settle nearly all the rest. The **slide statement** (§3) says: three good windows in a row are enough. The only exception is a window sliding along 2 0 2 0 … at both its ends.
3. **What is left** (§5) is a thin class. Of the large mixed words tried (2,000 nodes), 94.5% of the pairs have a cut, and 99.3% of the others have three good windows. The rest seen are mostly words of one constant slope.
4. **Finiteness** (§6): the catalogue is finite exactly when every endless ending has a block. That explains why it closes, and why it cannot close once long bare runs are allowed.

**Status.** §2 and §3: argued here, not refereed: **Conjecture** (§3 is computer-assisted, one program). §4: **Observation**; its first row has a second program. §6: argued, not refereed, except where said. The full middle (every pair) is **not** settled.

![one lobster in four pieces, stacked](../figures/lobster_middle_stack.png)

**Newer and stronger: [`MIDDLE.md`](../src/lobster/middle/MIDDLE.md).** It replaces §2 and §3 below. The cut statement now needs 25 nodes per piece (the 19 below was too small a bound for the parity remark), the corollary holds for ends 2 or more apart, and the slide statement has become a four-piece statement argued by hand. Together they give the *middle statement*: every pair with both ends at least 1,000 places from the extremes is met, for every lobster of this kind whose spine has no regular stretch of 6 nodes (**Conjecture**: argued, not refereed as a whole). The mode A counts in §3 below come from a program with a bug since repaired; nothing rests on them.

Brief: [`2026-12-26_lobster_middle_and_finiteness.md`](briefs/2026-12-26_lobster_middle_and_finiteness.md). Programs: [`src/lobster/middle/`](../src/lobster/middle/).

## 1. Words

| handle | plain meaning | example |
|---|---|---|
| **word** | the spine read from one end: 0 = bare node, 1 = node with a leaf, 2 = node with a leg of 2 nodes; never three 0s in a row | 1 0 2 is a spine of 3 nodes, 6 nodes in all |
| **place** | position within a side, counted 0, 1, 2, … from the outside in | with 20 nodes, number 13 on the high side is place 6 |
| **sum** | the two places of an edge added; with n nodes the sums must be 0 … n − 2, once each. Length = n − 1 − sum | |
| **a(x), b(x)** | nodes of the piece x on side 0 (the side of the first spine node) and on side 1 | a(1 0 2) = 3, b = 3 |
| **p, q** | the places wanted for the first and the last spine node | |
| **depth** | place counted from the inside: 0 is the innermost place of its side | |
| **parity-type** | apart from three letters at each end, all 1s, or 2 0 2 0 … Only for such words can [parity](../src/lobster/ANYLETTERS.md) exclude a pair | 1 1 1 1 … |
| **stack** | the pieces take the places one after the other, from the outside in | the picture: M, x, y, N |
| **window** | a run of spine letters M = from letter i on, stopped as soon as it has p + 1 nodes on side 0 | |
| **slide** | move the window one letter to the right and stop it again at p + 1 nodes | |
| **slope** | b(x) / a(x) along the word; always about 1/2 to 2 | 1 1 1 … has slope 1 |

**The free sums.** In a stack the sums inside a piece fill a block of numbers, and exactly one number is free at each border between two layers. So r pieces leave r − 1 free sums, and the r − 1 cut edges must take them. (For one cut this is Kotzig 1973, Lemma 5: **Classical**.)

## 2. One cut

> **Cut statement.** Let w = x y, neither piece parity-type, each with at least 25 nodes. If a(x) ≥ p + 2 and b(x) ≤ q − 1 (for q on side 1; for q on side 0 read a(x) ≤ q − 1), then w has an α-labelling with its spine ends on p and q.

*Argument.* Put x outside and y inside. The one free sum is |x| − 1. The cut edge has it exactly when the depth of its end in x equals the place of its end in y; call this d. So we need two labellings:

* x with its first node at depth a(x) − 1 − p ≥ 1 and its last at depth d;
* y with its first node on d and its last on q − b(x) ≥ 1.

For d in 1 … 4 both have one end within 4 of an extreme and none on 0, so T gives them, unless two ends of one piece would share a place. That forbids at most one d for x and one for y, so a good d is left. ∎

The mirror images count too: read the word backwards, or count places from the inside.

**Same side.** If q ≥ p + 4, the numbers p + 2 … q − 1 contain two neighbours. The count a grows by at most 2 per letter, so some x has a(x) among them. With p and q at least 17 from both extremes both pieces have 25 nodes. So every such pair is met when neither piece is parity-type. For the closest case, q = p + 1, the finite check of §3 (mode S) closes in 5,280 branches, none open; differences 2 and 3 were only tested on samples (§4).

**Opposite sides.** The cuts miss a lens-shaped set of pairs, wide when the word is lopsided.

## 3. The slide statement

Cut w = x N M y, with x the first one to three letters and M a window. Stack M, x, y, N from the outside in. The first node is then on p because M uses the places below it.

> **Slide statement.** Let p and q be on opposite sides. Suppose that for three neighbouring windows M in a row:
> * M has at most q nodes on side 1, and M and y together at least q + 12;
> * a(M) ≥ b(y) + 25 and b(M) ≥ a(y) + 25;
> * y has at least 40 nodes, and N has at least a(y) + 25 on side 1;
> * N, M and y are not parity-type.
>
> Then w has an α-labelling with its spine ends on p and q, unless around both ends of the window the word reads 2 0 2 0 …, with the 2s on the side of p.

*Argument.* The two size conditions leave room for every depth and place asked, with 25 to spare. So whether a layout exists depends only on the letters near the two ends of the window, on the first and last three letters of the word, and on two small offsets: how far a(M) is above p, and how far b(M) is below q. That is a finite question. [`stuck.cpp`](../src/lobster/middle/stuck.cpp) lists the **stuck** states: those where no layout works for some choice of the outer letters. The layouts tried are M, x, y, N and three with five pieces (M with x and z in either order, then y, N; or M, y, x, z, N). It then draws an arrow for each slide.

| letters read around the window's ends | stuck states | endless stuck slides | longest other stuck stretch |
|---|---|---|---|
| 0 + 3 and 2 + 3 | 406 | 2 0 2 0 … at both ends only | 2 windows |
| 1 + 3 and 2 + 3 | 594 | same | 2 windows |
| 1 + 4 and 2 + 4 | 1,799 | same | 2 windows |
| 2 + 4 and 3 + 4 | 5,958 | same | 2 windows |

(Offsets below q: 0 to 14, in the second row 0 to 20; from the last one on they stand for everything larger.) Eight other choices of sizes, from 20 nodes to 1,100 on a side, among them the tightest allowed, give the same 570 stuck states (second row, offsets to 14). With q close to the top of y there is no further stuck state as long as the letters read fit, which is the reason for the 12.

*For a referee.* The step "only the sizes' inequalities matter" is argued by the margin of 25 and tested at eight sizes; it is not written out line by line. Two free lists in the program are cut short (a depth is at most 8, or 9 from either end). This can only lose layouts.

**Two other finite checks** ([`zones.cpp`](../src/lobster/middle/zones.cpp), parity of the pieces left out), with a third layout added: the **core**, where a few letters from both ends of the word (at most 12 nodes) are mixed in one layer between two long pieces.

* Mode S: same side, q = p + 1. 5,280 branches, none open.
* Mode B: the window begins at most 7 nodes from the start of the word. 560 start cases, 17,296 branches, none open. With cores of at most 8 nodes 33 start cases stay open, so the core of 12 is used.
* Mode A (counts from a program with a bug since repaired; nothing rests on them): a window at the last crossing, only **one** of the two size conditions given. 13 of 32 start cases stay open at every depth from 18 to 44 letters. This was the dead end that led to the slide: the stuck words are periodic, and sliding makes y smaller until both conditions hold.

## 4. Checks on whole words

| what | sizes | result |
|---|---|---|
| **every pair except the corners** (§5) ([`tri.cpp`](../src/lobster/middle/tri.cpp), 60 random words of each of 7 kinds) | 40 to 100 nodes | 544,611 pairs: 246,204 are pairs of T, 6,394 more are excluded by parity, 292,013 are new (one cut 266,546, four pieces 24,894, core of at most 12 nodes 573); **0 missed** |
| the same for a random start and a long periodic end 12, 21, 02, 20, 001 ([`per.cpp`](../src/lobster/middle/per.cpp), 8 from the extremes, 12 words each) | about 70 to 85 nodes | 37,815 pairs, 0 missed |
| whole labellings built from the layouts and tested from the definition ([`whole.cpp`](../src/lobster/middle/whole.cpp); cut, four pieces and core) | 40 to 80 nodes | 2,161 built, 0 wrong; 11 pieces not found in the time given; one kind of word (kind 3) gave no count |
| slide statement on real words, parity of each piece counted ([`slide3.cpp`](../src/lobster/middle/slide3.cpp), 104 mixed words) | about 90 to 360 nodes | 10,458 pairs with three good windows, all have a layout; 10,456 with four pieces and one letter for x |

**Second program for the first row.** [`emit.cpp`](../src/lobster/middle/emit.cpp) writes the layout of each of the 292,013 new pairs to a file. [`check_tri.py`](../src/lobster/middle/check_tri.py) shares no code with the first program and tests each layout from the definitions: places, borders, sums of the cut edges. A piece passes only if it is a pair of T with at least 26 nodes that parity does not exclude, or if it has an explicit α-labelling, which the checker tests too (35,145 different small pieces). It also derives the 6,394 exclusions again from the written rule, and searches the cores itself. Result: all pass, no pair left out. A certificate damaged on purpose is caught. The other rows have one program.

Pairs in the first two rows count as met when T or the exact tables give every piece. The five-piece layouts were not built into whole labellings.

## 5. What is outside, and what is still missing

**The corners.** The target is: *every pair is met, unless it is a corner or parity excludes it.* The corners are exactly these pairs, counted both from the bottom or both from the top:

> one place is 0 and the other is 0, 1, 2, 3 or 4.

That is 9 pairs at each end if the spine ends are on opposite sides (18 in all), and 8 at each end on the same side (16 in all; two ends cannot share a place). They are the pairs Statement T leaves out as well. Nothing is claimed about them for all sizes. On opposite sides (0, 0) is always impossible: the edge of sum 0 joins the two places 0, so it would join the two spine ends. The others depend on the word. Among all 302,620 words with 25 nodes and ends on opposite sides (exact tables, counted from the bottom, words that parity touches included) the pair is **not** met this often: (0, 1) 79,637; (0, 2) 3,598; (0, 3) 3; (0, 4) 1. No other pair was missed in any sample. For what is *argued*, the pairs outside are those that fail the conditions of §2 and §3.


How often do three good windows exist? This is counting only ([`geom.cpp`](../src/lobster/middle/geom.cpp); words of one to four stretches, each periodic or random; parity-type pieces and the 2 0 2 0 exception not taken out):

| nodes, about | distance from the extremes | pairs | have a cut | three good windows | neither |
|---|---|---|---|---|---|
| 600 | 80 | 600,000 | 542,438 | 54,401 | 3,161 |
| 2,000 | 150 | 300,000 | 283,487 | 16,398 | 115 |
| 5,000 | 150 | 100,000 | 96,182 | 3,809 | 9 |
| 2,000, random letters | 150 | 200,000 | 198,492 | 1,508 | 0 |

(Here "have a cut" is counted without the one-node margins of §2.) To turn this into "every pair at least C from the extremes, unless parity excludes it", four things are missing:

1. **Constant slope.** In a word such as 1 1 1 … or 2 1 2 1 …, with q exactly one or two below the window's count, the window never drops to q until it is near the end of the word. This needs mode B with a start of 8 to about 100 nodes, where only up to 7 was run.
2. **The size statement**: that every other pair without a cut has three good windows. Here it is only sampled.
3. **The 2 0 2 0 exception and parity-type pieces.** Moving the cut out of the periodic stretch worked on every word tried (§4), but there is no argument.
4. **Differences 2 and 3** on the same side.

Ideas 1 and 2 of the brief (swaps; blocks that shift) were not needed and not tried.

## 6. Why the catalogue is finite

**When it is finite.** Call an *endless ending* two endless strings of letters, one read inwards from each end of the word. A block uses only finitely many letters of it.

> For fixed p, q and a fixed set of allowed states, finitely many blocks suffice **exactly when** every endless ending has a block.

*Argument.* If finitely many blocks meet every long word, they meet every endless ending. Conversely, suppose no finite set suffices. Then for every m some ending has no block within its first m letters on each side. There are finitely many letters, so by König's lemma one endless ending has no block at all. ∎

So the catalogue is finite because no endless ending escapes. This gives **no bound on the block sizes** in advance; that part of the question stays open.

**A bound on the states.** After a block is removed, the rest of the word is a word again and asks only for its own two places. So a block leaves nothing behind but the two depths (a, b) and which sides the ends are on. If both depths are at most 5, that is at most 6 × 6 × 2 = **72** states; the refereed catalogue uses 39. The count does not depend on which letters or branches are allowed. In a stack of pieces it is the same: a border remembers only the places of the ends of the cut edges.

**Where it is not finite: long bare runs.** Take a block of k bare nodes, k/2 on each side, with the ends on p and q. The [depth law](../src/lobster/DEG3.md) says a + b = p + q + 1 − k/2. (Add up the sums 0 … k − 3: each place counts twice, the four ends once.) Depths are not negative, so such a block needs

> p + q ≥ k/2 − 1.

* From a fixed pair (p, q), no balanced block made of the bare runs has more than 2(p + q + 1) nodes. If both ends of the word are longer bare runs than that, no such block gets through them.
* Read the other way: to get past bare runs of k nodes with such a block, a state must have places with p + q ≥ k/2 − 1. A finite set of states has a largest p + q, so it fails for every longer run. The states needed grow without bound with the run.

This is the unbounded family asked for in the brief. The law is from the earlier unit; what is added is the reading that finiteness fails exactly because 0 0 0 … / … 0 0 0 is an endless ending without a block. Unbalanced blocks were not treated here.

## 7. Literature

Prior notes list no paper that puts chosen nodes of a lobster on chosen numbers at every length ([`literature_inner_25dec.md`](literature_inner_25dec.md)). Three web searches on 26 December (transfer matrix, automaton, interface states; prescribed labels of two end nodes; bounded pathwidth, regular language) added nothing. That is three searches, not a proof of novelty.

## 8. How to run

In `src/lobster/middle/`. TABDIR is the unpacked `lobster/lob_pairs25.tgz` from the scratch store (exact pairs to 25 nodes); nothing new was put there.

```sh
g++ -O2 -pthread -o stuck stuck.cpp && ./stuck TABDIR 1 4 2 4 0 -14          # slide statement; SIZES=N0,N1,M0,M1,y0,y1 for other sizes
g++ -O2 -pthread -o zones zones.cpp && ./zones TABDIR S 12 17                # mode S;  B 12 20 0 7 = mode B;  NOTIE=1 ... A 12 26 = mode A
g++ -O2 -pthread -o tri tri.cpp ; g++ -O2 -o slide3 slide3.cpp && ./slide3 TABDIR 180 240 16 9 1
./emit TABDIR 11 60 40 100 3 12 > c3.txt                                     # second program; build emit and pieces like the others (pieces needs tb.inc, see whole.cpp)
python3 check_tri.py need c3.txt > ask.txt; LIM=200000 ./pieces TABDIR < ask.txt | grep -v NONE > got.txt; python3 check_tri.py check got.txt c3.txt
g++ -O2 -pthread -o per per.cpp && ./per TABDIR 20 24 26 12 8
g++ -O2 -o geom geom.cpp && ./geom 2000 1500 0                               # KIND=R: random letters only
python3 ../../figs/lobster_middle.py                                         # the picture (from the repository root)
```
