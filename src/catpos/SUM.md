# One end on place 0 or 1: an induction that does not need the condition on the sides

**Found (24 Dec 2026).**
1. **The exact sum is not what is missing for Conjecture H.** Every α-labelling has Δ = 0, so "which Δ occur" has one answer. Read as "which exact places can the two ends have together", in words without 0 0 0 the exact sum excludes nothing beyond the mod 2 rule (**Observation**, §1).
2. **A demand that passes a cut without looking at the sides** (§2). Carry only this:

> **Statement A.** One end of the inner path stands on place 0 or 1; the other end can stand on *any* place q ≥ λ(n) of its side, with λ(n) = 7⌊n/24⌋ − 3 (4 up to 47 nodes, 11 up to 71, 18 up to 95, about 0.29 n in the long run). Words: no three bare inner nodes in a row (the path of 24 nodes misses p = 0, q = 4 to 10). Left out: demands excluded by the parity rule of §3.

   Cut where the count on q's side reaches q. The threshold λ + 3 adds up over the cut, and the surplus never enters. **Argued here for n ≥ 83 given 24 to 82 nodes, and with the parity cases T1 to T4 of §3; referee A: the Lemma stands with repairs; the parity cases are not refereed; the base from 28 to 82 nodes is not checked.**
3. **A seems to be enough for Conjecture H** (§4): with A for the middle piece and "an end takes every place, the rest free" for the outer pieces, all but 58 of 955,102 pairs (node, place) in 120 random words of 100 to 150 nodes are reached (**Observation**, conditional on A and on the statement for ends).

So Conjecture H now has a proof plan. Missing: the base from 28 to 82 nodes, (closed for a slightly higher threshold in [BASE.md](BASE.md), not refereed), a reader for the parity cases, and a hand proof of §4. **Conjecture H itself stays a Conjecture.** No novelty claim; no new literature search was made in this unit.

![one end on 0, the other on 3, 4 and 6, and the cut](../../figures/sum_statement.png)

*An illustration at 14 nodes; the statement itself is about larger trees. Script: [`sum_statement.py`](../../src/figs/sum_statement.py).*

## 1. Coarse scan: which exact places occur

Words = [caterpillars](../../GLOSSARY.md#caterpillar) with at most 3 edges per node, no three bare inner nodes in a row, any sides. p, q = places of the first and last spine node ([`exact.cpp`](exact.cpp)).

| demand | nodes | words | met | impossible | open (search limit) |
|---|---|---|---|---|---|
| pairs (p, q) | 20 | all 842 | 78,782 | 3,064 | 48 |
| pairs | 24 | all 3,820 | 523,397 | 13,680 | 166 |
| pairs | 28 | 400 random | 74,650 | 1,500 | 276 |
| v on t, and p, q | 24 | 2,000 random, 60 each | 95,338 | 10,065 | 408 |
| v on t, and p, q | 28 | 2,000 random, 60 each | 99,005 | 7,898 | 938 |

* Of the 36,207 impossible ones above only 11 are excluded by the exact sum (no filling has Δ = 0), all in words with at most two bare spine nodes; for pairs it is only the word 1…1, by parity.
* The impossible pairs have both ends near the same extreme. In the sample of triples at 28 nodes the impossible ones have two of the three within 5 places of the same extreme, or v within 3 steps of an end (34 exceptions, each with one node near an extreme; not looked at one by one).
* **Fails:** "all exact places outside fixed corners can be carried". By hand: if both ends sit on places at most M and M stays fixed, nested cuts cannot build a long word, as the larger of the two places falls with every cut. **Fails** also as a one-cut statement: "both ends not in the same lowest or highest share g", g = 0.1 to 0.4 ([`region3.cpp`](region3.cpp)); the words 1 0 1 0 … 1 0 0 1 0 1 … 0 1 are among the ones that break it.

**How this fits reader B's table** ([`wide_24dec.md`](../../notes/proofs/wide_24dec.md), §9: "2,456 of 2,464" on the path of 21 nodes). That table does not list values of Δ of α-labellings; those are all 0. Its Δ belongs to *fillings*: nodes put on places, edge sums allowed to repeat, so Δ can be anything. A demand counts as "excluded by the exact sum" if *no filling that meets it* has Δ = 0. On a bare path only the two ends enter Δ, so a demand that names the ends nearly fixes it: hence 2,456 of 2,464. Every leaf and every node with three neighbours adds a free term, and soon some filling with Δ = 0 always exists. The columns "excluded by the exact sum" there and here use the same test. The two results agree: decisive on bare paths, nearly silent once 0 0 0 is forbidden.

## 2. Statement A

**Base, by search alone** ([`axisbase.cpp`](axisbase.cpp)): p ∈ {0, 1}, every q ≥ 4, every word in both directions.

| nodes | words | met | excluded mod 2 | impossible | open |
|---|---|---|---|---|---|
| 20 | all 1,632 | 19,990 | 10 | 0 | 0 |
| 22 | all 3,505 | 49,875 | 11 | 0 | 0 |
| 24 | all 7,528 | 122,099 | 13 | 0 | 0 |
| 25 | all 11,032 | 190,067 | 17 | 0 | 0 |
| 26 | all 16,169 | 294,953 | 14 | 0 | 7 |
| 27 | 1,500 of 23,696 | 28,794 | 0 | 0 | 0 |
| 28 | 4,000 of 34,729 | 80,808 | 0 | 0 | 10 |
| 30, 34, 40 | 500, 120, 30 random | 15,242 | 0 | 0 | 14 |

21 and 23 nodes were not run.

**One cut** ([`axis.cpp`](axis.cpp), STEP=24, pieces of 24 nodes or more, A assumed for the pieces). Random and built words:

| nodes | demands | not reached by one cut |
|---|---|---|
| 72, 73, 78, 96, 97 | 212,108 | 0 |
| 79 | 44,028 | 2 |
| 73 to 88 (second sample) | 690,214 | 3, all in words with exactly one bare inner node |
| 100, 120, 150 (random) | 14,356 | 0 |
| 48 to 69 (pieces from 20 nodes on) | 374,960 | 9,978 |

## 3. Why A passes a cut

Notation of [`wide_24dec.md`](../../notes/proofs/wide_24dec.md): w = x|y, z last spine node of x, u first of y, joined when (place of u) = (depth of z) = d, x on the lower places. G = side of the last spine node and its size, H the other side; G_x = nodes of x on G. A stretch of m nodes has at least (m − 1)/3 on each side, at most (2m + 1)/3.

**Lemma** (referee A: [stands with repairs](../../tools/meet/referee/sum_A.md), made here). *Words without 0 0 0. Let n ≥ 83 and let A hold for 24 to n − 1 nodes. Let p ∈ {0, 1} and λ(n) ≤ q ≤ G − 1. Then some cut gives two demands of the form A for the pieces, each with two consecutive values of d to choose from.*

*Proof.* Run through the steps on side G. There G_x grows by 1 or 2 each time, so at one of them G_x = q − 1 or q. Cut after it: z is on G, u on H.

*Case 1: y has at least 24 nodes.* As n ≥ 72, q ≥ 18, so G_x ≥ 17 and |x| ≥ 25.
* y is asked for: last node on c = q − G_x ∈ {0, 1}, u on d ≥ λ(|y|). x is asked for: first node on p, z on G_x − 1 − d ≥ λ(|x|). Both are demands of A.
* The values allowed: λ(|y|) ≤ d ≤ G_x − 1 − λ(|x|). Their number is G_x − λ(|x|) − λ(|y|) ≥ (q − 1) − 7⌊|x|/24⌋ − 7⌊|y|/24⌋ + 6 ≥ (7⌊n/24⌋ − 4) − 7⌊n/24⌋ + 6 = 2.
* u has room: H_y − λ(|y|) ≥ (|y| − 1)/3 − 7|y|/24 + 3 = |y|/24 + 8/3 > 3.

*Case 2: this y (call it y₀) has at most 23 nodes.* Then G − q ≤ G_{y₀}. Take instead the end piece y with 58 or 59 nodes; x has at least 24. Between y₀ and the cut lie at least 35 nodes, at least 12 of them on G. So q − G_x = G_y − (G − q) ≥ 12 ≥ 11 = λ(|y|).
* y is asked for: u on d ∈ {0, 1}, last node on q − G_x. x is asked for: first node on p, z on P_x − 1 − d, and P_x − 2 ≥ (|x| − 1)/3 − 2 ≥ λ(|x|). ∎

*No line of this uses which side the bare nodes are on.* In the older plans the size of u's side in y had to fit z's side in x up to a constant. Here z is on the side where we count, so x has the room by the choice of the cut.

**Carried out:** [`axisbuild.cpp`](axisbuild.cpp) makes this cut in 80 random words of 84 and 90 nodes (random p, q), labels both pieces by search, joins them and tests the result from the definition: 76 built, 0 wrong, 4 not built (search limit or no fitting cut).

**The parity rule** ([referee A](../../tools/meet/referee/sum_A.md), §2). A *two-node* is a node with exactly two neighbours: a bare inner node, or an end with a leaf. Its place is *known* if it is an end, or if it is next to a bare end that stands on an extreme place (then it is forced onto the same extreme of its side). A demand is **excluded** if every two-node is known and (number of two-nodes on odd places) + (A − 1)(B − 1) is odd, A and B the sizes of the sides. The rule agrees with complete search at 18, 20 and 22 to 27 nodes: every demand of A not excluded is met.

**Where parity bites.** If only one piece is without an unknown two-node and its cut node has a leaf, one of the two values of d is right. If neither piece has one, their sums add up and the right d for x is right for y. The rest:
* **T1** x = 1 1 … 1 0 and p = 1 (the only two-node of x is on an odd place);
* **T2** y = 0 1 … 1 1 with the last node on an odd place of y (c = 1 in Case 1, any odd q − G_x in Case 2);
* **T3** y = 1 … 1 0 0 with c = 0: a node is forced in y and not in w;
* **T4** (found by the referee) a run 0 0 at the cut in Case 2, where d = 0 forces a node: 1¹¹ 0 0 1²⁹ 0, p = 1, q = 30, 83 nodes.

**All four are harmless**, argued by hand twice, independently, and not yet refereed: referee A, §4, and [SUM_PARITY.md](SUM_PARITY.md). A cut one to three steps away works, except for 1^a 0 1^b with p = 1, q = a + 1, b even. There T1 and T2 block the only two cuts (1¹⁹ 0 1²², q = 20, 83 nodes), and a cut that leaves the last node on place 2 works.

## 4. From A to every place of every node

[`fromaxis.cpp`](fromaxis.cpp) reaches (v, t) by one of these layouts, all pieces with at least 24 nodes or absent (B excepted):
* X | M | Y with v the last spine node of M or its leaf (the leaf only on an extreme place), M labelled by A, X and Y asked for one end node each;
* X | B | M | Y with v in a short piece B labelled in zigzag from its last spine node, M by A;
* one cut where v's piece is asked for v alone.

| words | pairs (v, t) | not reached |
|---|---|---|
| 120 random, 100 to 150 nodes | 955,102 | 58 |
| 13 built, bare nodes switching sides, 96 to 180 nodes | 113,526 | 4 |
| 135 mixed, 100 to 180 nodes | 1,145,992 | 1,893; the printed ones are in words with a long all-leafed stretch |

Assumed: A, and "an end spine node takes every place, parity exception aside" for the outer pieces. The second should follow from A by one more cut; not written out.

**An earlier, heavier version** also works as a computation: carry exact pairs for v and one end ([`region2.cpp`](region2.cpp), base *assumed* for 24 to 50 nodes, corners of 5 places left out). 200 random words of 90 nodes: 0 of 828,378 places missing. 10…10 01…01: 8 missing at 84 nodes, 0 at 72 and at 96 to 180. The base is **assumed, not checked**: only samples of triples at 20 to 34 nodes were run (§1).
*Cost of running it:* a word of 24 nodes has roughly 40,000 triples, one of 28 roughly 70,000. At the measured speed (about 0.1 and 0.2 ms each on 4 cores) that is some 3 to 4 hours for all words of 24 nodes and about 3 days for 28; the number of words grows by 1.47 per node, and at 50 nodes there would be more than 10¹³ triples. So the whole range 24 to 50 cannot be run this way. Statement A replaces it: two values of p and one q, no v. Its own base is also not checked beyond §2.

## 5. What is still to do

1. **Base: closed for a slightly higher threshold**, μ(n) = ⌊8n/25⌋ − 3, by program and with no part assumed: [BASE.md](BASE.md) (not refereed). *Earlier plan, no longer needed:* base of A, 28 to 82 nodes. Up to 47 nodes there are 1.6 · 10⁸ words; joins with small exact tables should settle most demands. From 48 on listing words is out of reach (10⁹ at 55 nodes). There only q from 11 to 17 is hard, which concerns the first 35 nodes or so of the word: a window check in the manner of `window.cpp` is the natural try.
2. T1 to T3: and T4: closed by hand, twice, not refereed (§3).
3. §4 by hand.
4. Three bare nodes in a row: not touched. The Lemma never uses "no 0 0 0"; the base does.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, step, leafed, bare | the inner path read as letters, 1 = node with a leaf, 0 = without | 1 0 1: three inner nodes, the middle one bare |
| place, depth | position on the own side counted from the outer end, from 0; counted from the inner end | |
| exact demand | a labelling with named nodes on named places | first node on 1, last on 9 |
| λ(n) | the smallest place asked of the far end | 18 at 80 nodes |
| not reached | the cuts tried do not give it; says nothing about whether a labelling exists | |

## Commands

```sh
cd src/catpos; mkdir -p out
for p in exact axis axisbase axisbuild region region2 region3 fromaxis; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/exact 24 0 200000 0; out/exact 28 2000 50000 60           # section 1
out/axisbase 24 200000 4; out/axisbase 28 100000 4 4000       # base of A
python3 sum_built.py 80 81 300 > out/w; STEP=24 out/axis 24 0 0 < out/w      # one cut
python3 sum_words.py 100 40 100 > out/f; STEP=24 FIVE=1 out/fromaxis 24 0 0 < out/f   # section 4
python3 sum_words.py 90 200 1 > out/w90; out/region2 24 50 < out/w90
```
Expectations written before each run: [`sum_expected.md`](sum_expected.md). No large tables were made; everything rebuilds in minutes. Built words with sides switching: [`tables/sum_words_flip.txt`](tables/sum_words_flip.txt).
