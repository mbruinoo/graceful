# All caterpillars with at most 3 edges per node: long bare runs, and the start at 14,000

**Found (25 Dec 2026).**
1. **With bare runs of any length the statement does not change.** Tested on *every* caterpillar with at most 3 edges at a node and 16 to 31 nodes: every node takes every place of its side in an α-labelling, except in two cases (red in the picture). (i) A tree with only one node with two neighbours: that node takes the places 0, 2, 4, … only. (ii) A path with 4k + 1 nodes: its two ends miss one place, the middle one. **Observation** (n ≤ 31). So "no three bare in a row" is a limit of our proof, not of the trees.
2. **In big trees, cutting and joining reaches everything but one spot.** 522 random trees with long bare runs, 45 to 180 nodes, 1.9 million pairs (node, place): all but 63 come from joining labelled pieces. All 63 are the same spot, *the end of a long bare tail on the middle place of its side*, and all 63 were then built with the insertion rule of [TAIL.md](TAIL.md). **Observation** (sample).
3. **What does fall with long bare runs is the two-ends statement** ([A′-26](../../notes/proofs/aprime26_25dec.md)), the engine of the proof. §2 says how, and what may replace it.
4. **The start at 14,000 comes mainly from the slope 0.26.** With slope 0.24 the size part closes from 7,000 nodes on, with 0.22 from 5,000 on (one program; slopes 0.24 and 0.22 are not proved). Even the best two-ends statement one could hope for leaves this method at about 2,000 nodes or more. So **this proof cannot be pushed below 1,000**; §3 says why.

![a tree with a long bare run, and the two exceptions](../../figures/allcat.png)

**Conjecture H∞.** *Every caterpillar with at most 3 edges at every node and n ≥ 16 nodes: every node takes every place of its side in some α-labelling, except (i) and (ii).* It contains [Conjecture H](HALF.md). For paths: **Classical** (Cattell 2007).

*Helm note, 26 Dec 2026, after referee A ([`allcat_A.md`](../../tools/meet/referee/allcat_A.md), ledger row 281: stands with repairs; 16 to 31 nodes reproduced by a second program).* Repairs: (1) for paths the Classical statement holds from 10 nodes on (as printed, Cattell's theorem misses the centres of the paths of 5 and 9 nodes; ledger rows 208, 218); (2) where this page says misses outside (i) and (ii) occur "at 14 nodes and below", read 15: at 15 nodes there is exactly one (inner path 10110011, its 7th inner node on place 3 of 0..6), so n ≥ 16 is sharp; (3) exception (i) is Classical (Anick 2016, Thm 3). No novelty claim; no new literature search was made.

*Why (i) and (ii) are impossible.* (i) is the parity rule of A′-26, §2. (ii) Let the path have 2k + 1 nodes on the side of its ends and 2k on the other. Add up the sums 0, …, 4k − 1 of all edges: every inner node counts twice, each end once. This gives (place of one end) + (place of the other) = 2k. They are different nodes on one side, so neither is on k. ∎

## 1. The scans

**Every tree** ([`allcat/long.cpp`](allcat/long.cpp) with `ALL=n SEARCH=200000`: joinings first, then search; "complete" means the search ran to its end without a labelling):

| nodes | trees | pairs (node, place) | left by the joinings, half the places | impossible | open |
|---|---|---|---|---|---|
| 16 to 22 | 14,051 | 3,033,921 | 18,923 | the 39 known | 0 |
| 25 | 23,256 | 7,324,328 | 5,950 | the 20 known | 0 |
| 26 | 37,701 | 12,837,886 | 8,284 | 0 | 0 |
| 27 | 60,813 | 22,325,177 | 9,469 | the 24 known | 0 |
| 28 | 98,514 | 38,882,530 | 13,236 | 0 | 0 |
| 29 | 159,094 | 67,341,486 | 16,202 | the 30 known | 0 |
| 30 | 257,608 | 116,660,862 | 27,378 | 0 | 0 |
| 31 | 416,325 | 201,272,681 | [log](allcat/tables/all.txt) | the known ones | 0 |

23 and 24 nodes were run with the first program, [`every.cpp`](allcat/every.cpp), which also covers 16 to 22, 25 and 26 with the same result. Two pairs (26 and 30 nodes) were open at the search limit and were found with a longer search ([list](allcat/tables/all_rest.txt)). Small sizes do have more misses: 41, 38, 44, 35, 7, 9 at 10 to 15 nodes (exceptions included, one of each mirror pair of places); at 14 nodes and below also outside (i) and (ii).

**Big trees by joining alone** (`long.cpp`; [`longwords.py`](allcat/longwords.py) makes the words): one very long run, long tails, 1 to 5 leafed nodes only, or a mixture.

| nodes | trees | pairs | not joined | where |
|---|---|---|---|---|
| 45 to 110 | 500 | 1,628,190 | 62 | tail end, middle place |
| 140, 180 | 22 | 292,436 | 1 | the same |

[`stuck.py`](allcat/stuck.py) takes these 63: it shortens the tail by 4c nodes, finds a labelling, puts the 4c nodes back by Rule 1 of TAIL.md, and tests the whole tree from the definition: 63 built, 0 wrong.

**The pieces that suffice:** a short piece of at most 11 nodes with v in it; at most one long piece between it and one end of the tree; and a chain of pieces on the other side. This is the shape of the layouts in [`inner_25dec.md`](../../notes/proofs/inner_25dec.md). With no long piece on the first side (layouts I, W, R2 left out) about 6 to 14 percent of the pairs were missing at 80 to 120 nodes.

**Checks.** At 10 to 15 nodes none of the 174 pairs that complete search calls impossible (exceptions aside) was ever "built" by the joining program. Search alone, without joinings, on 5,905 random pairs in trees of 24 and 28 nodes with long runs: 5,894 found, 0 impossible, 11 open at the limit. The joined labellings of the big trees were *not* written out, except the 63.

## 2. What breaks in the proof when 0 0 0 is allowed

**A′ is false for two reasons.**
* *A path is rigid.* Its two ends determine each other: first node on place p means last node at depth p. One leaf is enough to end this (table).
* *A bare beginning is forced.* If the word begins with a bare nodes and the first is on place 0, all a nodes run in zigzag (sum 0, then 1, then 2 have only one possible edge each). They use up a/2 places at the low end.

**Candidate A″.** *First step on p = 0 or 1, last step on q. If the exact sum of all edges and the parity rule allow it, the pair is met as soon as q ≥ a/2 + 5 (p = 0) or q ≥ 5 (p = 1).* Tested with [`ends.cpp`](allcat/ends.cpp), complete search. **Fails** as written at 18 nodes, and nearly true from 22 on:

| nodes | words | pairs | impossible and not explained (q ≥ a/2 + 4) |
|---|---|---|---|
| 18 | all 4,181 | 72,370 | 69 (3 more open) |
| 22 | 1,500 random | 32,240 | 1 (1 more open) |
| 25 | 400 random | 9,708 | 0 |

**But A″ does not reproduce itself under a cut.** In the main cut of A′-26 the far piece y has the last step on place 0 or 1. If y ends in a bare tail of b nodes, the tail is forced, and the cut must offer it a depth of b/2 or more. The room for that is missing when q is smaller. From where on joinings alone reach every q (100 nodes, 40 random words each, seeds to 14 nodes, [`runthr.py`](allcat/runthr.py)):

| longest bare run | 2 | 3 | 4 | 6 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|---|
| q/n, half of the cases | 0.18 | 0.18 | 0.19 | 0.18 | 0.19 | 0.22 | 0.30 |
| q/n, worst case | 0.22 | 0.22 | 0.21 | 0.22 | 0.23 | 0.27 | 0.40 |

**So the wall is a run of about a fifth of the tree, not three nodes.** This suggests the following plan (a plan, not a result):
1. *Runs of at most about n/10.* The hand part of A′-26 should go through with the threshold a little higher at the start; what is missing is the base, with words that contain 0 0 0. For a fixed bound r on the runs this is a finite check of the same kind, starting at larger sizes. Not run.
2. *Longer runs.* Use the run itself as a long piece. A path of 2h nodes passes a joint on unchanged: first node on place d gives last node at depth d, for every d < h, and it lifts everything above it by h places. No threshold, no parity.
3. *The end of a tail on the middle place* needs Rule 1 of TAIL.md; no joining does it (Rule 3 there).

The other parts of `inner_25dec.md`: Stacking Lemma, the size facts of §1 and the size part do not use the condition. Lemmas 1, 2, 3 do, through their lists of short pieces: in a window B inside a bare run the two ends are tied together, so "15 of 16 combinations" is false there. Statement N is true without the condition in all tests (path aside), but its proof uses A′.

## 3. Where 14,000 comes from

Two parts must meet. For small t (t = the place asked of v) a count needs n ≥ about 15.2 t. For larger t the size certificate needs t to be large compared with the windows. Referee A's certificate program with the slope as a parameter ([`certmu.py`](allcat/certmu.py)):

| two-ends statement: every place from … on | status of that statement | count for small t | certificate closes | start |
|---|---|---|---|---|
| 0.26 n − 3 | **Proved** | 15.2 t | t ≥ 800 at n ≥ 12,500 (row 272) | 12,500 |
| 0.24 n − 3 | **Conjecture** (base at 39 to 58 nodes missing) | 14.7 t | all t ≥ 451 at n ≥ 7,000 | **7,000** |
| 0.22 n − 3 | **Conjecture** | 14.3 t | all t ≥ 322 at n ≥ 5,000 | **5,000** |
| 4 (the best possible, q = 3 **Fails**) | open | about 9 t + 330 | not at t = 400, n ≥ 2,000; nor at t = 200, n ≥ 1,500; nor at t = 120, n ≥ 1,000 | above 2,000 on this evidence |

Status of the two bold numbers: **Observation**, conditional on the two-ends statement of that slope, one program ([log](allcat/tables/sizescan.txt), [retries](allcat/tables/sizescan_retry.txt)). From t = 1,500 (slope 0.24) and t = 1,000 (0.22) on no condition on n is needed. Long pieces have at least 20 (0.24) and 22 (0.22) nodes on v's side, so that the threshold is at least 4, as it must be. The numbers 7,000 and 5,000 were tried first and closed; they are not the least. At slope 0.22, n ≥ 4,500 leaves gaps for t from 334 to 345.

**The plain reason why it stops near 2,000.** A layout spends about 18 nodes of v's side on each long piece, 13 on each end piece, up to 20 on the short piece, and loses up to 6 for parity. These are fixed costs. With the slope gone completely they alone keep the certificate open at t of 120 to 400. "Open" means that this linear program found no contradiction, not that a tree without a labelling exists.

**So (b) ends here**, as the brief provides. Slope 0.24 is still worth its base if 7,000 matters: a listing of about 10¹⁰ words, some hours. It does not reach a computable gap. For the sizes below, the short list of pieces in §1 is the better lead: it works from 45 nodes on in every sample.

## 4. Not checked

* 32 to 34 nodes (the brief asked for 34; each further node costs about twice as much).
* The big trees are a random sample; the joining program has one writer, the certificate runs one program with floating-point search and exact leaves. Nothing here was refereed.
* A″ at 22 and 25 nodes on samples only. The plan of §2 is not carried out in any part.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word, 1, 0 | the spine read from one end: 1 = spine node with a leaf, 0 = bare. In `allcat/` the first and last letter are always 0: they are the two end leaves | 0 1 0 0: a path of four nodes with a leaf on the second |
| bare run | consecutive bare spine nodes | 1 0 0 0 1 has a run of 3 |
| tail | a bare run at an end of the tree | |
| place, depth, side | as in [`inner_25dec.md`](../../notes/proofs/inner_25dec.md) | |
| slope | the s in "the far end takes every place from s·n − 3 on" | 0.26 |
| t | the place asked of v | |

## Commands

```sh
cd src/catpos/allcat; mkdir -p ../out; G="g++ -O3 -march=native -std=c++17 -fopenmp"
$G -o ../out/every every.cpp; $G -o ../out/ends ends.cpp; $G -o ../out/long long.cpp; cp ../out/long ../out/long2; $G -o ../out/request ../request.cpp
../out/every 14 10 22; ../out/every 16 16 26                      # first scan
for n in 26 27 28 29 30 31; do ALL=$n SEARCH=200000 ../out/long 9 13 20; done
for m in tail one few mix; do for n in 45 62 77 93 110; do python3 longwords.py $n 25 7 $m; done; done | ../out/long 11 14 1000 > /tmp/l
grep '|' /tmp/l | cut -d' ' -f1-3 | python3 stuck.py              # the 62 tail ends
../out/ends 12 18 100000; ../out/ends 14 22 60000 1500; ../out/ends 14 25 60000 400
python3 runthr.py 100 40 2,3,4,6,10,20,40
pip install highspy python-flint gmpy2 scipy numpy
(sh sizescan.sh 22 5000 1000; sh sizescan.sh 24 7000 1500) | xargs -P4 -L1 sh sizeone.sh
LONGR=22 MU=22 python3 certmu.py 1000 0 0 10; LONGR=20 MU=24 python3 certmu.py 1500 0 0 10; MU=0 MUK=4 python3 certmu.py 400 412 2000 3
```
Expectations written before the runs: [`expected.md`](allcat/expected.md). No large tables: everything rebuilds in minutes.
