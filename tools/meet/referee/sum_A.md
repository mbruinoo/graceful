# Referee A: the cut lemma of SUM.md, section 3 (Statement A)

**Verdict: stands with these repairs.** Every count and every place in the Lemma is right: 0 failures in 26.6 million random demands and 15.3 million systematic ones. The parity list T1 to T3 is **not complete**: a fourth case exists, and T2 is worded too narrowly. All parity cases turn out **harmless**: a cut one to three steps away works, except in one family, 1^a 0 1^b, and there another cut works too (§4). The hand argument for that is mine and has been read by nobody else. Statement A itself still lacks its base (28 to 82 nodes), so it stays a **Conjecture**, and so does Conjecture H.

| Item | Verdict |
|---|---|
| Case 1 (y has at least 24 nodes) | **holds** |
| Case 2 (y₀ has at most 23 nodes) | **holds** |
| "Let A hold for 24 to n − 1 nodes", no class named | **unstated condition**: words without 0 0 0 (§1) |
| "Left out: demands with the wrong parity (mod 2 rule, forced runs)" | **not defined**; precise rule in §2, it agrees with complete search |
| "Both have none: the right d for x is right for y" | **holds** if both cut nodes have a leaf; the other cases are T1, T2 |
| "Not settled: T1, T2, T3" | **list incomplete**: T4, and T2 in Case 2 (§3) |
| T1 to T4 | **harmless**, §4 |

Programs: [`sum_A/`](sum_A/), written from the text; none of the worker's code was opened.

## 1. Section 3, line by line

* *At least (m − 1)/3, at most (2m + 1)/3 nodes on a side:* holds. Extreme: bare steps on one side, leafed ones on the other, both ends bare.
* *G_x grows by 1 or 2, so it is q − 1 or q after some step on G:* holds. It starts at 1 or 2 and is G ≥ q + 1 at the last step, which is therefore not the step chosen; y is not empty and u is on H.
* *Joining:* x outside, y inside. The last node goes from place q − G_x of y to q; u on d meets z at depth d. This is Kotzig's rule in the house form.
* *Case 1:* |x| ≥ 25 from 17 ≤ (2|x| + 1)/3; number of d ≥ 2; u has room for at least 4 values from λ(|y|) on. Both intervals start at λ(|y|), so two consecutive d are common to both. No node at the cut is on an extreme place. Holds.
* *Case 2:* G − q ≤ G_{y₀} as G_{x₀} ≤ q. An end piece of 58 or 59 nodes exists since a step has 1 or 2 nodes; |x| ≥ 24 needs exactly n ≥ 83. (35 − 1)/3 > 11 gives 12. P_x − 2 ≥ λ(|x|) holds with room 2/3 or more. Holds.
* *Slack not used:* 32 nodes between y₀ and the cut are enough for 11 on G. So every y of 55 to 59 nodes works, not only 58 and 59. The repair needs this.
* **Unstated condition.** "A for 24 to n − 1 nodes" is false for words with 0 0 0: the path of 24 nodes with p = 0 misses all of q = 4, …, 10 (complete search), and parity excludes none of them. The Lemma must say "words without 0 0 0". A piece of such a word is again one.

## 2. What "wrong parity" has to mean

A two-node is a bare inner step, or an end letter 1. Its parity is *known* if it is an end spine node, or if it is next to an end node with letter 0 that stands on an extreme place (then it is forced on the same extreme). The demand is excluded if all are known and D = (two-nodes on odd places) + (A − 1)(B − 1) is odd.

Complete search over all words, p ∈ {0, 1}, q ≥ 4 ([`base.cpp`](sum_A/base.cpp)):

| nodes | words | allowed and met | excluded | allowed but impossible | open |
|---|---|---|---|---|---|
| 18, 20, 22, 23 | 760, 1,632, 3,505, 5,136 | 7,740, 19,990, 49,875, 78,302 | 8, 10, 11, 14 | 0 | 0 |
| 24 | 7,528 | 122,099 | 13 | 0 | 0 |
| 25 | 11,032 | 190,067 | 17 | 0 | 0 |
| 26 | 16,169 | 294,960 | 14 | 0 | 0 |
| 27 | 23,696 | 455,582 | 18 | 0 | 0 |

The counts at 20, 22, 24 and 25 nodes equal the worker's. His 7 open demands at 26 nodes are met, and 27 is now complete. At 16 nodes two allowed demands are impossible (10010110100 with p = 1, q = 7; 00101101001 with p = 0, q = 6). Excluded demands: impossible by the mod 2 argument; the search did not finish on most of them.

## 3. The parity gaps

* **T1** as worded: x = 1 … 1 0 and p = 1. Both d are excluded. By far the most frequent. What follows the cut can be anything, so this is not only a matter of words with one bare inner node.
* **T2** as worded has c = 1. In Case 2 the last node is on q − G_x ≥ 12, and *every odd* q − G_x is excluded for y = 0 1 … 1 1. Example: 1¹² 0 1²⁹ with p = 1, q = 31 (83 nodes): 59 nodes gives T2, 58 gives T1.
* **T3** as worded (a run at an end of w). At the left end with p = 0 it is harmless by itself: the same node is forced in w, so the sums add up. At the right end with q = G_x it is real: the run is forced in y and not in w.
* **T4, not listed: a run 0 0 at the cut in Case 2.** There d is 0 or 1, so with d = 0 a run at the cut is forced. Smallest size: 1¹¹ 0 0 1²⁹ 0 with p = 1, q = 30, 83 nodes. The only piece with 58 or 59 nodes is y = 1²⁹ 0. It has sides 29 and 30, so u must be even: d = 0. Then x = 1¹¹ 0 0 (12 and 12 nodes) has its first node on 1 and step 12 forced on 11: 1 + 1 + 11·11 is odd, excluded. The demand on w is allowed.

*Are these all?* Yes, by the rule of §2: a piece rejects both d, or the pieces want different d, only if one has no unknown two-node. All unknowns gone means no bare inner step at all (then T1, T2, or both cut nodes leafed and the sums add up) or one next to an extreme end (T3, T4). The program found no other cause.

## 4. Why they are harmless

**Argued here, not refereed.** Needs one extra base, which was checked.

**(F) Lower threshold for five families.** *For 1^k and 1^k 0 1 with p ∈ {0, 1, 2}, and for 0 1^k, 0 0 1^k and 1 0 1^k with p ∈ {0, 1}, every allowed q ≥ λ(n) − 1 is met, n ≥ 24.*
Same proof as the Lemma: p is only handed down to x, and lowering both thresholds by 1 gives one more value of d. The pieces are again of these families (y read backwards if needed). The cut nodes have a leaf, and only one piece can have an unknown, so one of two consecutive d is right. Base 24 to 82 nodes: joins of small pieces plus direct search, nothing missing ([`family.cpp`](sum_A/family.cpp), [`settle.cpp`](sum_A/settle.cpp); run to 160 nodes: 15,994 demands).

Let c be the cut of the Lemma.
* **T1, Case 1.** x = 1^k 0, so G_x = k + 1.
  *G_x = q − 1:* cut at c + 1 instead. H_x = q − 1, so there are at least two d; the last node is on 0 or 1; x now has a free bare step; y picks d. (y = 0 1 … 1 1 with the last on 1 would need three zeros in a row.)
  *G_x = q:* cut at c − 1. H_x = q − 1, the last node is on 1, z has a leaf. If y has a bare inner step, x picks d. If y = 0 1 … 1 0, y takes every d. If y = 0 1^b: **left over**, below.
* **T2, Case 1.** Cut at c + 2. Then G_x = q, x has a free bare step, y = 1 … 1 picks d.
* **T3, Case 1.** y = 1 … 1 0 0, last node on 0, x = 1^k, 0 1^k or 0 0 1^k. Cut at c − 1: the last node is on 1, nothing is forced, x picks d. H_x ≥ q − 2, so (F) for x gives the second value of d.
* If one of these moves leaves fewer than 24 nodes in y, use Case 2; it needs only G_x ≤ q.
* **Case 2, all of T1, T2, T4.** Move the cut 1, 2 or 3 steps to the right, past the bare steps. Then x has a free bare step and y begins with a leafed step and picks d ∈ {0, 1}. y keeps at least 54 nodes; at 54 it is nearly all leafed, so 11 nodes on G are still there.
* **Left over: w = 1^a 0 1^b, p = 1, q = a + 1, b even.** No cut into two demands of form A exists. Cut after step a − 1 and let the last node stand on **2**: y = 1 0 1^b is in (F) read backwards, x = 1^(a−1) is in (F). Number of d: q − 2 − (λ(|x|) − 1) − (λ(|y|) − 1) ≥ 3. This needs b ≥ 11. For b ≤ 18 Case 2 with 58 or 59 nodes contains the bare step and works.

**Checked by program**
* With only the neighbouring cuts named above: all words with at most two bare inner steps at 83 to 150 nodes, and at most three at 83 to 85: the only demands left are the left-over family (217 and 6). ([`cut.cpp`](sum_A/cut.cpp), `NEAR=1`)
* The cuts for (F) and for the left-over family, 83 to 220 nodes: 24,178 and 1,312 demands, 0 failures ([`repair.py`](sum_A/repair.py)).
* The left-over demands really are met: all 619 at 83 to 160 nodes built from small pieces, without assuming A, and tested from the definition, 0 wrong. For all words 1^k and 1^a 0 1^b, 83 to 160 nodes, every one of the 155,535 allowed demands of A is reached.

*So the induction step for A closes for n ≥ 83 if §4 passes a second reader.* The base is then what is missing.

## 5. Counts for the prescribed cut

"Lands" = sizes from 24 to n − 1, places on the board, both demands of form A, at least two consecutive d. ([`cut.cpp`](sum_A/cut.cpp))

| words, 83 to 150 nodes | words | allowed demands | does not land | parity failure | not helped by any one cut |
|---|---|---|---|---|---|
| random, half bare | 400,000 | 6,657,224 | 0 | 4 | 0 |
| random, any density | 400,000 | 6,655,648 | 0 | 1,704 | 23 |
| long leafed stretches | 400,000 | 6,644,962 | 0 | 18,292 | 48 |
| bare nodes switching sides | 400,000 | 6,656,084 | 0 | 0 | 0 |
| all with at most 2 bare inner steps | 237,201 | 15,257,625 | 0 | 43,166 | 58 |
| all with at most 3, 83 to 87 nodes | 127,413 | 6,302,022 | 0 | 23,602 | 7 |

* Random words: six to nine q each, always λ, λ + 1, G − 1, G − 2, G − 3. The two systematic rows: every q. The least number of d is exactly 2, so the bound is sharp.
* The 58 and the 7 are all in the left-over family. The random rows print examples only, and those are in it too.
* *Carried out* ([`carry.cpp`](sum_A/carry.cpp)): 480 random words of 83 to 110 nodes cut as prescribed, both pieces labelled by search, joined and tested from the definition: 480 built (213 by Case 2), 0 wrong.

## 6. Not checked

* The base of A from 28 to 82 nodes for general words. Everything above assumes it for the pieces.
* SUM.md §1, §4 and its programs; whether A gives Conjecture H.
* §4 above has no second reader. The random runs do not cover every word with four or more bare inner steps; for those §4 is the argument.

## Rebuild

```sh
cd tools/meet/referee/sum_A; mkdir -p out
for p in base cut family settle carry; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/base 24; out/base 27 100000
out/cut rnd 83 150 400000; out/cut few2 83 150; out/cut few3 83 87; NEAR=1 LIST=1 out/cut few2 83 150
out/family 160 > out/f; grep missing out/f | out/settle      # "missing" = not reached by joins; settle finds them all
python3 repair.py 220; out/carry 83 86 80; out/carry 87 110 400
```
All run in about a minute or less except `base 27`. No large tables were made; nothing is in the scratch store.
