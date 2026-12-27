# Referee A on Statement D: lobsters with letters 0 to 3 (26 Dec 2026)

**Statement D stands with repairs: no gap found.** The repairs (§1) are wording only. I reproduced every part with my own programs except the base at 41 to 49 nodes and at 54, where I stopped my run when reader B's own base program had covered these sizes ([`lobster_deg3_27dec.md`](../../../notes/proofs/lobster_deg3_27dec.md); I have not checked B's run).

Under review: [`DEG3.md`](../../../src/lobster/DEG3.md) §1 to §5 and §7. §6 (000) is not part of D and was not refereed. Programs: [`work_deg3_A/`](work_deg3_A/), written from the text before I opened the writer's code; they share no code with it. By the house rule D is not **Proved** yet: reader B still has to write the clean proof.

| Part | Verdict |
|---|---|
| Tools 1 and 2, reduction to p ≤ q and p ≤ 4 | **NO GAP FOUND** |
| Certificate: 604,139 blocks and 29,923 cut pieces | all pass my test from the definition |
| Step for n ≥ 75 | reproduced: 0 pairs open, deepest reading 75 nodes |
| Parity: rule, finite list of middles | **NO GAP FOUND**: by hand, and 3,387,671 pairs of words |
| Base 22 to 24 nodes | complete: exactly the first exception |
| Base 25 to 40, 50 to 53 and 55 to 74 nodes | complete: exactly the second exception |
| Base 41 to 49 and 54 nodes | not run by me |
| The two exceptions | impossible, by complete search |

## 1. Lines to repair

1. **§2, "Large q".** The text says that being the top place is tried for the large q. It has to be tried from q = 24 on: at 75 nodes a side can have as few as 25 nodes (my count), so q = 24, …, 29 can already be the top place. `drive.cpp` does try it (from q = 5). Say so.
2. **§2, "Places asked of the rest exist".** A cut may ask for place 7, and a side can have exactly 8 nodes at 23 to 25 nodes. Then 7 is the *top* place, and an end leaf there makes more places known. In the step this cannot happen (a rest of 47 nodes has at least 16 nodes on each side); in the base the parity rule must see it as the top place. Also say that two equal places on one side are never asked for.
3. **§3, "with 3 inner letters or more".** The base uses the list of kinds for shorter rests too, so two inner letters 0 0 need a word: they are of neither kind, yet put a node with 2 edges on both sides. Such a word is still never bound, because each end of 3 letters has a letter that is not 0, and its leaf is an unknown node with 1 edge (`in00`: 0 of all such words). With this line the list is right for every number of inner letters.
4. **§7, "upper bounds".** The rows at 20 and 21 nodes are exact (§3 below).
5. **§4, "Not checked".** The last two gaps named there are now closed, except at 41 to 49 and 54 nodes (which reader B covers): the base has a second program, and the pairs of 22 to 24 nodes are confirmed (§3 below).

None of these changes a claim.

## 2. The step

| What | Program | Result |
|---|---|---|
| certificate, tested from the definition | `certA` | 634,062 pieces, 0 wrong |
| my own blocks to 15 nodes, all of them | `blocksA` | 28,663,338 codes at 15 nodes |
| my own tables of pairs to 23 nodes, used as cut pieces | `tabA` | no entry contradicts parity |
| reading from both ends, every word of n ≥ 75 | `stepA` | **0 open**; 532,934,691 readings kept, 4,023,310,944 more in orders given up; deepest 75 |

*What is read.* 55 groups of pairs (one p, one or a few q), ends on the same side or not, q up to 63 one by one, and separately q as the top place. Beyond 63 nothing changes: a cut piece has at most 27 nodes, at most 18 on one side. The end to read next is chosen branch by branch, so the order is not the writer's.

*What a closed branch means.* For each kind of unread middle (no kind; 1s and 3s; 2 and 0 in turn, by first letter and length mod 4) the pair is excluded for the word itself or some tool has a rest that is not. A tool counts only if three read letters stay at each end of the rest. No rest has fewer than 47 nodes, so no exception can be a rest.

*Not independent.* My reader used the writer's larger blocks (17 to 28 nodes) as a list of pieces, each tested by me. It does not take the writer's word that the list is enough.

## 3. The base

**22 to 24 nodes.** My tables derive most pairs from smaller words; the rest get a complete search each (`exactA`).

| nodes | words | pairs asked, p ≤ q, p ≤ 4 | excluded | searched | impossible |
|---|---|---|---|---|---|
| 22 | 377,738 | 14,721,264 | 3,434 | 149,601 | **2**: 3 1 3 1 3 1 3 on (2, 4) and (3, 5) |
| 23 | 694,768 | 28,813,544 | 5,716 | 175,526 | 0 |
| 24 | 1,277,879 | 56,191,124 | 6,142 | 202,307 | 0 |

**From 25 nodes.** `baseA` reads every word of the size and closes pairs with tables or with D at a smaller size. The two exceptions are never used as rests, and a rest that parity can bind gets the full rule. Each pair left is searched directly: it ends with a labelling tested from the definition, or with a complete search.

| nodes | words read whole | pairs searched | impossible |
|---|---|---|---|
| 25 | 2,350,385 | 214,582 | **1**: 3 1 3 1 0 1 3 1 3 on (2, 3) |
| 26 | 4,323,032 | 212,097 | 0 |
| 27 | 7,951,295 | 217,383 | 0 |
| 28 | 14,624,713 | 221,095 | 0 |
| 29 | 26,896,624 | 214,238 | 0 |
| 30 | 49,450,762 | 199,758 | 0 |
| 31 | 90,600,206 | 189,614 | 0 |
| 32 | 160,955,953 | 178,226 | 0 |
| 33 | 253,816,085 | 173,749 | 0 |
| 34 | 339,860,621 | 185,941 | 0 |
| 35 | 375,391,460 | 220,763 | 0 |
| 36 | 393,124,865 | 306,690 | 0 |
| 37 | 409,967,002 | 478,711 | 0 |
| 38 | 457,221,218 | 766,286 | 0 |
| 39 | 589,521,612 | 998,481 | 0 |
| 40 (in 55 groups of pairs) | 3,874,221,107 | 378,874 | 0 |
| 50 (in 55 groups) | 339,854,711 | 3,147 | 0 |
| 51 (in 55 groups) | 319,813,898 | 4,708 | 0 |
| 52 (in 55 groups) | 304,620,730 | 3,275 | 0 |
| 53 (in 55 groups) | 293,205,451 | 4,534 | 0 |
| 55 to 74 (in 55 groups) | 136,127,667 | 87 | 0 |

With 55 groups a word is counted once for each group that reaches it.

*The search.* `exactA` places the edges of sum 0, 1, 2, … and remembers states that failed (by a 128-bit key). From 37 nodes on it also tries random orders, each with a cap; a pair no capped round settles would be listed as UNSETTLED, and there is none. Against my complete tables at 9, 12, 14 and 16 nodes it gives the same answer on 55,400 random questions, 16,241 of them "impossible". 15,000 random "possible" entries of my tables at 18, 20 and 22 nodes were all labelled by it. The complete tables themselves agree in count with a brute force over all orders at 5 to 8 nodes.

**The exceptions.** 3 1 3 1 3 1 3 on (2, 4) and (3, 5): impossible (13,391 and 15,712 states). 3 1 3 1 0 1 3 1 3 on (2, 3): impossible (30,652 states). The words of 28 and 34 nodes that continue the first one are labelled on both pairs, as the text says.

**22 is the right start.** At 21 nodes 44 questions with a letter 3 and p ≤ q, p ≤ 4 are impossible though parity allows them; at 20 nodes 176. The table in §7 (17 to 21 nodes, five pairs) comes out the same in every entry (`smallA`, each "impossible" a complete search). Its rows at 20 and 21 nodes, given there as upper bounds, are exact.

## 4. Parity

* **The rule.** Σ (degree − 1)·place = (A − 1)(B − 1): the sum of all edge sums less the sum of all places. Correct. At 4 to 13 nodes no excluded pair is met by any labelling (complete lists).
* **The kinds of middle, by hand.** An inner 1 or 3 puts a node of odd degree on both sides, so no unknown node may have 2 edges: no inner 0 or 2. Without 1 and 3: two 2s must be on the same side and a 0 on the other, so neighbours differ. This leaves 1s and 3s, or 2 and 0 in turn, and 0 0 alone, which is never bound (repair 3).
* **Only sizes mod 4 matter.** For 1s and 3s each letter adds an odd number to both sides, and only A, B mod 2 enter. For 2 0 2 0 the sum of one whole side enters, A(A − 1)/2, which has period 4 mod 2; four more letters add 4 to each side. Correct.
* **By program** (`parF`). The formula by class against the full rule on the whole tree, for two words of the same class with different middles: 3,387,671 pairs of words, 438,424 bound cases, 176,251 excluded, 0 differences. Of 3,042,150 words with at least 3 inner letters of neither kind none is bound.
* **Hunt for a wrong exclusion or a missed one.** 6,755 allowed pairs on 400 words of 25 to 40 nodes, regular runs between awkward ends: 3,813 were settled in the time given, all possible, by direct search that uses neither tool.

## 5. Whole labellings

`buildA` takes the word apart by the two tools down to small rests, puts the places together and tests the whole from the definition. 75 to 300 nodes, 20 pairs per word:

| words | labellings built and tested | not built | excluded |
|---|---|---|---|
| random letters, 997 words | 19,909 | 0 | 0 |
| one regular run between awkward ends, 574 words | 11,436 | 0 | 879 |
| mixtures of runs, 802 words | 16,010 | 0 | 0 |

## 6. Own lead: both ends far from the extremes

**Observation (22 to 24 nodes, class D).** Every pair of places, not only those of D, is possible unless parity excludes it, except pairs with one end on an extreme place and the other within 4 of it, the first exception of D, and two pairs at 22 nodes: 3 0 0 2 3 1 0 1 3 on (6, 7) and 3 1 0 1 3 1 0 1 3 on (6, 8). At 23 and 24 nodes there is no such exception. (51,057, 126,578 and 400,310 pairs needed a search; each is labelled or has a complete search.) At 26 to 40 nodes 1,858 random such pairs were labelled and none was found impossible; 3,142 were not settled in the time given.

So the condition min(p, q) ≤ 4 in D is a limit of the method, not of the lobsters. The same was seen for class K in `ANYLETTERS.md` §8. With both ends free to be anywhere, two such lobsters could be joined at inner nodes.

## 7. Not checked

* Base sizes 41 to 49 and 54: my run was stopped before them; no result of mine.
* §6 (three bare nodes in a row), the literature (§9), the picture.
* The writer's base run and its lists: not rerun. `drive.cpp` was read in part after mine were written; `second.cpp`, `one.cpp`, `places.cpp` were not opened.
* That blocks to 28 nodes are *needed* (§7): not tested.
* The writer's exact tables to 24 nodes: not compared entry by entry; mine replace them.
* The memory of failed states uses a 128-bit key, not the state itself. This touches only the word "impossible" (3 pairs), never a labelling. Without the memory those searches were not run to the end.

## 8. A mistake of mine, corrected

My first base program closed pairs of a *whole* word with tools that had been accepted for unread middles of no kind. For a regular word that ignores parity. The sizes 25 and 26 were run again after the correction (128 more pairs at 25 nodes went to the search); no result changed. The step never used that path.

## 9. How to run

```sh
cd tools/meet/referee/work_deg3_A; D=/tmp/base; mkdir -p $D      # certificate.gz: deg3/certificate.gz in the scratch store
for f in blocksA certA tabA stepA baseA exactA buildA parF small in00 smallA huntA tabcheck; do g++ -O3 -march=native -std=c++17 -pthread -o $D/$f $f.cpp; done
$D/blocksA 15 $D/b15                                             # all blocks to 15 nodes, 7 min on 4 cores
zcat certificate.gz | $D/certA $D/cb $D/cc                       # tests the certificate, 2 s
$D/tabA 24 16 $D/T24 $D/b15 $D/cb > $D/left24                    # tables; pairs left at 22 to 24 nodes, about 10 min
$D/exactA 60000000 4 < $D/left24                                 # prints only what is impossible
$D/stepA 28 B:$D/b15 B:$D/cb C:$D/cc T:$D/T24                    # the step, about 30 min on 4 cores
./runbase.sh $D 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39      # base, one size at a time
./runbase.sh $D 40:g 41:g 42:g 43:g 44:g 45:g 46:g 47:g 48:g 49:g 50:g 51:g 52:g 53:g 54:g 55-74
$D/parF 1 3000000; $D/buildA 11 100000 75 300 1 20 20 B:$D/b15 B:$D/cb C:$D/cc T:$D/T24
```
