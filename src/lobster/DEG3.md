# Lobsters with at most 3 edges per node: both spine ends on chosen places

**Found.** Take any lobster in which no node has more than 3 edges and no three bare spine nodes follow each other. From 22 nodes on it has an [α-labelling](../../GLOSSARY.md#alpha-labelling) with its two spine ends on any two chosen places, as long as one of the two is within 4 of an extreme place. Three things are left out: pairs that a count mod 2 forbids, pairs with one end on an extreme place and the other within 4 of it, and two single lobsters, of 22 and 25 nodes, on a few pairs. [Statement T](ANYLETTERS.md) had this without the Y (a spine node carrying a node with two leaves). The Y needs no new idea, only a bigger catalogue.

![the four things a spine node may carry, and one step of the induction](../../figures/lobster_deg3.png)

## 1. The statement

Letters: 0 a bare spine node, 1 a spine node with one leaf, 2 with a leg of 2 nodes, **3** with a node that carries two leaves (4 nodes with the spine node). **Class D**: words over 0, 1, 2, 3 without 0 0 0. These are all lobsters with at most 3 edges per node whose spine has no three bare nodes in a row. Other words as in [ANYLETTERS.md](ANYLETTERS.md) §6; see also §8.

> **Statement D.** Let w be a word of class D with n ≥ 22 nodes, p a place on the side of its first spine node, q a place on the side of its last one (p ≠ q if that is the same side). Suppose
> * min(p, q) ≤ 4, and
> * not (min(p, q) = 0 and max(p, q) ≤ 4).
>
> Then w has an α-labelling with its first spine node on place p and its last on place q, unless the parity rule excludes (w, p, q), or
> * w = 3 1 3 1 3 1 3 (22 nodes) and {p, q} is {2, 4} or {3, 5}, or
> * w = 3 1 3 1 0 1 3 1 3 (25 nodes) and {p, q} is {2, 3}.
>
> The same holds with p, q counted from the top of their sides.

**Status.** A complete computer-assisted argument, **not refereed**: exact tables at 22 to 24 nodes (§7), a base for 25 to 74 nodes (§4), and a step for every n ≥ 75 run by two programs (§2, §5). Not Proved in this repository's sense until two readers have passed it. What a referee should look at first is in §4 and §5.

* **22 is the right start.** At 21 nodes several words miss pairs such as (2, 3) that parity allows (§7).
* **The exceptions stay alone.** 3 1 3 1 3 1 3 1 3 (28 nodes) and 3 1 3 1 3 1 3 1 3 1 3 (34 nodes) have both pairs of the first exception (direct search). The second was found by a complete search, run once as (2, 3) and once from the top as (14, 13).
* **Existence** of a graceful labelling for lobsters with at most 3 edges per node is claimed by Younso (§9). What Statement D adds is α and the choice of places.

## 2. The step

Turning the labelling inside out and reading the word backwards give p ≤ q and p ≤ 4. The two tools are those of ANYLETTERS.md §2.

**Tool 1, a block.** w = x M y; x and y together have k nodes, take the lowest places on both sides, with the first node of x on p, the last node of y on q, edge sums 0, …, k − 3, and inner ends a and b below the highest used places. If M has ends on (a − 1, b) or (a, b − 1), then w has ends on (p, q).

**Tool 2, a cut** (Kotzig). w = x y; P nodes of x are on the side of its last spine node, G nodes of x on the side of w's last spine node. If x has ends on (p, P − 1 − d) and y on (d, q − G), then w has ends on (p, q).

For n ≥ 75 a piece taken off has at most 28 nodes, so the rest (M or y) has at least 47 and Statement D applies to it with no exception. In the base the rest can be smaller. There 3 1 3 1 0 1 3 1 3 on (2, 3) or (3, 2) is never accepted as a rest. The program reads letters from both ends, all ways, and stops when a tool works for every possible unread middle. "The unread middle" is dealt with in §3.

*Places asked of the rest exist.* A side of a word of class D has at least 8 nodes from 23 nodes on. Blocks ask for places at most 5 and cuts for d ≤ 7. The place q − G exists because q does.

*Large q.* q = 5, …, 29 are run one by one. q = 30 and q = 31 stand for every larger q of the same parity: a cut piece has at most 27 nodes and at most 18 of them on one side, so q − G stays above 4, and no block has a place 30. What is left of q is its parity and whether it is the top place, and both are tried.

**Result of the step.** For every n ≥ 75 every pair is closed.

| | first program, [`drive.cpp`](deg3/drive.cpp) | second program, [`second.cpp`](deg3/second.cpp) |
|---|---|---|
| input | block table to 16 nodes (all blocks), 408,893 single blocks of 17 to 28 nodes, cut pieces from exact tables to 24 nodes and 130 of 25 to 27 | the certificate: 604,139 blocks to 28 nodes and 29,923 cut pieces to 27 nodes, each with its places |
| pairs (p, q, same or different sides) | 286, together | 286, one at a time |
| readings | 108,272,592 | 2,809,352,234 |
| deepest reading | 75 nodes | 75 nodes |
| pairs not closed | 0 | 0 |

"Deepest reading 75 nodes" is why the step starts at 75: every branch stops after at most 75 nodes have been read. For smaller n the two strands would run into each other; those sizes are the base.

## 3. Parity

**The rule.** Every node counts once for each of its edges in the sum of all edge sums, which is 0 + 1 + … + (n − 2). Taking away the sum of all places on the two sides (A and B nodes) leaves

> the sum of the places of all nodes with 2 edges has the parity of (A − 1)(B − 1).

*(n nodes, n = A + B; nodes with 1 or 3 edges cancel mod 2.)* Some places are known: the two ends, and, if an end node is a leaf on an extreme place, the nodes after it along the bare run (places 0, 0, 1). With no 0 0 0 these lie within 3 letters of that end. If on each side the nodes of unknown place are all of one kind (2 edges, or 1 or 3 edges), the sum is known mod 2 and a wrong value excludes the pair. If some side has both kinds among them, nothing is known.

**Which middles bind.** Call a letter *inner* when at least 3 letters stand before it and after it. Its places are unknown. A letter on side c brings:

| letter | on side c | on the other side |
|---|---|---|
| 0 | a node with 2 edges | nothing |
| 1 | a node with 3 | a node with 1 |
| 2 | nodes with 3 and 1 | a node with 2 |
| 3 | nodes with 3, 1 and 1 | a node with 3 |

A 1 or a 3 puts odd nodes on both sides, so no inner 0 or 2 can go with it. Among 0s and 2s, a 0 on side c forbids a 2 on side c, and two 2s must be on the same side. So, with 3 inner letters or more, a word can only be bound when its inner letters are **all 1 or 3, in any order**, or **2 and 0 in turn**.

**The middle enters only through its size mod 4.** (This replaces "4 more letters change nothing" of ANYLETTERS.md, which needs a middle with a period.)
* *Inner letters 1 and 3.* All unknown nodes are odd on both sides. The sum is over known places only: places counted from the bottom, or A − 1 − j, B − 1 − j from the top. Only the first and last 3 letters, A and B mod 2, and the parity of the number of letters matter (it decides on which side the last spine node is). Each letter 1 or 3 adds an odd number of nodes to both sides, so A and B mod 2 are fixed by the number of inner letters.
* *Inner letters 2 0 2 0 ….* On one side all unknown nodes are odd, on the other all have 2 edges. For that side the sum is A(A − 1)/2 minus the known places of odd nodes: it depends on A mod 4. A pair 2 0 adds 2 nodes to each side, so four lengths and two starting letters cover everything.

So whether (p, q) is excluded depends on: the first 3 and last 3 letters, the kind of middle, the number of letters mod 2, A and B mod 4, p, q, and whether q is the top place of its side. That is a finite list. A pair at a reading is closed when for **every** class of unread middle either w itself is excluded, or some tool has a rest that is not. A tool counts only if at least 3 read letters of each strand stay in the rest, so that every unread letter is an inner letter of the rest. An unread middle of no class leaves the rest unbound, and then any such tool will do.

*Check.* The formula, written separately in `second.cpp`, agrees with the full rule in 1,090,958 random cases (8,343 excluded), also when A and B are replaced by numbers with the same remainder mod 4.

## 4. The base

**Result of the base.** At 22 to 24 nodes the exact tables of all pairs show only the first exception. From 25 to 74 nodes every pair of the statement is possible unless parity excludes it, except {2, 3} for 3 1 3 1 0 1 3 1 3.

For each size n from 25 to 74, [`drive.cpp`](deg3/drive.cpp) reads every word to its end if it must. A pair is closed by a block or a cut whose rest is in the exact tables (at most 24 nodes) or falls under the statement at a smaller size. Sizes are therefore done in order of n, as an induction. What `drive` leaves is searched directly by [`one.cpp`](deg3/one.cpp), in any of four forms (as it is, word reversed, places counted from the top, both), and every labelling found is tested from the definition.

| nodes | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
|---|---|---|---|---|---|---|---|---|---|---|
| left by `drive` | 136,631 | 122,474 | 102,647 | 82,003 | 61,793 | 42,905 | 27,971 | 17,079 | 9,977 | 5,330 |

| nodes | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---|---|---|---|---|---|---|---|---|---|
| left by `drive` | 2,882 | 1,394 | 710 | 300 | 151 | 60 | 36 | 12 | 6 | 1 |

At 45 to 74 nodes nothing is left. Of the 614,362 pairs in the table all are labelled but the one exception.

*Rests that are not allowed.* 3 1 3 1 0 1 3 1 3 on (2, 3) or (3, 2) is never used as a rest. A state counts as good only if one of its two pairs belongs to the statement and is not excluded for this word. A first run broke both rules, so all sizes from 26 on were run again. The step was not touched: no word is read to the end there.

*The exact tables* to 24 nodes come from [`pairs.cpp`](pairs.cpp). Up to 23 nodes, every entry "possible" was confirmed by a separate program ([`recheck.cpp`](anyletters/recheck.cpp), and `one` for what that one left: 32,386 entries), with no contradiction. At 24 nodes that check is still running.

*Not checked.* No referee has read this file. The base has one program (`drive`) for the pairs it closes itself; only the pairs in the table above carry a labelling of their own. The entries "possible" of the exact table at 24 nodes are not all confirmed yet. All programs were written by one hand.

## 5. The second program

[`second.cpp`](deg3/second.cpp) shares no code with `drive.cpp`. `drive` writes down every piece it uses (`REC=file`), [`places.cpp`](deg3/places.cpp) finds places for each, and `second`
* tests every piece from the definition (all places used once, edge sums 0, 1, 2, … once each, ends where claimed);
* reads letters from both ends itself, for one pair at a time, with its own bookkeeping and its own parity rule (the formula of §3 on classes of middles; `drive` instead computes the full rule on filler words).

It takes from the first program only the list of pieces and the order in which the two ends are read. A mistake in either can only make it fail to close. Not independent: both programs were written by the same hand, and both rest on §2 and §3.

## 6. Three bare spine nodes in a row

**Found.** Long bare runs do much less harm than Part 1 of this file said. What they block can be named exactly: pairs with an end on place 0 (a rule with a hand proof), and (1, 1), (1, 2). Every other low pair stays possible, however long the runs, once at least 4 spine nodes carry something. In the *middle* a long bare run blocks nothing that was seen.

**Correction.** Part 1 concluded from 17 and 18 nodes that the blocked corner must grow with the shorter end run. It does not. The growth came from words that are almost paths, where only 1 to 3 spine nodes carry something.

**End on 0 (hand proof, one reader, not refereed).** Let the word start with r ≥ 1 bare spine nodes, followed by at least two more spine nodes after the first that carries something, and put the first node on place 0. Then the last node cannot be on place q if

> q ≤ ⌊(r + 1)/2⌋ (both ends on the same side), or q ≤ ⌊r/2⌋ (different sides).

*Proof.* Call the spine nodes x₀, x₁, …; x₀ to x_{r−1} are bare. The edge of sum 0 joins the two places 0, one of which is x₀, whose only neighbour is x₁; so x₁ is on place 0. Suppose x₀, …, x_i are on places 0, 0, 1, 1, 2, … (x_j on ⌊j/2⌋) and their edges have sums 0, …, i − 1, with 1 ≤ i ≤ r. Of the places used, the highest on the two sides add up to i − 1, so two unused places add up to at least i + 1. The edge of sum i therefore uses one of x₀, …, x_i. All of them but x_i have no edge left. So it is an edge of x_i to a node on place i − ⌊i/2⌋ = ⌊(i + 1)/2⌋. For i < r that node is x_{i+1}. For i = r it is some neighbour of x_r. Together the places 0, …, ⌊(r + 1)/2⌋ on the side of x₀ and 0, …, ⌊r/2⌋ on the other side belong to x₀, …, x_r and a neighbour of x_r, and none of these is the last node. ∎

**Ends on (1, 1) (hand proof, one reader, not refereed).** If the two spine ends are on different sides, both end runs have at least 3 nodes, and the word has more than 6 letters, then (1, 1) is impossible.

*Proof.* Let f be the first node, on place 1 of side A, and z the last, on place 1 of side B. Write 2A for the node on place 2 of side A. Both f and z have one edge. Sum 0 joins 0A and 0B. Sum 1 is f–0B or 0A–z; the two cases are mirror images, take f–0B. Now f, 0B, 0A are the first three spine nodes, all bare, and 0B is full (it has both its edges). Sum 2: 0A–2B, since 0B is full and f–z would be the whole tree; 0A is full. Sum 3: 0A, 0B and f are full, so it is 2A–z, and z is full. Sum 4: 0A, 0B, f and z are full, so it is 2A–2B. Then f, 0B, 0A, 2B, 2A, z is the whole spine, of 6 letters. ∎

**Conjecture (bare runs of any length).** There is an N such that for every lobster with at most 3 edges per node, n ≥ N nodes and at least 4 spine nodes that carry something, every pair with 1 ≤ min(p, q) ≤ 4 other than (1, 1) and (1, 2) is possible unless the parity rule excludes it.

*Evidence* ([`runs.py`](deg3/runs.py) makes the lists, [`one.cpp`](deg3/one.cpp) decides each pair; each "possible" is a tested labelling, each "impossible" a complete search):

| sample | words | pairs, max(p, q) ≤ 8 | not as the rules above say |
|---|---|---|---|
| 24 to 46 nodes, 4 to 8 spine nodes that carry something, at least one run of 3 | 260 | 8,465 | (1, 1): 7, (1, 2): 3; end on 0: 102 |
| 36 to 60 nodes, the same (made after the rules were written down) | 300 | 9,785 | (1, 1): 8, (1, 2): 8; end on 0: 135 |

Every pair of both samples is decided. The cases "end on 0" are impossible although the rule does not forbid them. All have q at most 2 above the bound, or q ≤ 1 with an end that is not bare. Statement D leaves such pairs out as well.

*With fewer branching nodes the corner is larger*: with 2, also (1, 3) and pairs with q = 8 fail (72 words of 18 to 40 nodes with 1 to 5 of them). Reason: every bare node counts twice in the total of the edge sums, so the total nearly fixes p + q when almost all nodes are bare; for a path it fixes it exactly.

**Why the method stops here.** In a block of k bare nodes with k/2 places used on each side, the places of the inner ends obey a + b = p + q + 1 − k/2 (add up the edge sums; [`barelaw.cpp`](deg3/barelaw.cpp), 913 blocks, none against it). So a block made of the two end runs cannot get past runs much longer than p + q. The labellings found use low places in the *middle* of the word. A proof needs a third tool that takes a piece out of the middle. That is not attempted here.

## 7. Small sizes

Which pairs are missed at small sizes (words with a 3 and no 0 0 0, pairs parity excludes left out; [`missed.cpp`](deg3/missed.cpp) on the lists of [`pairs.cpp`](pairs.cpp), ordered pairs):

| nodes | (2, 3) | (3, 5) | (4, 5) | (5, 6) | (0, 5) |
|---|---|---|---|---|---|
| 17 | 310 | 218 | 124 | 0 | 298 |
| 18 | 164 | 188 | 136 | 12 | 160 |
| 19 | 94 | 100 | 100 | 26 | 50 |
| 20 | 52 | 26 | 30 | 36 | 12 |
| 21 | 16 | 2 | 4 | 8 | 2 |

(At 20 and 21 nodes the search left 68 and 103 pairs undecided, so those rows are upper bounds.) At 22 nodes only the exception of Statement D is left, at 23 and 24 nothing. No word with a 3 and no 0 0 0 at 13 to 24 nodes is without an α-labelling.

**How large blocks must be.** Statement T needs blocks to 16 nodes, and 19 for its far pairs. With letter 3 the hard endings need more: 0 0 3 3 3 … with … 3 1 3 1 on (1, 11), and 1 0 1 3 3 … with … 3 1 3 0 on (3, 10), need 26; 3 3 3 1 0 0 3 3 … with … 1 3 1 on (4, 10) needs 28. Five starting words (3 1 3 1 3 3 0 3 is one) need a cut of 25 to 27 nodes ([`cuts25.lst`](deg3/cuts25.lst)).

## 8. Words

| word | meaning | example |
|---|---|---|
| **letter 3** | a spine node carrying a node with two leaves | right end of the top row of the picture |
| **class D** | words over 0, 1, 2, 3 without 0 0 0 | 3 1 0 0 2 |
| **block, cut, rest, bound, place, edge sum** | as in [ANYLETTERS.md](ANYLETTERS.md) §6 | orange: block; blue: rest |
| **reading** | what has been read from both ends so far | 3 1 … 0 2 |
| **inner letter** | at least 3 letters before it and after it | the 0 in 1 1 2 0 3 1 1 |
| **certificate** | the list of all blocks and cut pieces the step uses, with their places | a line `C 0 0 0 : 0` |
| **end run** | the bare spine nodes at one end, up to the first that carries something | 0 0 0 1 2 has an end run of 3 |

## 9. In the literature

* Younso, *A Finite Certificate for Graceful Labelings of Subcubic Lobsters* ([hexagon 2611.01156](https://hexagonmath.org/2611.01156v1), November 2026; marked by its host as AI-generated and not human-checked) claims that all lobsters with at most 3 edges per node are graceful. No α, no chosen places.
* α-labellings for part of the class: Luiz 2018, Thm 4.4 (no letter 3); Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 by computer to 36 nodes.
* No statement placing both spine ends was found in the searches recorded in [`notes/literature_inner_25dec.md`](../../notes/literature_inner_25dec.md). That is a search, not a proof of novelty.

## 10. How to run

The certificate of the step is in the scratch store as `deg3/certificate.gz` (`tools/scratch/scratch.py get`); `gunzip` it and start at `second` to check the step alone.

```sh
cd src/lobster/deg3
for f in missed blocks one drive places second barelaw runs; do g++ -O3 -march=native -std=c++17 -pthread -o $f $f.cpp; done
cd .. && g++ -O2 -pthread -o pairs pairs.cpp && mkdir -p t && DUMP=t/L ./pairs 24 3 100000 Y24.txt 1 && cd deg3     # exact pairs of class D
./missed 2 < ../Y24.txt                                                  # table of section 7
./blocks 16 W64.lst b16 4                                                # block table, about 50 min, 386 MB
touch big; REC=cert B=28 ./drive 0 b16 W64.lst ../t 24 big 4             # the step; run again until "new 0" (big fills with larger blocks)
./places 4 < cert > certificate && ./second 4 < certificate              # second program, about 15 min
mkdir -p base; for n in $(seq 25 74); do B=28 ./drive $n b16 W64.lst ../t 24 big 4 > base/n$n; done    # base, 1 to 14 min per size
python3 settle.py base 25 74                                             # what drive left: labelled by direct search, or impossible
python3 runs.py 11 300 36 60 > list; ./one 1000000 40 2000000 4 < list > out; python3 runs.py check out      # section 6
```

