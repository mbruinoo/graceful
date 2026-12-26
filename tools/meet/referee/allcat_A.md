# Referee A: all caterpillars with at most 3 edges per node (ledger row 279)

**Verdict: STANDS, with two small repairs to the text.** A second program, sharing nothing with the writer's, finds an α-labelling for every pair (node, place) of every caterpillar with at most 3 edges per node at **16 to 31 nodes**, the two exceptions (i) and (ii) aside. Every labelling was tested from the definition. Tree counts, pair counts and numbers of exceptions are the writer's, to the last digit. Both counting arguments are right. No tree chosen to break Conjecture H∞ at 32 to 61 nodes did. The status stays **Observation** (n ≤ 31), now with two programs; H∞ stays a **Conjecture**.

## Repairs

1. **§1, below the table:** "at 14 nodes and below also outside (i) and (ii)" should read **"at 15 nodes and below"**. At 15 nodes there is exactly one such miss: the tree with inner path 1 0 1 1 0 0 1 1 (1 = has a leaf), its 7th inner node on place 3 of 0 … 6, the middle one. Two programs agree. The writer's own count of 9 at 15 nodes contains it: 8 are of kind (i). So n ≥ 16 in H∞ is sharp: at 15 the statement **Fails**.
2. **"For paths: Classical (Cattell 2007)"** needs the words "from 10 nodes on". His Theorem 2 as printed misses the centres of the paths of 5 and 9 nodes (our rows 208, 218). H∞ starts at 16, so nothing changes in it.

## The scan again

[`witness.cpp`](allcat_A/witness.cpp), written before I opened any program in `src/catpos/allcat/`. No joinings at all. It fixes the node on its place, looks at the smallest and the largest edge sum still missing, lists all ways to realise each, and branches on the shorter list (so the longest and the shortest edges come first). Random order, restarts. One labelling settles n pairs, and its inside out n more; both are tested.

| nodes | trees | pairs (node, place) | labellings used | exceptions (all places / half) | open |
|---|---|---|---|---|---|
| 16 to 22 | 14,051 | 3,033,921 | 259,930 | 67 / 39 | 0 |
| 23 | 8,900 | 2,374,308 | 188,383 | 33 / 18 | 0 |
| 24 | 14,445 | 4,194,046 | 320,429 | 0 | 0 |
| 25 | 23,256 | 7,324,328 | 544,845 | 38 / 20 | 0 |
| 26 | 37,701 | 12,837,886 | 922,454 | 0 | 0 |
| 27 | 60,813 | 22,325,177 | 1,563,343 | 45 / 24 | 0 |
| 28 | 98,514 | 38,882,530 | 2,636,241 | 0 | 0 |
| 29 | 159,094 | 67,341,486 | 4,419,175 | 51 / 30 | 0 |
| 30 | 257,608 | 116,660,862 | 7,429,613 | 0 | 0 |
| 31 | 416,325 | 201,272,681 | 12,544,284 | 60 / 32 | 0 |

No labelling failed the test. No pair was left open at any of these sizes, so the two pairs the writer had to finish with a longer search (26 and 30 nodes) are covered here too.

**The list of trees** was checked apart: [`trees.py`](allcat_A/trees.py) grows all such trees leaf by leaf up to isomorphism, 3 to 17 nodes, and gets the same numbers as the words up to reversal. It also counts the exceptions from their wording.

**Small sizes, complete.** At 7 to 15 nodes I ran the search to its end, and a second method ([`position.cpp`](allcat_A/position.cpp)) that lists *all* α-labellings walking along the spine. They agree at every size (22, 33, 36, 54, 55, 70, 46, 11, 15 missed pairs). Counted over half the places, 10 to 15 nodes give 41, 38, 44, 35, 7, 9: the writer's numbers. The full list: [`misses_7_15.txt`](allcat_A/misses_7_15.txt) (nodes, inner path, node, place, size of side; nodes 0 … along the spine from an end leaf, then the leaves). At 16 and 17 nodes complete search gives 0 and the 18 of kinds (i), (ii).

## The two counting arguments, line by line

**(i) Right.** Let v be the only node with two neighbours, on place t; all others have 1 or 3. Each place is counted once per edge at its node, so mod 2 the sum of all edge sums is A(A−1)/2 + B(B−1)/2 + t. In an α-labelling it is 0 + 1 + … + (n−2) = (n−1)(n−2)/2 = A(A−1)/2 + B(B−1)/2 + (A−1)(B−1). So t ≡ (A−1)(B−1). The write-up only cites the rule and leaves out why the right side is even; here it is: count the edges at the other side W, where all nodes have 1 or 3 neighbours: n − 1 ≡ |W|, so v's side has n − |W| nodes, an odd number, and (A−1)(B−1) is even. **t is even.** ∎ The argument uses neither the caterpillar shape nor the size: it holds for every tree whose nodes have 1 or 3 neighbours, v aside. **Classical**: Anick 2016, Theorem 3 (a unique node of even degree always gets an even label; our notes, `papers_read_2.md`); with |W| even, even label and even place are the same thing. ALLCAT.md could cite it. That v's side is odd also makes the set 0, 2, 4, … symmetric, as turning inside out demands.

**(ii) Right.** Path of 4k + 1 nodes, the ends' side has 2k + 1 nodes, the other 2k. Twice all places: 2·[k(2k+1) + k(2k−1)] = 8k². Edge sums: 0 + … + (4k−1) = 8k² − 2k. The difference, 2k, is the sum of the places of the two ends. Two different nodes on one side, so neither is on k. ∎ For 4k + 3 nodes the same count gives 2k + 1, an odd number, and for an even path the ends lie on different sides, so nothing is excluded there: (ii) is complete as stated.

**Against Cattell 2007, Theorem 2** (from our notes, `papers_read_2.md`; I did not reopen the paper). He gives labels, we give places. On an odd path the ends' side is the larger one. If it has the low labels, place k is label k; if the high ones, label 3k. These are his exceptions i = s and 3s for the ends of the path with 4s edges. His exception "smaller side, label (n−1)/2" is no missed place: that label always belongs to the larger side. The rest (5, 6, and the unprinted 9 nodes) is below 16. **So (ii) is the whole list for paths from 16 nodes on, as claimed.**

**H∞ contains Conjecture H:** yes, with N = 16; kind (ii) has three bare nodes in a row and is outside H.

## Trying to break H∞ at 32 to 61 nodes

Every node on every place, again without joinings. Pairs left at the first limit were run longer (`pairs` mode); all were found.

| trees | number | pairs | left at first, then found | impossible or open |
|---|---|---|---|---|
| **every** tree with exactly one leafed inner node, 32 to 60 nodes | 631 | 736,879 | 8 | 0 |
| adversarial words ([`hard.py`](allcat_A/hard.py)): long tails, a run at each end, one long run inside, 2 to 4 leafed nodes, fully leafed with a short gap; 32 to 48 nodes | 1,700 | 1,382,512 | 6 | 0 |
| the same, 49 to 60 nodes | 480 | 716,272 | 38 | 0 |
| the same, other seeds, 32 to 61 nodes | 332 | 346,922 | 14 | 0 |

The three hardest (0.6 to 12 million steps) were all the end of a path or of a bare tail; the hardest one is near the middle place, the spot the writer names. The first row is my own lead: with one leaf added anywhere, the rigidity of the path is gone at once. **Observation** (32 to 60 nodes, all such trees).

## Not checked

* The big trees of 45 to 180 nodes by joining alone, the 63 tail ends, A″ and the thresholds of §2, the size certificates of §3 (slopes 0.24, 0.22). One writer, one program, as the page says.
* I did not read the writer's programs, before or after.
* The searches in the range 16 nodes and up only *find* labellings; that (i) and (ii) are impossible there rests on the two counts above, not on the program.

## Commands

```sh
cd tools/meet/referee/allcat_A; g++ -O3 -march=native -std=c++17 -fopenmp -o /tmp/wit witness.cpp; g++ -O3 -march=native -o /tmp/pos position.cpp
for n in 7 8 9 10 11 12 13 14 15 16 17; do /tmp/wit complete $n; done; for n in 7 8 9 10 11 12 13 14 15; do /tmp/pos $n; done
for n in $(seq 16 31); do /tmp/wit all $n; done            # 26: 40 s, 28: 3 min on 4 cores, 31: 19 min on 3 cores
python3 trees.py 17; for n in $(seq 32 48); do python3 hard.py $n 100 7$n; done | /tmp/wit words 300000 3 | tee /tmp/o
awk '/^OPEN/{print $2,$4,$6}' /tmp/o | /tmp/wit pairs 2000 50000000
```
The rows to 28 nodes were run with a first restart limit of 300 steps, the later ones with 60 (`long l=` in `run`); this changes the number of labellings used, not the result.
