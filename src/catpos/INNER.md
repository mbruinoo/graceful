# A demand about a node inside the spine: first candidates

**Found (24 Dec 2026).** One candidate survives a coarse test, one is dropped. Neither is argued or refereed.

> **Candidate V′** (**Conjecture**, thin evidence). *Words without 0 0 0. The first step stands on place 0 or 1, and any other spine node v stands on any place t ≥ τ(n) of its side, parity exceptions and a few near the ends aside.* A′ is the case "v = last step".

It is A′ with the asked node moved inside. Why it is worth a unit: given V′, A′ and [Statement N](../../notes/proofs/aprime_24dec.md) (an end takes every place, itself a **Conjecture**), **one cut gives all but 0.2 to 0.5% of the pairs (v, t)** with both ends free, in the counting model below.

![near end low, v inside](../../figures/inner_candidate.png)

## Evidence

**Is it true at small sizes?** Search, random words ([`inner_truth.cpp`](inner_truth.cpp)); "open" = not found:

| nodes | first step within the first | v on | words | pairs | impossible | open |
|---|---|---|---|---|---|---|
| 18 | 2 places | any place | all 760 | 72,837 | 1,883, of these 1,867 with v on 0 or 1 | 322 |
| 20 | 2 | t ≥ 4 | 400 | 28,745 | 1 (001001001010010, step 2, place 8 of 0 … 9) | 0 |
| 24 | 6 | any place | 200 | 35,020 | 0 | 77 |

At 24 nodes with 2 places the run did not finish. Parity exclusions are not separated out in these counts.

**Does it pass a cut?** *Counting only: sizes and thresholds, parity ignored* ([`inner_low.py`](inner_low.py)); random words, pieces of 24 nodes or more, first step within the first 2 places (within the first 6 the numbers are nearly the same):

| nodes | τ(n) | V′ not given again by one cut | places of v not given, ends free |
|---|---|---|---|
| 100 | ⌊0.32 n⌋ − 3 | 30% | 0.45% |
| 200 | ⌊0.32 n⌋ − 3 | 16.5% | 0.40% |
| 400 (6 words) | ⌊0.32 n⌋ − 3 | 8.9% | 0.24% |

So V′ → "every place" nearly works, and **V′ → V′ does not close by one cut yet**. The missing share halves when n doubles, which suggests loss near the ends of the spine; pieces of 6 nodes instead of 24 bring it from 30% to 7% at 100 nodes. Those are tasks for a Tail Lemma. A second loss: with the first step kept low, the outer piece x needs P ≥ μ(|x|) + 2 or so, and the printed cases have t just above τ.

## Dropped

*"v on any place, first step within the first C places (or not on the last α of its side)", no threshold for v* ([`inner_wish.py`](inner_wish.py)). It gives every pair (v, t) at the top, but does not reproduce itself: in the printed cases (60 nodes) what is missing is nearly always t = 0 … C − 1, v and the first step at the same extreme. Nested cuts lower one of the two each time and run out. No counterexample is known at 24 nodes with C = 6, so it is the method that fails, not shown the statement. The threshold in V′ is there for this reason.

## Next

1. Truth of V′ at 24 to 28 nodes for all words, parity rule built in, to see what τ and which exceptions are right.
2. The end cases by tables (v within some 25 nodes of an end), then count again what one cut misses, with parity.

| Handle | Plain meaning |
|---|---|
| word, step, place, μ, A′, N | as in [`aprime_24dec.md`](../../notes/proofs/aprime_24dec.md) |
| τ(n) | the lowest place asked of v |
| counting model | a cut is accepted if all places asked for lie in the ranges of A′, N and V′; no labelling is built |

```sh
cd src/catpos; python3 inner_low.py 0.32 2 100 60 24        # slope, C, nodes, words, least piece
python3 inner_wish.py 0 0 60 40 8 3 show                    # the dropped one
# inner_truth: needs the tables of notes/proofs/check_aprime (tables 25 400 3 FILE), then: inner_truth FILE 20 2 400 4
```
