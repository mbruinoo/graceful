# Lobsters with any letters: both spine ends on chosen places, at every length

**Found.** Take any lobster in which each spine node is bare, carries one leaf, or carries a leg of 2 nodes, and in which no three bare spine nodes follow each other. From 19 nodes on it has an [α-labelling](../../GLOSSARY.md#alpha-labelling) with its two spine ends on any two chosen places, as long as one of the two is within 4 of an extreme place. The only exceptions are pairs that a mod 2 count forbids, and pairs with one end on an extreme place and the other within 4 of it. [TAILS.md](TAILS.md) had this (with "within 2") only for tails 2 0 2 0 …; here the letters are free. The argument is a plain induction: peel a small block off both ends, or cut a small piece off one end, and a shorter lobster of the same kind is left.

![one step of the induction, and the promised pairs](../../figures/lobster_anyletters.png)

## 1. The statement

> **Statement T.** Let w be a word of class K with n ≥ 19 nodes, p a place on the side of its first spine node, q a place on the side of its last one (p ≠ q if that is the same side). Suppose
> * min(p, q) ≤ 4, and
> * not (min(p, q) = 0 and max(p, q) ≤ 4).
>
> Then w has an α-labelling with its first spine node on place p and its last on place q, unless the parity rule excludes (w, p, q). The same holds with p, q counted from the top of their sides.

**Status.** Observation at 19 to 25 nodes (exact tables, every pair). For all n ≥ 19 there is a complete computer-assisted argument (§2 to §4), written by one hand and **not refereed**. Not Proved in this repository's sense.

* **Sharp in what it leaves out.** Pairs (0, 1) are missed by many words at every size looked at, and (0, 2), (0, 3) by some; (0, 4) is missed by one word (and its mirror forms) at 22 nodes.
* **The family with no α-labelling.** The words 0 0 2 0 2 0 … 2 0 0 with 4k + 3 nodes, k odd (Brinkmann, Crevals, Mélot, Rylands and Steffen 2012, Thm 1.1) are in class K. The parity rule excludes every pair for them, so T says nothing about them. In the tables the words without any α-labelling from 15 to 25 nodes are exactly this family, at 15 and 23 nodes (4 words each time, because an end 0 0 can also be read as an end 1).
* **Existence follows** for every word of class K with n ≥ 19 for which parity leaves one pair of T. By §3 parity can bind only words 1 1 … 1 or 2 0 2 0 … between ends of 3 letters.

What is new is the choice of places, not existence as such: see §7.

## 2. The argument: one step

Turning the labelling inside out and reading the word backwards give p ≤ q and p ≤ 4. Two tools take a word of n nodes to a shorter word of the same class. The **rest** always has at least 19 nodes.

**Tool 1, a block.** Write w = x M y. Suppose x and y together (k nodes) can be given places so that the first node of x is on p, the last node of y is on q, the places used on each side are the lowest ones, and the edge sums inside x and y are 0, 1, …, k − 3. Let the last node of x be a places below the highest used place of its side, and the first node of y be b below (state (a, b)). If M has an α-labelling with ends on (a − 1, b) or on (a, b − 1), then w has one with ends on (p, q). *Reason:* move M's places up by the places used. Its edge sums become k, k + 1, …. In the first case the two joining edges have sums k − 2 and k − 1, in the second case k − 1 and k − 2.

**Tool 2, a cut** (Kotzig's joining, SCAN.md §4). Write w = x y. Let P be the number of nodes of x on the side of its last spine node, and G the number of nodes of x on the side of w's last spine node. If x has an α-labelling with ends (p, P − 1 − d) and y one with ends (d, q − G), then w has one with ends (p, q).

So T for n follows from T below n once every (w, p, q) has a tool whose rest is asked for a pair in T that parity does not exclude.

**Letters are free, so the check is finite.** A program reads letters from both ends of w, one at a time, all possible ways, and stops a branch when a tool works. A tool needs only the letters read, so an exhausted tree means: every word long enough has a tool. A pair asked from the rest must exist there. Each side of a word of class K with at least 19 nodes has at least 6 nodes ([`sides.py`](anyletters/sides.py)), so the program asks only for places at most 5, except the place q − G, which exists because q does. It takes q = 5, …, 30, where 30 stands for every larger q: pieces have at most 19 nodes, so q − G stays above 4.

| pairs | sizes | blocks | cuts | ways of reading that fail | program |
|---|---|---|---|---|---|
| p, q in 1..4 | n ≥ 35 | up to 16 nodes, 39 states | none | 0 of 28 pairs | [`core.cpp`](anyletters/core.cpp) |
| p in 0..4, q ≥ 5 | n ≥ 38 | up to 16 nodes, and 530 single blocks of 17 to 19 ([`larger_free.lst`](anyletters/larger_free.lst)) | up to 19 nodes | 0 of 260 pairs | [`far.cpp`](anyletters/far.cpp) |

This table takes the rest as free of parity. That is repaired next.

## 3. Parity

The **parity rule**: the edge sums 0, …, n − 2 add up to a known number. A node with an even number of neighbours counts evenly, so only the places of the others matter mod 2. If all places that matter are known mod 2, a wrong total excludes the pair.

**Which words can be bound.** If one side has, among its nodes with unknown places, both a node with 2 neighbours and a node with 1 or 3, those two could be exchanged and nothing is known. Places are known only for the two ends and for what an end leaf on an extreme place forces; that chain runs through bare spine nodes and stops at the first other one, so it stays inside 3 letters. Now look at a letter in the middle, on side c. Letter 1 has only nodes with 1 or 3 neighbours, on both sides. Letter 0 has a node with 2 neighbours on side c. Letter 2 has one on the other side, and nodes with 3 and 1 neighbours on side c. So for a bound word the middle is all 1, or 0 and 2 in turn. ([`parity.cpp`](anyletters/parity.cpp): 464,821 words of 17 to 23 nodes, 68 bound, none of another shape.)

**Four more letters change nothing.** Adding 1 1 1 1 or 2 0 2 0 in the middle adds 8 nodes, 4 on each side. The sum of 4 more places in a row, (S + 4)(S + 3)/2 − S(S − 1)/2 = 4S + 6, is even; a place that moves up by 4 keeps its parity; (A − 1)(B − 1) keeps its parity. So (p, q) is excluded before exactly when it is after, where a place below the top may stay or go up by 4 and the top place goes to the top place. (`parity.cpp`: 34,503,584 comparisons, 0 differences.)

**The check.** For every bound rest M' of 19 to 46 nodes (259 words) the programs put around it all ends that a tool can take off, and test for each resulting word that each pair not excluded has a tool whose rest is not excluded.

* p, q in 1..4: 8,693,585 words. Blocks of 16 nodes leave 110 cases, all from the family 2 1 (2 0) … 2 1 2 with ends (1, 2). One block of 17 nodes, x = 2 1 2 and y = 2 1 2 0, settles the family.
* p in 0..4, q ≥ 5: 23,404,175 words. Larger blocks are needed in 1,433 cases (from `larger_parity.lst` or `larger_free.lst`). No case fails. (A first run treated rests of more than 46 nodes as free of parity; this is the corrected run.)

The larger blocks for parity are listed with their places in [`larger_parity.lst`](anyletters/larger_parity.lst); each is tested from the definition when it is read.

*Why 46 is enough.* Let M' have more than 46 nodes. A tool takes at most 20 nodes off the word, so from either end it reads fewer than 20 nodes of M'. At least 8 nodes in the middle of M' are read by no tool. Take 4 letters (8 nodes) out there. The tools read the same letters as before, each rest is still of the same shape and still has at least 19 nodes, and by the last paragraph parity says the same about it. So a tool that works for the shorter word works for the longer one, with the same p and with q kept if it is below the new top place, and with q − 4 in the shorter word otherwise. In the second case q − G stays above 4 on both sides of the comparison.

## 4. The base

* **19 to 25 nodes:** exact tables of all pairs (made for [SCAN.md](SCAN.md); `lobster/lob_pairs25.tgz` in the scratch store). No pair of T is missing.
* **26 to 34 nodes, p and q in 1..4:** [`brute.cpp`](anyletters/brute.cpp), every word, one block with a rest of 6 to 25 nodes from the exact tables. One word of 1,049,837 at 26 nodes was left, 1 1 2 1 0 1 0 0 1 1 2 1 2 with (1, 2) (and its mirror); a direct search labels it. None left at 27 to 34.
* **26 to 37 nodes, p in 0..4, q ≥ 5:** [`base.cpp`](anyletters/base.cpp), every word, a cut or a block with exact pieces, or a longer rest by induction. What is left is labelled by direct search and tested from the definition (`rest.cpp` of the tail referee):

| nodes | words | pairs excluded by parity | pairs left for the search | open after it |
|---|---|---|---|---|
| 26 | 1,049,837 | 106 | 527 | 0 |
| 27 | 1,821,143 | 74 | 235 | 0 |
| 28 | 3,159,121 | 80 | 168 | 0 |
| 29 | 5,480,100 | 177 | 140 | 0 |
| 30 | 9,506,282 | 151 | 198 | 0 |
| 31 | 16,490,465 | 301 | 309 | 0 |
| 32 | 28,605,867 | 129 | 559 | 0 |
| 33 | 49,622,350 | 224 | 936 | 0 |
| 34 | 86,079,461 | 156 | 1,612 | 0 |
| 35 | 149,321,296 | 106 | 2,828 | 0 |
| 36 | 259,026,360 | 114 | 4,915 | 0 |
| 37 | 449,330,785 | 249 | 8,473 | 0 |

## 5. Checks by separate programs

* [`build.cpp`](anyletters/build.cpp) shares no code with the others. For a given word it builds a labelling for **every** pair of T by the two tools, with its own search for the pieces and its own parity rule, and tests it from the definition. 73 random words of 39 to 140 nodes (an eighth of the pairs) and 81 words of the bound shapes of 39 to 140 nodes (all pairs): 49,137 labellings built, **none missing**; 7,606 pairs excluded.
* [`recheck.cpp`](anyletters/recheck.cpp), also separate: every "possible" entry of the exact tables is derived again, by joining smaller entries or by a search whose result is tested. Done for 1 to 20 nodes: 7,529,236 entries, none unshown (21 to 25 nodes: running). Only these entries are used in the argument; "impossible" entries are not.
* [`witness.cpp`](anyletters/witness.cpp), a second program for the first row of the table in §2 (inner pairs, letters free). It takes from `core.cpp` only the *names* of the blocks to try, runs through all ways of reading letters itself, and finds and tests each block itself: 28 of 28 pairs shown, 16,345 blocks. It does not cover parity or the far pairs.

## 6. Words

| word | meaning | example |
|---|---|---|
| **letter** | what hangs at one spine node: 0 nothing, 1 a leaf, 2 a leg of 2 nodes | 2 1 0: a leg, a leaf, a bare node |
| **class K** | words over 0, 1, 2 without 0 0 0 | 2 1 0 0 1 |
| **place** | position on its own [side](../../GLOSSARY.md#side), counted 0, 1, 2, … | the numbers n − 1, n − 2 are places 0, 1 of the high side |
| **edge sum** | sum of the two places of an edge; an edge of length L has sum n − 1 − L | the longest arc has sum 0 |
| **inside out** | count every place from the top of its side instead; an α-labelling stays one | place 0 of 6 becomes 5 |
| **block** | the two ends x, y of the word with the lowest places and the longest arcs | orange in the picture: x = 2, y = 1 2 0 1 |
| **state (a, b)** | how far below the highest used place the inner ends of the block stand | 39 of them are used, [`W16.lst`](anyletters/W16.lst) |
| **rest** | what is left of the word after a block or a cut | blue in the picture |
| **bound** | parity excludes some pair for this word | 0 0 2 0 2 0 2 0 0 |

## 7. In the literature

* **Existence** of α-labellings for lobsters of maximum degree 3: Luiz, thesis 2018, Thm 4.4 (no Y-legs, at most one forbidden ending); Brinkmann et al. 2012 by computer to 36 nodes. We do not claim existence as new.
* **Finite certificate for lobsters of maximum degree 3:** Younso, *A Finite Certificate for Graceful Labelings of Subcubic Lobsters* ([hexagon 2611.01156](https://hexagonmath.org/2611.01156v1), November 2026; marked by its host as AI-generated and not human-checked; read for [LITERATURE.md](../../LITERATURE.md)). A ring lemma and a finite table give graceful labellings. No α, no chosen places for the ends.
* **Nearest form of argument:** McGill and Ollis 2019, Thm 3.2: α-labellings of paths counted by a transfer matrix. Paths only.
* A search of 26 December 2026 under transfer matrix, automaton, finite state and prescribed ends found no statement that puts both spine ends of a lobster on chosen places at every length. That is a search, not a proof of novelty.

## 8. Not checked, and what comes next

* No referee. The far pairs (`far.cpp`) and the parity sweeps have one program; `build.cpp` tests its conclusion on samples, not the exhaustion.
* The block table (`blocks.cpp`) has no second full program. A separate search ([`blockcheck.cpp`](anyletters/blockcheck.cpp)) found the block again for all of 520,931 "possible" entries drawn at random, and none for 1,017,095 "impossible" ones.
* **Both ends away from the extremes: open.** At 19 to 25 nodes *every* pair of places that parity allows is possible, except one end at 0 with the other at most 4 ([`allpairs.cpp`](anyletters/allpairs.cpp); Observation). Cuts should give much of this at large sizes (a sketch, not worked out): if both ends are on the same side and q ≥ p + 4, cut off a piece x with between p + 2 and q − 1 nodes on that side; then p is near the top of x, and both pieces are asked for pairs in T. What cuts do not reach is a strip where the two places are about equal. A tool for that strip would give all pairs, and then inner spine nodes by joining two lobsters at a node.
* Letter 3 (two leaves at a side node) and three bare spine nodes in a row are outside class K.

## 9. How to run

```sh
cd src/lobster/anyletters            # TABDIR: unpack lobster/lob_pairs25.tgz from the scratch store (files L1 .. L25)
for f in blocks brute base core far recheck build parity allpairs special witness; do g++ -O3 -march=native -pthread -o $f $f.cpp; done
./blocks 16 W16.lst BLOCKS 4                              # block table, 15 min, 199 MB (also lobster/lob_anyletters_blocks16.gz)
./core BLOCKS W16.lst 2 larger_parity.lst                 # step, inner pairs, 1 min
./far BLOCKS TABDIR W16.lst 46 2 38 19 19 extra.txt larger_parity.lst    # step, far pairs, about 15 min
for n in 26 27 28 29 30 31 32 33 34; do ./brute OUT$n ...; done          # see the head of each file for arguments
for n in $(seq 26 37); do ./base TABDIR $n 3 left$n.txt BLOCKS W16.lst; done   # 37 nodes: about 30 min
HINTS=hints.txt ONLYA=1 ./core BLOCKS W16.lst 1; cat witness_head.lst hints.txt > w.txt; ./witness w.txt 4    # seconds
./recheck TABDIR 1 25 4;  ./build 1 45 39 80 0;  ./build 2 45 39 70 1;  ./parity 17 23 50;  ./allpairs TABDIR 19 25
```
