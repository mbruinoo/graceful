# Referee B on [`src/e2e/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/e2e/WRITEUP.md): slot sets, Theorem J, Corollary V

22 December 2026. No other `e2e` referee file was read. Code is my own, written from the definitions: [`work_e2e_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_e2e_B).

## 1. Verdicts

| Statement | Proof | Literature |
|---|---|---|
| Slot set, and its symmetry (inside out) | **NO GAP FOUND** | **Classical.** It is Kotzig's *depth set* (1973), Definition 2.6 in Superdock. "Full" is "D(v) = D_p(v)" there. The write-up's §7 says nothing was found on this; that sentence must go |
| Joining rule | **NO GAP FOUND** | **Classical.** Koh, Tan and Rogers 1979, Theorem 8, states it with the same condition |
| Two-line rule | **NO GAP FOUND**. The second line is the first one turned inside out, so the change of roles is not needed | a direct consequence of the two above |
| Theorem J | **NO GAP FOUND** | **partly known**: every ingredient is. The statement "full and full gives full" was **not found** |
| Corollary V | **NO GAP FOUND** | **partly known**: the method, and bare legs with fast growing lengths. For arbitrary full branches **not found** |

"Not found" rests on a moderate search (§5).

**The inequalities matter.** Violate either one in Theorem J by one and the result can fail to be full. The smallest cases have 5 nodes; the bare path on 5 nodes serves for both (§3). In Corollary V the gap between far and near for the last branch is needed too: a 6-node tree falls into it and has no graceful labelling with v on 0.

**Attack.** 48,216 joined lines were checked from the definition, the largest with 3,417 nodes. None was wrong.

**A by-product.** For the middle node of the bare path on 9 nodes the slots are 0, 2, 4 only. Cattell's theorem, as quoted by Superdock and in our notes, does not list this exception (§4).

## 2. The proofs in my own words

A branch C is a rooted tree with n nodes, f = far(C) on the root's side and k = near(C) = n − f on the other. Take an α-labelling with labels 0 to n − 1 and, reflecting if needed, the root's side on 0 to f − 1. The **slot** of the root is then its label. Its **depth** is f − 1 − slot. S(C) is the set of slots.

**Inside out.** Send a low label a to f − 1 − a and a high label b to n − 1 + f − b. The length b − a becomes n − (b − a). So the lengths 1 to n − 1 are permuted, the gap stays, and slot s becomes f − 1 − s. Hence S(C) is symmetric, and *the set of depths equals the set of slots*. ∎

**Joining rule.** X has a gap after its f_X low labels, and b is a node of depth d on the low side. Raise the high labels of X by n, the size of C. Put C into the n free places, reflected so that its root c is on the high side at slot d from C's outer end.
* X's lengths become n + 1 to n + |X| − 1. C's stay 1 to n − 1.
* b is at f_X − 1 − d and c is at f_X + n − 1 − d. The difference is n, the missing length.
* C's own gap lies under every bracket of C, under every bracket of X (they span all of C), and under b–c. So it is the new gap. ∎

If b is on the high side, reflect everything. If C is a single node, c counts as being on the high side, and the gap is just below it. If X is a single node, the gap is just above it. The write-up should say this once, since a single node has no bracket to fix the gap.

**Two-line rule and Theorem J, by symmetry.** Let T be X with C hung on its root. Then far(T) = f + k with f = far(X), k = near(C).
* Take d in both S(X) and S(C). By inside out, X has a line with b at depth d, slot f − 1 − d. C goes into the gap and b does not move. So f − 1 − d is in S(T).
* S(T) is symmetric, so f + k − 1 − (f − 1 − d) = **k + d** is in S(T). This is the second line.
* If X and C are full and f ≤ far(C), then d runs over 0 to f − 1. S(T) contains 0 to f − 1 and k to k + f − 1. If k ≤ f these cover 0 to f + k − 1. ∎

**Where the proofs differ.** The write-up gets the second line by putting X into C. I get it from the symmetry of S(T). Both are right. Both were coded, and they land on the same slot.

**The hypotheses are exactly what the rule needs.** Let X and C be full.
* If far(X) ≤ far(C) and k > f, the slots f to k − 1 stay uncovered.
* If far(X) > far(C), slot 0 is only reached when k = 0, so C is a single node. Then the rule gives slots 0 and f − 1, which is everything only for f ≤ 2.

So there is one free extra case: **a leaf hung on the root of a full branch with far = 2 gives a full branch.** (With f = 1 it is inside Theorem J.)

**Corollary V.** Start with v alone, slot 0, depth 0. When C_i goes in, v's side gains the near(C_i) nodes of C_i, all between v and the new gap. So v stays on 0, and its depth before step i is t_i. The joining rule asks for t_i in S(C_i). For full branches that is t_i < far(C_i).

At the last step no gap is needed afterwards. So c may sit on either side of C_k's gap, as long as t_k nodes of C_k lie beyond it. On the high side that is slot t_k. On the low side it is slot |C_k| − 1 − t_k, a slot of the root's side exactly when near(C_k) ≤ t_k < |C_k|. The length of v–c is |C_k| in both cases. ∎

**What is really used.** Fullness is not needed, only t_i in S(C_i) for i < k, and t_k or |C_k| − 1 − t_k in S(C_k) for the last. The builder uses this, and the statement could say it.

If near(C_k) ≤ far(C_k), the last condition is simply t_k ≤ |C_k| − 1.

## 3. The attack

[`alpha.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_e2e_B/alpha.cpp) lists every α-labelling of every tree to 12 nodes and reads off all slot sets. At 12 nodes it confirms the write-up's counts: 3,051 full, 360 missing only the exact middle, 285 with no slot. (4,766 rooted trees is the write-up's number; 4,481 have a slot.)
[`attack.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_e2e_B/attack.py) builds lines by the rules and checks labels, lengths, gap, tree and slot.

| Test | Size | Result |
|---|---|---|
| Two-line rule, all pairs with a slot each, against the exact sets | 12,771 pairs, at most 12 nodes together; 27,674 lines | no wrong line, no slot outside the exact set |
| Theorem J, all pairs in the same range (single nodes, stars, paths included) | 403 pairs | all full, by the rule and by the exact table |
| Joining at *any* node of X, either side of the gap | 9,937 lines, both parts to 6 nodes | none wrong |
| Corollary V, every multiset of full branches, every order | 1,747 trees to 11 nodes; 1,563 have an order that fits; 1,698 lines | none wrong |
| Equality cases inside that row | t = far − 1: 1,874 times. Last t = \|C\| − 1: 164. Last t = near, read from the other end: 129 | none wrong |
| Towers of Theorem J, equality preferred, with stars to 42 nodes among the seeds | 8,507 lines, to 1,248 nodes | none wrong |
| Corollary V on tower branches | 400 trees, to 3,417 nodes | none wrong |

**Violated by one** (X and C full, at most 12 nodes together; exact sets):

| violated | still full by the rule | full, but the rule misses slots | **not full** | smallest failure |
|---|---|---|---|---|
| none | 403 | 0 | 0 | |
| far(X) = far(C) + 1 | 45 (C a leaf, far(X) = 2) | 216 | 43 | 5 nodes: X = `((()))`, C = `(())`. The path on 5 nodes from its middle: slots {1} of {0,1,2} |
| near(C) = far(X) + 1 | 0 | 171 | 140 | 5 nodes: X = `()`, C = `(((())))`. The path on 5 nodes from its end: slots {0,2} of {0,1,2} |
| both | 0 | 18 | 23 | 7 nodes: X = `((()))`, C = `(()()())` |

No tree on fewer than 5 nodes fails to be full, so 5 is the least possible. The inequalities are sufficient, not necessary: beyond them the outcome depends on the shape.

**Corollary V, sizes that do not fit.** 32 of the 184 trees without a fitting order have at most 9 nodes, and I searched those completely. In 29 of them v can be on 0 anyway. In three it cannot: `((()())(()))` on 6 nodes, `((()()()())(()))` on 8, `((()()())(()()))` on 8.

The first is Van Bussel's known 6-node exception. Put the leg of 2 in first and t = 1. The other branch has far = 1, near = 2, size 3, so t = 1 lies exactly between far and near. In the other order t = 2 = |C|. So neither clause for the last branch can be relaxed by one.

## 4. A discrepancy in the literature on paths

Bare paths, root anywhere, all slots, to 13 nodes. Three separate programs were used (the table, [`pathcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_e2e_B/pathcheck.py), and for 9 nodes a plain run through all 5!·4! arrangements). Missing slots:

| path | root | missing |
|---|---|---|
| 5, 9, 13 nodes | an end | the middle slot: 1, 2, 3 |
| 6 nodes | next to an end | 1 |
| 5 nodes | the middle | 0 and 2 |
| **9 nodes** | **the middle** | **1 and 3** |

The first three rows are Cattell's exceptions (Discrete Math. 307, 2007). The last row is not among them, either in [Superdock, Theorem 2.8](https://arxiv.org/abs/1403.1564) or in [our notes on the paper](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_2.md). I could not open Cattell's paper, so the slip may be in the quotations. **Observation**, n ≤ 13: these are all the exceptions. Superdock also lists only slot 0 as missing for the middle of the 5-node path; by symmetry slot 2 is missing too.

Nothing in the write-up depends on this. A builder that hangs bare paths by an *inner* node should not trust the quoted list.

## 5. Literature

| Source | How seen | What it has |
|---|---|---|
| Kotzig 1973, through [Superdock, arXiv 1403.1564](https://arxiv.org/abs/1403.1564), Definition 2.6 | **opened** (Superdock) | **the slot set, exactly.** For v in class V_i, D_p(v) = {0, …, \|V_i\| − 1}, and D(v) is the subset of labels v takes over all α-labellings with V_i low |
| Cattell 2007 | via Superdock, Theorem 2.8, and our notes | the depth sets of all nodes of a bare path; so which legs are full. Kotzig's Lemma 3: join two α-labelled trees at nodes of equal depth |
| Koh, Tan, Rogers, "Interlaced trees" (1979), Theorem 8 | [our notes](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_5.md) on the full paper; not reopened | **the joining rule.** Case (ii): n₂ + θ₁(u₁) − θ₂(u₂) = s₁. The new bracket has length n₂, the node on 0 stays there, and the result is again an α-labelling when u₂ is on the far side. Combs and paths are then built by repeating it |
| Huang, Kotzig, Rosa 1982 | via Superdock, Theorems 2.33 and 2.34 | gluing at a *common* node on 0. Related, but not this rule. The write-up should cite Koh, Tan and Rogers first |
| [Shan, Zhong, arXiv 2605.14295](https://arxiv.org/abs/2605.14295), Theorems 2 and 3 | **opened**, statements | bare paths hung one after another. Spiders whose leg lengths at least double are graceful: Corollary V's method for bare legs. They cite Saengsura and Poomsa-ard for a similar result |
| Younso, [2612.01478v1](https://hexagonmath.org/2612.01478v1), "Joining path pieces" and Theorem 5 | **opened**, these parts; not peer reviewed | the joining rule in our words: "the old port's deficit … equals the new port's local index". Theorem 5: for a fixed tree, if each long arm exceeds (1 + η) times the sum of the earlier ones outside its own ancestral path, all but finitely many cases have an α-labelling. A size condition of the same kind as Corollary V, for paths |
| Younso, [2611.01156v1](https://hexagonmath.org/2611.01156v1), §3 | **opened**, this part; not peer reviewed | carries the *set* of attainable ports from block to block, by table, ports 0 to 3 only. The nearest thing to computing with slot sets |
| Younso, [2612.01789v4](https://hexagonmath.org/2612.01789v4), "Operations" | **opened**, this part; not peer reviewed | inside out ("inversion") and the joining rule for any port |
| Rosa, Širáň 1995; Bonnington, Širáň; Brankovic and others; Brinkmann and others 2012 | via [DS6](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6) (2025 edition, by keyword) | α-size and α-deficit: how far a tree is from having a gap at all. Nothing on where a node stands |
| "Strong α-labelling" (El-Zanati, Vanden Eynden) | via DS6 | a condition for products of graphs. Unrelated |
| Van Bussel 2004; Chung, Hwang; Rofa; [arXiv 2611.29448](https://arxiv.org/abs/2611.29448) | notes, DS6, first page of the last | 0-centred and 0-rotatable: only label 0, any graceful labelling |
| Superdock's transfers | **opened**, by keyword | leaves move while labels stay. No set of root labels for general trees |
| Chen, Lü, Yeh, "Operations of interlaced trees and graceful trees" (1997) | **not opened** | **the main remaining risk**, by its title |

**Verdicts.**
* *Slot set, inside out, joining rule:* **Classical**, as above.
* *Theorem J:* **partly known**. Known: the depth set, its symmetry, the join. Not found: that fullness is inherited when near(C) ≤ far(X) ≤ far(C). It follows in a few lines once the depth set is in hand, so it could sit unremarked in a paper I could not see.
* *Corollary V:* **partly known**. Known: hanging branches one at a time with v staying on 0, and bare legs under a doubling condition. Not found: the statement for arbitrary full branches with the two clauses for the last one.

**Strength of the search: moderate.** Thirteen web searches, six preprints opened in part, DS6 searched by keyword, and the notes in this repository. Not opened: Kotzig 1973, Cattell 2007, Koh, Tan and Rogers 1979, Huang, Kotzig and Rosa 1982, Chen, Lü and Yeh 1997. No access to MathSciNet or zbMATH. Brankovic and Wanless: no joint paper on this point turned up.

## 6. What to change in the write-up

1. §3 and §7: say that the slot set is Kotzig's depth set, and "full" means D(v) = D_p(v). Remove "found nothing on the *set* of slots of a root".
2. §3: cite Koh, Tan and Rogers 1979, Theorem 8, for the joining rule.
3. Say on which side the gap of a single node lies.
4. Optional: derive the second line of the rule by symmetry, add the leaf case far(X) = 2, and state Corollary V with "t_i in the slot set" in place of "full".
5. Add the two 5-node cases as the reason for the inequalities.

## 7. Commands

```sh
cd tools/meet/referee/work_e2e_B
g++ -O2 -o /tmp/alpha alpha.cpp && /tmp/alpha 12 > /tmp/a12.txt     # under a second
python3 attack.py /tmp/a12.txt                                      # a few seconds
python3 paths.py /tmp/a12.txt; python3 pathcheck.py 13
```
