# Deciding read of Statement D (README §43.4), 31 Dec 2026

**Verdict: Statement D stands for the class its proof treats (words in the letters 0, 1, 2, 3), and so does everything that rests on it. I found no gap in the proof. The opening sentence needs one repair: read literally, it takes in trees for which D is false.** The missing condition is that *each spine node, the two ends included, carries at most one branch*. Later theorems all use the letters, so none is touched.

Under review: [`lobster_deg3_27dec.md`](../../../notes/proofs/lobster_deg3_27dec.md). My programs: [`work_deciding_D/`](work_deciding_D/) (`dd.cpp`, written from the statement before I opened the check programs or the referee reports; `second.py`, a plainer second search).

| Item of the brief | Verdict |
|---|---|
| 1. The step from 54 nodes, and the join of base and step | **stands** (one wording repair) |
| 1. Does the count mod 2 exclude exactly what the text says? | **yes** |
| 2. All lobsters of 22 and 23 nodes, every pair | **agrees**: the only failures are the two known pairs |
| 2. 200 random ones at 54 to 60 nodes, every pair with p ≤ q, p ≤ 4 | **all labelled** |
| 3. How the later theorems quote it | **they ask only for what D gives** |

## 1. Repairs to the proof file and to README §43.4

1. **The statement (needed).** "Take a lobster in which no node has more than 3 edges and no three bare spine nodes follow each other" allows the first spine node to have one spine neighbour and **two** branches. The letters, and so the whole proof, do not cover that, and D is false there. Smallest size of D, 22 nodes: first spine node with two branches, each a node with two leaves; then the letters 3 2 2 0 0 2. Asked for places 4 and 5 (sides of 12 and 10 nodes, not excluded by the count), it has **no** α-labelling. Two complete searches, no shared code: 10,192 and 156,496,816 positions. Another: branches 1 and 3 at the first node, then 0 3 1 3 1 3, places 2 and 3.
   * In a sample of 11,387 of the 144,664 such words with 22 nodes, 443,859 pairs: 43 excluded, 443,713 labelled, **103 impossible** without being excluded, on 40 words.
   * *Repair:* add "where every spine node, the two ends included, carries at most one branch". No tree is lost: run the spine on into one of the two branches. The end spine node is then another node.
2. **§4, "One point needs care".** The text gives the condition for a letter read from the front. The mirror condition is needed too: a letter read from the back counts in (i) only if it surely lies after the first three letters of the rest. `check.cpp` does both (`seenKinds`, the two calls of `scan`); only the sentence is one-sided.
3. **The brief's list.** The theorems resting on D are §43.5 and §43.8 to §43.12. §43.6 and §43.7 do not use it: they have their own tables.

## 2. The argument, attacked

* **Count and forcing (§2).** Re-derived. Equation (∗) is right; forced places are right; Lemmas 1 and 2 hold. A rest of exactly six letters has no inner letter, so it is of every kind at once. That case is covered: a side with only two-nodes unknown on *both* sides cannot occur, because one of the first three letters hangs a leaf, and the size classes include zero inner letters.
* **Tools (§3).** Both sums re-derived: k − 2 and k − 1 for a block, |x| − 1 for a cut.
* **Passing on.** The rules make every pair asked of a rest a pair of D: two different places, not an exception, first place not the top, last place the top exactly when q is. A cut piece x of 22 nodes or more is asked for (p, z − 1 − d), counted from the bottom; `have` tests this against D and the count before use.
* **Base to step.** A block has at most 28 nodes and a cut piece at most 32, so at n = 54 the rest has 22 to 53 nodes. These are exactly the sizes of the base. Rests that could be the 22- or 25-node exception are refused (`lone`).
* **Large q.** Only the parity of q and "is it the top" enter the count, so 30 and 31 stand for the rest; q − g ≥ 5 keeps the pair legal.
* **Code.** I read `check.cpp` and `lob.h` against §§2 to 5 and found no error.

**The count against the text.** My own function, on the whole tree straight from the wording, against the proof's: 15,645,138 (word, pair) cases of 6 to 19 letters, 86,821 excluded, 10,578 of these with q on top: **0 differences**.

## 3. Built or refuted, from the statement alone

Each labelling is tested from the definition; "impossible" means a complete search. Pairs are the normal ones (p ≤ q, p ≤ 4, and q ≥ 5 if p = 0), for every word in both directions; §1 of the proof gives the others.

| words | how many | pairs | excluded | labelled | impossible | not decided |
|---|---|---|---|---|---|---|
| **all, 22 nodes** | 377,738 | 14,721,264 | 3,434 | 14,717,828 | 2 | 0 |
| **all, 23 nodes** | 694,768 | 28,813,544 | 5,716 | 28,807,828 | 0 | 0 |
| random, 54 to 60 | 200 | 25,437 | 0 | 25,437 | 0 | 0 |
| random, inner letters 1 and 3, 54 to 61 | 60 | 7,771 | 155 | 7,616 | 0 | 0 |
| random, inner letters 0 and 2 in turn, 54 to 61 | 60 | 7,657 | 0 | 7,657 | 0 | 0 |
| random, all three sorts, 24 to 53 | 900 | 73,243 | 572 | 72,671 | 0 | 0 |

* The two impossible pairs are 3 1 3 1 3 1 3 on (2, 4) and (3, 5), as stated.
* 3 1 3 1 0 1 3 1 3 (25 nodes), all 66 normal pairs searched completely: only (2, 3) is impossible.
* 312 excluded pairs at 22 nodes (a random sample) searched completely: none can be met.

## 4. How the later theorems quote it

I read the passages where a labelling is taken from D. The two pages on lopsided junctions, the third theorem and the top node of §43.10 hand their pieces to §3 of [`long_arms_8_B_29dec.md`](../../../notes/proofs/long_arms_8_B_29dec.md) and say their end places are of the same kinds; I checked that §3 and took their sentence.

| Theorem | Smallest piece given to D | Pairs asked | |
|---|---|---|---|
| §43.4, Corollary (22 nodes) | 22 | (d, ·) with d in 1 to 4, neither place 0 | legal; at least one d is left even when both pieces are the 25-node exception |
| §43.5 | 26 | min ≤ 4, or one place 5 to 8 with 1 or 2 | legal; exclusion handled by its Cut lemma |
| §43.8, and its Theorem D | 67; 51 | one end at 0 to 4, the other at least 5 from the same rim | legal |
| §43.9 | 26 | the same, or 1 against at least 2, or 4 against at least 5 | legal |
| §43.10 (all forms) | more than 100 | 0 or 1 against at least 5 | legal |
| §43.11 (guests, tips) | 67 | at most 4 against at least 5; 1 or 2 against another place that is not 0 | legal |
| §43.12 | 67 for lobster stretches | as in §43.8 to §43.10 | legal; deep stretches rest on their own theorem |

In every one the two places are counted from the same rim, the size is at least 22 (at least 26 where the exceptions matter), and "mixed", "rich" or "good" gives inner letters outside the two kinds of Lemma 1, so no pair is excluded. Each defines a stretch by the letters, itself or through the page it builds on, so repair 1 does not reach them.

## 5. Against the two referee reports (read afterwards)

[A](lobster_deg3_A.md)'s repairs, as listed in §8 of the proof, and [the report on B](lobster_deg3_onB.md) agree with what I found. Referee A's counts of words, pairs and excluded pairs at 22 and 23 nodes are the same as mine to the last digit. I saw repair 1 in neither (of A's report I read §1 to the middle of §3).

## 6. Not checked

* The step for all n ≥ 54 was not programmed again and `check` and `stepB` were not rerun; I read `check.cpp` and `lob.h`, not `stepB.cpp`. For all sizes the step rests on those programs.
* 24 to 53 nodes: a sample only. The complete base there rests on the earlier programs.
* The certificate of blocks was not tested again.
* In the later proofs I read the requests made to D, not the rest of the arguments.
* Lobsters whose end spine node carries two branches: a sample at 22 nodes. Whether D holds for them from some larger size on is open.

## 7. Commands

`sh tools/meet/referee/work_deciding_D/run.sh DIR` (about 40 minutes, 4 threads). The comparison of the two "excluded" functions was a throwaway harness joining `dd.cpp` to `lob.h`; it is not kept.
