# Large trees with few leaves: the judgement and the coarse tests

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_few_leaves.md) · programs [`holes.cpp`](holes.cpp) ([output](holes.out)), picture and check [`pathlike.py`](../figs/pathlike.py) · one writer, **unrefereed**

## 0. What was found

* **One rule decides nearly every small case.** Let a path fill a block of numbers and lengths that has a few holes. List the edges by low + high, smallest first. The sum of the first k can never be less than the k cheapest edge ends on each side. The difference is the **slack**. If the slack is negative somewhere, no path exists (Lemma 1). If it is never negative, a path was found in 769 of 853 cases, with up to 28 numbers and 1 to 7 holes (**Observation**, random samples).
* **Slowly vanishing share, L ≥ n^(1−c) leaves: I expect a theorem, but not at once.** Two of the constants of the [leafy proof](../../notes/proofs/leafy_B_31dec.md) are not powers of the leaf share. Both have a way round (§1).
* **Bounded number of leaves, all stretches long:** this is Kotzig's conjecture of 1973 (his Remark 13: of each shape, only finitely many trees lack an α-labelling). For *one* long stretch it is his Theorem 6, **Classical**. Layer-by-layer growth cannot do it (§2); blocks filled exactly can.

![left: a path on a block with two holes and its slack; right: a graceful tree of 35 nodes built from three paths, and its linear diagram](../../figures/pathlike.png)

*Left: a path of 15 nodes, ends high 0 and high 4. Right: a real graceful tree, one path attached to the next (§3).*

**Words.**

| handle | plain meaning | example |
|---|---|---|
| low x, high y, place | the number x; the number y steps from the upper end; place = x+y, so length = N − place | N = 9: edge 1–7 joins low 1, high 2, place 3 |
| stretch | a bare path between two nodes that are leaves or branch nodes | a leg of a spider |
| block | consecutive low numbers, consecutive high numbers, consecutive places | low 0–7, high 0–7, places 0–14 |
| hole | a number or place in the block that is taken by something else | |
| edge end, slack | a node with d edges supplies d edge ends of its number; slack(k) = (sum of the k smallest places) − (k cheapest low ends) − (k cheapest high ends) | zigzag path from low 0: slack 0 always |

## 1. A share n^(−c) of leaves: where the leafy proof bends

Take λ = n^(−c), ε a larger power of λ. What I went through, constant by constant:

| in the leafy proof | with λ = n^(−c) | verdict |
|---|---|---|
| C_λ, μ_λ, order η, then ε (§2) | limit picture; powers of λ | fine |
| Lemma 5, modes; Lemma 6, exact law | a chain of squares, 1/ε² of them; the loss is polynomial in the length of the chain | fine, to be written |
| ι ≤ 1/λ; the Gronwall factor e^(CK₁) in 6.5 | the error grows by ∫dμ/(1−μ(1−λ)) = ln(1/λ), so by a power of 1/λ, *if* the rate is taken as 1/A and not as its largest value | fine, to be rewritten |
| Theorem EGJ, fairness of the order, counts, surplus | degrees λ²εs, windows ≥ s^(1−c′) | fine once s ≥ n^(Cc) |
| **forgetting, Lemma 7** | ordinary stages: a constant number of steps. *Last stage:* a walk with steps εn must cross the line, 1/ε² steps. Near nodes are then up to Δ^(1/ε²) each | **breaks** |
| **the start, §4.3** | the first stage must have s₀ ≥ n^(Cc); so s₀² branch nodes on *one* path are asked for, and a tree with diameter about n^c·ln n has none | **breaks** |

**Ways round** (ideas, not proofs):

* *Forgetting.* It is needed only because an end node has an arbitrary number g and the factor χ_g(y) = ι(\|y−g\|) bends the law of its neighbour. But averaged over a window of y this factor is 1, by a test that starts at 1 (up to n^(−a), from what is used in advance). So after *one* step the law is right again up to the error of the tests. If these tests are carried along in the Gronwall step, the last stage needs no forgetting. There the constants c₃, c₄ may be chosen after a, because no kept leaves are needed any more.
* *The start.* The edge of a stage is soft, and the leafy proof got the exact start from slots on one path. Without branch nodes: a zigzag up to (½−Cε)s₀; then random path pieces for the soft edge, whose ends are free; a place z left over takes a *lone edge* of the tree, both ends on free numbers u, z−u; an early number left over takes a lone edge to a far number (as in 4.3(b)). About s₀ pieces, far apart in the tree, joined at s ≥ s₀² only.

So part 1 is a rewriting of the leafy proof with two new steps. It would give: *for each Δ there is c > 0 such that every large tree with degrees ≤ Δ and at least n^(1−c) leaves is graceful.* **Conjecture**, with the plan above as evidence.

## 2. Fewer leaves: why growth in layers stops, and what replaces it

**Lemma 1 (slack).** *Let edges with places z₁ ≤ z₂ ≤ … be placed. For every k: slack(k) ≥ 0, and slack = 0 at the last edge.*
*Proof.* The first k edges use k low ends and k high ends, and their places add up to the sum of these. The k cheapest ends of each side cost no more. At the last edge all ends are used. ∎

**Lemma 2 (slack comes from branch nodes only).** *In a graceful labelling of a tree with L leaves, slack(k) ≤ (L−1)k/2 for all k.*
*Proof.* The k smallest places are 0, …, k−1, sum k(k−1)/2. If every number supplies at most two ends, the k cheapest of a side cost at least Σ_{i<k}⌊i/2⌋, twice this is at least k(k−1)/2 − k/2. The ends beyond two at a node are L−2 in number (Σ(deg−2) over the nodes of degree ≥ 3 is L−2). Without e of them on one side the cheapest k−e of the others remain, and Σ_{i<k−e}⌊i/2⌋ ≥ Σ_{i<k}⌊i/2⌋ − ek/2. ∎

*What it means.* A stage of the leafy proof ends with a soft edge of width about εs; that costs slack of order ε²s² at level s. By Lemma 2 the slack is at most Ls/2. So with L leaves a soft edge at level s has width at most about √(Ls), and with bounded L about √s. This is the same limit as in [Theorem 2 on offsets](../../notes/proofs/offsets_B_31dec.md), now at every level and not only in total. *A stage that forgets by spreading does not exist here.*

**How holes work.** Each place hole raises all later places by 1: from there on the slack grows by 1 per edge. Each number hole makes it fall by 1 per edge, each path end by ½. So *every number hole must be paid for by a place hole at an earlier level*, and the two ends of the path pay for the last place hole. This is the bookkeeping for a plan: put the few branch nodes and a few single edges (the *skeleton*) anywhere such that the slack stays ≥ 0, and let long paths fill the rest.

**The coarse test.** *Expected before the first run:* with few holes, nearly all cases allowed by the two rules for the whole block (sum of the two ends; sum of squares) can be filled from about 15 nodes on. **Wrong:** at 22 numbers with 2 and 3 holes 0 of 17 could. The rule at *every* level is the right one:

| numbers | holes: numbers, places | pairs of ends with slack ≥ 0 | filled | with slack < 0, filled all the same |
|---|---|---|---|---|
| 6+6 | 0, 1 | 54 | 54 | 0 of 46 |
| 8+8 | 0, 1 | 48 | 48 | 0 of 60 |
| 8+8 | 1, 1 | 234 | 215 | 0 of 50 |
| 8+8 | 1, 2 | 42 | 42 | 0 of 95 |
| 8+8 | 2, 2 | 223 | 184 | 0 of 113 |
| 8+8 | 2, 3 | 69 | 60 | 0 of 136 |
| 11+11 | 1, 2 | 24 | 23 | not run |
| 11+11 | 2, 3 | 101 | 98 | not run |
| 11+11 | 3, 4 | 25 | 22 | not run |
| 14+14 | 2, 3 | 33 | 23 | not run |

*For which holes not, although slack ≥ 0?* Mostly where the slack is 0 at a fifth or more of the levels: there the filling is forced and falls apart into short blocks. One stubborn pattern has small slack only: 14+14, holes low 10, high 11, places 18, 21, 27: no pair of ends works. (Random patterns, few of them: the hole patterns are not independent of each other.)

> **Conjecture H.** *There is a constant C such that a bare path fills every block with h holes if the slack is ≥ 0 everywhere, and ≥ C(h) except within C(h) levels of the start and the end.* (Evidence: the table; the constant is not measured.)

## 3. A class that comes out exactly: longer and longer paths

**Proposition 3.** *Start with a path. Again and again attach a new path of m nodes by an edge from its end to any node v of the tree D built so far. If each time m ≥ 2|D| and m is not 1 more than a multiple of 4, all trees so made have an α-labelling, so they are graceful.*
*Proof.* Keep: D uses low 0, …, A−1, high 0, …, B−1 and places 0, …, A+B−2. Say v is on low x. The new path gets the next block: ⌈m/2⌉ high and ⌊m/2⌋ low numbers, and the places A+B, …, A+B+m−2 for its own edges. The place A+B−1 is left for the edge to v; so the end of the new path must be on high B+f, f = A−1−x. Now f ≤ |D|−1 < m/2. A path of m nodes with an α-labelling whose end has number f on the larger side exists for every f, except for m = 4f+1 (**Classical**: Kotzig 1973, Theorem 4; Cattell 2007). The same if v is high. ∎

*Checked:* 300 random builds, all graceful; the paths with given start for all m ≤ 24 (the exceptions are exactly m = 4f+1, m ≥ 5). *Credit:* the joining is Kotzig's Lemma 5, and the statement is routine from his results. It is here because it is the pattern: **the only condition is that the new path is long enough to reach back to v**, f < m/2.

*What stops it:* a spider with many equal legs. The centre sinks to depth about half of everything placed after it, and the next leg is too short to reach back. There an edge must go to a number far ahead, a hole in a later block. That is §2.

## 4. Next

1. *Spiders with k equal long legs,* then any shape with all stretches long: a skeleton with slack ≥ 0, and Conjecture H for the few hole patterns that it needs, by hand. This would be Kotzig's Remark 13 for these shapes.
2. *Part 1,* written out: the two new steps first.

## 5. Prior work

Kotzig, *On certain vertex-valuations of finite graphs,* Utilitas Math. 4 (1973): Lemma 5 (joining), Theorem 4 (ends of a path), Theorem 6 (one edge lengthened), Remark 13 (the conjecture). Cattell, Discrete Math. 307 (2007). Up to four leaves: Huang, Kotzig, Rosa 1982. Equal subdivision of a graceful tree: Burzio, Ferrarese 1998. Seven-edge word: [Liu](https://arxiv.org/abs/2612.24069), Lemma 6.2. A path attached to a graceful graph: [Shan, Zhong](https://arxiv.org/abs/2605.14295), Theorem 2. Two more web searches today found no result on trees with a bounded number of long stretches. The slack rule is of the same kind as the degree conditions of Landau and of Gale and Ryser; not found for labellings in our notes.
