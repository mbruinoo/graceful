# The base of Statement A

24 Dec 2026. Follow-up to [SUM.md](SUM.md) §3 and §5.

**Result.** The missing base is no longer needed as stated. With a slightly higher threshold the base closes completely, by program, and the cut lemma still works:

> **Statement A′.** Words without 0 0 0, n ≥ 28 nodes. One end of the inner path stands on place 0 or 1; the other end can stand on any place q ≥ **μ(n) = ⌊8n/25⌋ − 3** of its side. Left out: demands excluded by the parity rule. (For 18 to 27 nodes: any q ≥ 4.)

μ is about 0.32 n where λ is about 0.29 n: μ(48) = 12 (λ = 11), μ(72) = 20 (18), μ(100) = 29 (25).

| Claim | Status |
|---|---|
| A′ for 28 to 107 nodes, every word | **Observation**: complete, one chain of programs, nothing assumed; the complete searches at 18 to 27 nodes are the starting point |
| A′ for all n | complete argument (computation to 107 nodes, cut lemma from 96 on), **not refereed**: **Conjecture** until it has its readers and a second program |
| A with λ, base 28 to 82 | open, and no longer needed: 48 to 62 and 72 to 82 close given 28 to 47; q = 4 to 7 at 28 to 47 and q = 11 to 13 at 63 to 71 do not close by one cut |
| Conjecture H | still **Conjecture**: the step from A′ to every place of every node (SUM.md §4) is a computation on samples, not an argument |

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, 1, 0 | the spine from one end; 1 = a node with a leaf, 0 = a bare node | 1 0 1 has 5 nodes |
| demand (p, q) | first spine node on place p, last on place q, counted from the outer end of their sides | p = 0, q = 12 |
| threshold | the lowest q that is claimed | μ(48) = 12 |
| beginning x, ending y | the two pieces of a cut; z = last node of x, u = first of y; u on place d, z on depth d | 1 1 0 \| 1 1 |
| free bare node | a bare inner node not beside a bare end. If a piece has one, parity excludes nothing | the 0 in 1 0 1 1 |
| merged beginnings | two beginnings with the same sizes, the same last letters and a free bare node are treated as one | see §1 |
| F | the family 1^(q−1) 0 1^b with ends on 1 and q ([SUM_PARITY.md](SUM_PARITY.md)) | 1^19 0 1^22, q = 20 |

## 1. Why the base is small after all

There are about 10⁹ words at 55 nodes. But a cut after x works or not depending on x, the sizes and q. What follows does not matter, as long as it holds a free bare node: A′ on the smaller piece takes care of it. So:

1. Read words from one end, letter by letter. After each letter ask: does a cut here work, whatever follows? If yes, stop. ([`basewin.cpp`](basewin.cpp))
2. At most nine endings have no free bare node: 1^j with nothing, 0 or 00 on each side. Follow those one by one.
3. For beginnings of at most 25 nodes use the exact table of reachable places (complete tables to 16 nodes; from 17 to 25 a search, where "not found" counts as "no"). A longer beginning matters only through its two side counts, its last two letters and whether it has a free bare node, so merge equal ones. ([`basemerge.cpp`](basemerge.cpp))
4. Do the same from the other end. A demand is settled if one of the two walks has nothing left.

The merged walk has 10⁴ to 10⁶ states per size instead of 10⁹ words.

## 2. The runs

| nodes | what was left after one cut | how it was settled |
|---|---|---|
| 18 to 27 | – | complete search (referee A: 18, 20, 22 to 27; 19 and 21 here: 12,500 and 31,575 demands, 0 open) |
| 28 to 43 | 41,867 words with p, q, all at the lowest q: 3 at 28, 186 at 31, 2 at 33, 556 at 34, 43 at 36, 992 at 37, 2 at 40, 16,506 at 42, 23,577 at 43 | all labelled by search and tested from the definition, 0 wrong ([`basesettle.cpp`](basesettle.cpp)) |
| 44 to 107 | one word at 49 (010101011101^16, p = 0, q = 12), and F | the word by search. F: 4,417 of 4,420 at 28 to 300 nodes from small tables ([`onebare.cpp`](onebare.cpp)), the other 3 (29, 31, 33 nodes) by search |

Sizes 44 to 92 use tables to 25 nodes, 93 to 107 to 22.

## 3. The cut lemma for μ, n ≥ 96

As in SUM.md §3, with μ for λ. Three facts are used.

* μ(a + b) ≥ μ(a) + μ(b) + 3, as ⌊8(a+b)/25⌋ ≥ ⌊8a/25⌋ + ⌊8b/25⌋. For a piece of 24 nodes the threshold 4 is what the formula gives; for 25 to 27 it is lower than the formula.
* μ grows more slowly than n/3, the least size of a side: ⌈(m − 1)/3⌉ − μ(m) ≥ 2 for m ≥ 28.
* μ ≥ λ from 36 nodes on.

**Case 1, y has at least 24 nodes.** The number of d is at least (q − 1) − μ(|x|) − μ(|y|) ≥ 2. Unchanged.

**Case 2, y₀ has at most 23 nodes.** This is where λ < 7n/24 was convenient. Ask instead: is there, for every ending, a cut that works? Here x is large and is asked for only "first node on p, z on depth d" with d up to (size of z's side) − 1 − μ(|x|). z's side has at least (|x| − 1)/3 nodes, and if it is the larger side of w it has at least n/2 minus what y uses. So the walk from the last node does not depend on how the nodes are split over the sides.
* 97 to 900 nodes: run, 804 sizes, nothing left. The walk stops at a Case 1 cut only if y has at least 30 nodes, which leaves room for the parity moves.
* Beyond 900: take y with 750 or 751 nodes. At least (750 − 24)/3 = 242 nodes on G lie between y₀ and the cut, and μ(750) = 237. The 5 to spare cover a parity move of three steps.

**Parity.** The moves of [referee A, §4](../../tools/meet/referee/sum_A.md) and [SUM_PARITY.md](SUM_PARITY.md) apply: the pieces that are nearly all leafed satisfy the lower threshold λ − 1, and μ ≥ λ. F itself holds from λ on.

## 4. Does μ still give what A was for?

[`fromaxis.cpp`](fromaxis.cpp) (SUM.md §4), same words, both thresholds, pairs (node, place) not reached:

| words | with λ | with μ | of |
|---|---|---|---|
| 40 random, 100 nodes | 8 | 9 | 204,838 |
| 40 random, 130 nodes | 23 | 37 | 343,268 |
| 40 random, 150 nodes | 17 | 17 | 456,930 |
| built, bare nodes switching sides | 52 | 68 | 126,079 |

So nothing is lost in practice. The few that are missed were missed before.

## 5. Where to attack, and what is not checked

* **No reader yet, and one program.** `basewin.cpp` and `basemerge.cpp` share the table and the parity rule. A second program should rebuild the tables and rerun 28 to 107.
* The claim "what follows does not matter" rests on the parity rule: a piece with a free bare node is never excluded.
* Case 1 with parity (T1 to T4) is a hand argument with no second reader. The full runs, 28 to 107 nodes, include parity and do not use it.
* The stop at 30 nodes in Case 2, and the 5 to spare beyond 900.
* SUM.md §4 by hand: now the largest hole between here and Conjecture H.

## Commands

```sh
cd src/catpos && mkdir -p out
F="-O3 -march=native -std=c++17 -fopenmp"; for p in exact basewin basemerge basesettle onebare; do g++ $F -o out/$p $p.cpp; done
out/basewin tables 16                                                        # 11 s
for m in $(seq 17 25); do V=1 out/exact $m 0 5000 0 > out/bad$m; done         # 24 and 25 nodes: 2 to 5 min on one core each
export MU=8/25/3
for n in $(seq 28 43); do LIST=1 out/basewin $n $n 25 6000000; done > out/K; grep LEFT out/K | out/basesettle 3000000
out/basemerge 44 92 25 25; out/basemerge 93 107 22 22                         # about 3 min on 4 cores
CASE2=1 out/basemerge 97 900 18 18                                           # 45 s
FMU=1 out/onebare 18 300 | grep LEFT | out/basesettle 3000000                 # F
out/basemerge 28 107 25 25                                                   # the merged walk alone: also shows what it leaves at 28 to 43
```

Tables: rebuilt by the first two lines in under 10 minutes, so not in the scratch store.
