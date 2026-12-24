# Referee A: the base and the cut lemma of BASE.md (Statement A′)

**Verdict: stands with these repairs.** A second, separate program gives the same base: every word without 0 0 0 at 28 to 107 nodes, every place from μ(n) = ⌊8n/25⌋ − 3 on, nothing open. The same program run on, parity included, closes every demand at 108 to 400 nodes and every Case 2 demand at 401 to 950. The hand part is right with two small corrections (§3, §4), neither of them fatal. No counterexample.

*Written before reader B. Reader B has since given a clean proof with a new Case 2; my check of that is in §7: it holds.* At the time of §§1 to 6, family F and the parity moves were hand arguments that only the two of us had compared. Conjecture H stays a **Conjecture**.

| Item | Verdict |
|---|---|
| Base, 28 to 107 nodes | **holds**, own program (§1) |
| "A cut depends only on the beginning, the sizes and q" | **holds**, tested on full words (§2) |
| Leftover words at 28 to 43, and the one at 49 | **holds**: own list, all labelled (§1) |
| The two parity rules | **the same** on 1,075,434 pairs, all words to 22 nodes: 738 excluded by both, 0 differences |
| Cut lemma, three facts, Case 1 | **holds** (§3) |
| Cut lemma, Case 2, 97 to 900 nodes | **holds**, own program to 950 |
| Cut lemma, Case 2, hand estimate beyond 900 | **slip, harmless**: 3 to spare, not 5 (§3) |
| Parity moves with μ for λ | **one gap, one-line repair** (§4) |
| A′ gives "every node takes every place" | open; first opinion in §5 |

Programs: [`base_A/`](base_A/). They were finished before I opened any program of the worker's; I then lifted his parity rule, word for word, for the comparison above.

## 1. The base

*What is different from the worker's program.* Tables for pieces of 1 to 25 nodes come from my own search on edge sums ([`tab.cpp`](base_A/tab.cpp)); "not found" counts as "no". The walk ([`walk.h`](base_A/walk.h)) works size by size, with both ways of joining (beginning outside or inside) at each cut. The starting point, q ≥ 4 at 18 to 27 nodes, is my own complete search at every size; 19 and 21 are new here (12,500 and 31,575 demands, 0 open, the worker's numbers).

| nodes | left after one cut | settled |
|---|---|---|
| 28 to 43 | 41,623 words with p, q, all at q = μ(n): 22, 0, 0, 1, 0, 0, 517, 0, 0, 996, 0, 2, 2, 0, 16,506, 23,577 | all labelled by search and tested as graceful labellings with a gap, 0 wrong |
| 44 to 107 | the word 010101011101¹⁶ at 49 nodes (p = 0, q = 12), and members of F | that word and all 314 demands of F at 29 to 107 nodes: labelled and tested, 0 wrong |
| 108 to 400 | members of F only | F: §4 |

*His list has 41,867, mine 41,623.* The totals agree exactly at 42 and 43 nodes, and at 29, 30, 32, 35, 38, 40 and 41. At the other sizes the lists differ because "not found within the limit" depends on the search. Both lists are settled completely, so nothing hangs on this.

## 2. The reduction to beginnings, tested directly

[`direct.cpp`](base_A/direct.cpp) does not walk: it takes a full word and tries every cut on it.
* *All words:* 28 to 37 nodes (3,335,539 words, 67.0 million allowed demands). The 1,536 demands without a cut are exactly those of my list, word for word.
* *Random full words,* 44 to 107 nodes: 1,500,000 words, 17,548,365 demands, 134 without a cut, all in F.

*Why it holds:* a beginning enters a cut only through the places it allows, and beyond the tables these depend on its sizes, on parity, and on nothing else. A piece with a bare inner step not beside a bare end is never excluded. The other endings are (–, 0, 00) 1^j (–, 0, 00), at most nine for each size, and are followed one by one.

## 3. The cut lemma from 96 nodes

* *μ(a + b) ≥ μ(a) + μ(b) + 3:* holds, also with 4 for pieces of 24 to 27 nodes.
* *Room on a side:* ⌈(m − 1)/3⌉ − μ(m) is at least 4 from 24 nodes on; the text needs 2.
* *μ ≥ λ:* holds from 24 on, not only from 36.
* *Case 1:* at least q − 1 − μ(|x|) − μ(|y|) ≥ 2 values of d. |x| ≥ 39 at 96 nodes. Holds.
* *Case 2 by program:* the stop at an ending of 30 nodes is right. A parity move takes at most 3 steps' worth of nodes from y in Case 1, so y keeps at least 24. Endings y₀ of up to 29 nodes then belong to Case 2; they have at most 19 nodes on G, and his run covers up to 22 places above q. My run ([`big.cpp`](base_A/big.cpp)) has the same range, treats each split of the sizes separately, and leaves nothing.
* *Case 2 beyond 900:* **slip.** The estimate (750 − 24)/3 = 242 is for y₀ of at most 23 nodes. With the stop at 30, y₀ can have 29, and only ⌈720/3⌉ = 240 nodes on G are sure. μ(750) = 237, so **3** are to spare, not 5. A move of three steps costs at most 3, as a step adds at most 1 on G. So it is enough, with nothing left. *Repair, if room is wanted:* take y with 900 or 901 nodes from n = 1,000 on.
* x has room: (|x| − 1)/3 − 2 ≥ μ(|x|), always.

## 4. The two parity arguments compared

[My §4](sum_A.md) and [`SUM_PARITY.md`](../../../src/catpos/SUM_PARITY.md):

| Case | Where they agree | Where they differ |
|---|---|---|
| T1 | same cuts: one step later if G_x = q − 1, one earlier if G_x = q | if y becomes too short: he changes to Case 2, I move on inside Case 2; both work |
| T2 | same cut, two steps later | he uses the table for 1¹¹, I use Case 2; with A′ from 18 nodes on neither is needed |
| T3 | same cut, one step earlier; both need the lower threshold for 0 1^k | I list 0 0 1^k as a family too; he does not need it, as P = q − 1 there |
| T4, and T2 in Case 2 | same cure | missing in his first version; corrected there |
| F | **the same cut**: two steps before the bare node, last node on place 2 | he: three helper claims, tables to 300, then induction. I: five families, base 24 to 82 |

* His helper claims hold line by line: the peel 1¹² with p at both ends exists for p = 0, 1, 2 (in my table), and the counts of d are right. "The last misses are at n = 94 (C1)" are not real misses: by direct search nothing is missing from 24 nodes on.
* **Gap when λ is replaced by μ.** BASE.md says the moves "apply". My §4 treats F with b ≤ 18 by an ending of 58 or 59 nodes, with the last node on 30 − b. Under A′ that ending needs 30 − b ≥ μ(59) = 15, which fails for b = 16 and 18. *Repair:* use the place-2 cut for every b ≥ 11; it asks only for the families at λ − 1. Checked for all 363,124 demands of F at 109 to 3,999 nodes: one of the two moves always fits ([`fmu.py`](base_A/fmu.py)). SUM_PARITY.md's own proof of F does not have this gap.
* My Case 2 moves used that λ is constant from 48 to 71 nodes. μ is not constant there. So for A′ Case 2 with parity rests on the runs (to 950 nodes) and on the 3 to spare beyond.

## 5. Own lead: from A′ to every place of every node

* **An end takes every place: this follows, it seems, by one cut.** Assume A′, and the same statement for smaller words. Random words at 90 to 200 nodes: 18,000 words, 1,294,157 pairs, **0** not given by one cut. At 40 to 60 nodes 674 of 449,824 are not. ([`ends.cpp`](base_A/ends.cpp); **Observation**, conditional on A′.) This was one of the two assumptions of SUM.md §4, and looks like the easy one.
* **An inner node is the real hole.** If a spine node v is always the *end* of a piece (X | M | Y, M by A′ or by table), about a quarter of all pairs (v, place) is not reached, at 90 to 120 and at 180 to 200 nodes alike, and most of these are not near an end of the word ([`inner.cpp`](base_A/inner.cpp)). The reason: the neighbour of v across the cut must stand as deep as v, and the remaining piece may be too small for that. So a statement about a node *inside* a piece is needed. SUM.md §4 brings it in through a short piece in zigzag, which there covers all but a few; that layout is what a hand proof has to be about.
* Leaves were not looked at.

## 6. Not checked

* Demands other than Case 2 above 400 nodes: Case 1 there is by hand (§3, §4).
* F above 107 nodes was not labelled here; it rests on §4 and on the runs in [`sum_A.md`](sum_A.md) (to 160 nodes) and `onebare.cpp` (his, to 300).
* SUM.md §4 and `fromaxis.cpp`. No literature search.

## Rebuild

```sh
cd tools/meet/referee/base_A && mkdir -p out
for p in tab small big direct settle ends inner; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
for n in $(seq 1 16); do out/tab $n 100000000 0; done; for n in $(seq 17 25); do out/tab $n 3000 2; done   # 1 min
out/small 28 43 25 > out/k; out/settle 20000 < out/k          # 5 s
out/big 44 107 25                                             # 15 s
out/big 108 400 18; out/big 401 950 18 22                     # about 25 min on 4 cores
out/direct all 28 37; out/direct rnd 44 107 1500000
out/ends 90 200 6000; out/inner 90 120 60; python3 fmu.py
```
The tables take a minute to rebuild, so they are not in the scratch store.

## 7. Reader B's new Case 2 and main cut (24 Dec 2026, later the same day)

**Verdict: holds.** Attacked: [`aprime_24dec.md`](../../../notes/proofs/aprime_24dec.md) §3 (Tail Lemma) and §5.2 (Case 2), with what they lean on: §1, §2, §4 and the main cut and moves of §5.1. No false step, no counterexample, no repair needed.

**Line by line**
* *Main cut* (last step on G with G_x ≤ q): c ∈ {0, 1}, and c = 1 forces u leafed, as the next step on G must add 2. So T2 cannot occur there. Holds.
* *§5.1:* the counts of d for all four kinds, T1 (both values of c), F and T3, including P for 1^k, 0 0 1^k and 0 1^k. Holds. y keeps at least 24 nodes, as only one move shortens it, by 2.
* *§5.2, side of z:* cut k gives P ≥ |x|/2. Cut k − 1 gives P ≥ (|x′| + 2)/2 or (|x′| + 1)/2, a little more than the text says. Holds.
* *Room in x:* P − 7 ≥ (|x| − 1)/2 − 7 ≥ μ(|x|) from 24 nodes on, and |x| ≥ 34. Holds.
* *T1, T2, T3 in Case 2:* sizes of y at most 29, 31, 31, 32; P after two steps back falls by 1 or 2 and |x| by at least 2 or 3; the shapes above 29 nodes are those of the Tail Lemma. Holds.
* *T4 cannot occur:* right. d ≥ 1 keeps u off place 0, a side of at least 8 nodes keeps it off the last place, and z has depth d ≥ 1 and place at least μ(|x|). So no run at the cut is forced.
* *The list of pieces that are not free, and D for them* (§2): complete and right.

**Tail Lemma, a third program** ([`tail.cpp`](base_A/tail.cpp); plain search, no tables, no joins; reader B's programs not opened): all 136,601 words of 25 to 32 nodes in its scope, **3,818,662** allowed demands, the same number as in the text. All met with 1 ≤ d ≤ 6, each labelling tested, 0 wrong.

**The text of §5 followed literally** ([`newcut.cpp`](base_A/newcut.cpp)): the named cut is made, and range, room, sizes, shape of y and both parities are tested.

| words | words tried | allowed demands | failures |
|---|---|---|---|
| random, 66 to 300 nodes (any density, sides switching, long leafed stretches, nearly all leafed) | 1,500,000 | 21,567,035 | 0 |
| all with at most 3 bare inner steps, 66 to 74 nodes | 128,210 | 4,184,807 | 0 |
| all with at most 2, 81 to 130 nodes | 141,675 | 6,631,202 | 0 |

Every branch occurs in each row, also the rare ones (F, and T1 and T2 together in Case 2), except one: T3 in Case 2. *(Corrected the same evening; this line first said "every branch".)* That branch is empty: t = 0 means that y has just h + 1 nodes on G, no more than y₀; but y = 1^j 0 0 has an even number of nodes, so at least 26, while y₀ has at most 25, and the leafed first step of y adds a node on G. The paragraph in the proof is right but not needed.
*Carried out:* all 41,510 demands of 3,000 random words at 66 to 100 nodes labelled along these cuts, joined and tested from the definition: 0 wrong, none left unlabelled.

**Not checked here:** §8 of that file (Statement N), its base programs, and its pictures. The base to 65 nodes is §1 above; the helpers C, Z, E from 24 nodes on are covered by [`family.cpp`](sum_A/family.cpp), whose threshold is not higher.

```sh
out/tail 25 32                        # about 4 min
out/newcut rnd 66 300 1500000; out/newcut all 66 74 3; out/newcut all 81 130 2; out/newcut rnd 66 100 3000 carry
```

## 8. Statement N (24 Dec 2026, evening)

**Verdict: holds.** Attacked: [`aprime_24dec.md`](../../../notes/proofs/aprime_24dec.md) §8. *Words without 0 0 0, n ≥ 18: with the first step free, the last spine step takes every place of its side; only in 0 1^k is it limited, to exactly the even places.* No false step, no counterexample; one remark, no repair needed. My base takes A′ (**Proved**) as given above 25 nodes, as the text does.

**Line by line, from 95 nodes on**
* *Turning inside out:* G is odd for 0 1^k, for k even and for k odd, so even places stay even. G ≥ 32, q ≥ 16, |x| ≥ 22: right.
* *x asked for one place only:* N for fewer nodes, |x| ≥ 18 always. It allows every d, extreme or not, unless x = 0 1^k. Right.
* *c = 0:* |y| ≤ 3h + 4 (even 3h + 3), and at least 2 values of d. *c = 1:* |y| ≤ 3h + 5, as the leaf of u has one edge only. At q = h the count needs h ≥ 16, and G = 2h + 1 ≥ 32 gives it. This is the tightest place; right.
* *Room for u:* μ(|y|) + 1 ≤ Q − 2 by (M2). Not said in §8, but it is said in §5.1.
* *Parity:* if x is not 0 1^k, only T2 could block, and (∗) excludes it. If x = 0 1^k and y picks, every two-node of w is known unless w = 0 1^m 0 0, which is T3. Right. T3: |y′| = 2h + 4, and y′ is free. Right.
* *y of at most 25 nodes:* x has at least 63 nodes and 21 on each side, so d ≤ 6 always fits; the choice of side for z is not even needed. T2: two steps earlier y is free. T3 is empty here too (§7).

**The exception.** Every other word takes every place. 0 1^k misses all odd places by the mod 2 rule, for every k; complete search for k = 2 to 9 agrees and finds every even place, with one small exception: 0 1⁴ (9 nodes, below the range) also misses place 2.

**Base** ([`nbase.cpp`](base_A/nbase.cpp), reader B's programs not opened)

| nodes | how | result |
|---|---|---|
| 18 to 25 | my exact tables by plain search | all 388,490 pairs (word, place) met |
| 26, 27 | search alone, no A′, no tables ([`nstep.cpp`](base_A/nstep.cpp), `pure`) | all 212,163 and 322,578 met |
| 28 to 57 | walk over endings, not merged; each surviving word then tried at every cut | nothing open |
| 58 to 94 | the same walk, merged | no word survives, nothing open |
| 26 to 32 | cross-check: every word listed and tried at every cut | all 7,186,066 met |

**The text followed literally** ([`nstep.cpp`](base_A/nstep.cpp)): the named cut, the number of d, sizes, shapes and parity.

| words | words tried | pairs | failures |
|---|---|---|---|
| random, 95 to 300 nodes | 400,000 | 38,772,439 | 0 |
| all with at most 2 bare inner steps, 95 to 110 nodes | 42,092 | 2,175,944 | 0 |

The least number of d met is 2, so the count is sharp. *Carried out:* 10,308 pairs in 1,500 random words at 95 to 130 nodes, both pieces labelled by search, joined and tested: 0 wrong, none left unlabelled.

**Own lead: N starts at 13 nodes, not 18.** At 13 to 17 nodes every pair but the odd places of 0 1^k is met too (tables, all 1,390 words). Below that it fails: 01001110 (12 nodes) misses the places 2 and 3, by complete search. So blocks X and Y of 13 to 17 nodes may be used in the inner-node work.

**Not checked:** reader B's `ends.cpp` and `recipe_ends.py`; the inner-node work itself (`INNER2.md`).

```sh
g++ -O3 -march=native -std=c++17 -fopenmp -o out/nbase nbase.cpp; g++ -O3 -march=native -std=c++17 -fopenmp -o out/nstep nstep.cpp
out/nbase tab 12 25; MG=99 out/nbase walk 26 57; out/nbase walk 58 94; out/nbase list 26 32
out/nstep pure 26 27; out/nstep odd; out/nstep rnd 95 300 400000; out/nstep all 95 110 2; out/nstep rnd 95 130 1500 carry
```
