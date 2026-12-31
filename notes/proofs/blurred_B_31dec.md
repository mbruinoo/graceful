# Every interval of lengths gets about its share of edges (reader B, 31 Dec 2026)

**What is shown.** A tree with at most Δ edges at a node can be numbered by 0..n−1, one-to-one, so that **every** interval of
consecutive lengths holds as many edges as it has lengths, up to ε/4 of that and a constant. The constant depends on Δ and ε
only, not on n. So blocks of a constant length C are each filled to within εC. Graceful is the case "every block of length 1
holds exactly 1 edge"; this is far from it, and C is enormous.

**Reader B's check:** passed (the argument below; programs in [`check_blurred_B/`](check_blurred_B/run.sh)). No status is set here.
First version: [`CONSTANT.md`](../../src/blurred/CONSTANT.md); referee A: [`blurred_A.md`](../../tools/meet/referee/blurred_A.md).
The route and every main step are theirs. Changes are listed in §9.

## Theorem

Let Δ ≥ 2 and 0 < ε ≤ 1. There are numbers K and C₀ = ⌈2K/ε⌉, depending only on Δ and ε (formulas in §7), such that every tree on n
nodes with at most Δ edges at a node has a bijective numbering of its nodes by 0..n−1 with, writing N(I) for the number of edges
whose length lies in I:

  **| N(I) − |I| | ≤ (ε/4)·|I| + K** for every interval I of consecutive lengths in {1, …, n−1}.

**Corollary (blocks).** For every C ≥ C₀, every block (jC, (j+1)C] holds between (1−ε)C and (1+ε)C edges, and the last, shorter block
its size ± εC. One numbering serves all C ≥ C₀ at once. (|I| ≤ C gives (ε/4)|I| + K ≤ εC/4 + εC/2.)

**Size.** C₀ = O(Δ¹⁷ ε⁻¹⁰ ln¹³(2Δ/ε)): polynomial in Δ and 1/ε, with a huge leading constant (for Δ = 3, ε = 1 the formulas give
C₀ ≈ 10⁵⁸). Below n ≈ C₀ the statement is empty.

![19 nodes, chunks of 4, two units, and the linear diagram](../../figures/blurred_B_units.png)

*A real small case of the construction of §§1–3 ([script](../../src/figs/blurred_B.py), which re-checks the numbering).*

## Words

| word | plain meaning | example in the picture |
|---|---|---|
| chunk | exactly s nodes making up a few whole subtrees of what is left of the tree | one shade: 4 nodes |
| unit | two chunks with no edge between them, numbered together: s nodes low, s high | the two blues |
| slot | a unit's place a; it takes numbers as..as+s−1 and n−as−s..n−1−as | slot 0: 0–3 and 15–18 |
| connecting edge | an edge between two different units | dashed |
| left-over | nodes in no unit; they take the middle numbers | grey, and no other |
| group, level | a level cuts the row of slots into intervals (groups); the next level cuts each group again | |
| density f(y) | expected number of connecting edges per unit of y, each unit at a random point of its group | |

## 1. Chunks

Root the tree. **Lemma.** From a subtree R containing the root, with more than s nodes, at most Δ children at any node, one can remove
exactly s nodes as at most q = ⌊Δ ln s⌋+1 whole subtrees taken one after another. *Proof.* With k nodes still to take, let v be a
deepest node whose subtree has more than k nodes. Each child subtree has at most k nodes, together at least k, so the largest has
m with k/Δ ≤ m ≤ k. Remove it; k becomes k−m ≤ k(1−1/Δ). The root stays. After i removals k ≤ s·e^(−i/Δ), which is below 1 once
i > Δ ln s. ∎

Repeat until at most s nodes remain (the **remainder**). This gives chunks of exactly s nodes. Each removed subtree hangs by one edge
from a node still present, and every edge between two different chunks (or chunk and remainder) is such an edge. So **a chunk has at
most q edges to chunks cut later or to the remainder**, at least s−q edges inside, and (degrees) at most sΔ neighbouring chunks.

## 2. Units and slots

Colour the nodes in two colours so that each edge joins two colours. A chunk's difference d between its two colour counts is in
0..s. Among chunks with equal d, pair chunks **not** joined by an edge while possible. If more than sΔ+1 of them are unpaired, one of
these has a non-neighbour among the others, so at most sΔ+1 stay unpaired for each d. Unpaired chunks and remainder hold at most
**L₀ = s(s+1)(sΔ+1) + s** nodes: the left-over.

In a pair (A, A′) the low nodes are the larger colour class of A and the smaller of A′; the high nodes are the other two. So a unit has
exactly s low and s high nodes, and every edge inside one of its chunks joins a low node to a high one.

Let M be the number of units, so n − 2sM ≤ L₀. A unit in slot a ∈ {0, …, M−1} numbers its low nodes as+r and its high nodes
n−1−as−r (r ∈ [0, s), in any fixed order within the unit). The left-over takes sM..n−sM−1. This is one-to-one onto 0..n−1 **for every
assignment of units to slots**.

## 3. What does not depend on the order

**Inside edges.** In slot a such an edge has length n−1−2as−r−r′, inside the window (n−1−2as−2s, n−1−2as]. The windows are disjoint
and together make (n−1−2sM, n−1], which misses only lengths below L₀. A unit has between 2(s−q) and 2s inside edges. Of an interval I,
at least |I| − L₀ lengths lie in the windows' range; at least |I∩range|/(2s) − 2 windows lie wholly in I, and at most |I|/(2s) + 2 meet
it. Hence the number of inside edges with length in I is **at least (1−q/s)|I| − L₀ − 4s and at most |I| + 4s**.

**Left-over edges.** At most ΔL₀ edges touch a left-over node.

**Connecting edges.** Let e join units in slots a and b. It has type *opposite* (one end low, one high) or *same*; type and offsets
r, r′ do not depend on the order. Opposite: length n−1−(a+b)s−r−r′. Same: length |(a−b)s + r − r′|. Put y = a+b, resp. y = |a−b|.
If the length lies in I then y lies in an interval J(I) of size at most |I|/s + 2. There are at most q per chunk, so **at most 2qM**.

## 4. Levels and the density

A level is a cut of the slots 0..M−1 into intervals (groups), with each group given a set of as many units as it has slots. A group of
slots p..p+P−1 covers the real interval [p, p+P). Let X_A be uniform on the interval of A's group, independent for different units
(also two units of one group), Y_e = X_A+X_B (opposite) or |X_A−X_B| (same), and f^τ(y) = Σ over connecting edges e of type τ of the
density of Y_e at y ≥ 0.

If all groups have at least G slots, one edge's density is at most 2/G and is 2/G²-Lipschitz on [0, ∞) (a trapezoid, folded at 0 for
"same"), and its support has length at most the sum of the two group sizes.

**Sizes.** G₀ = M, G_{j+1} = ⌈G_j^{3/4}⌉, as long as G_j > g (g is fixed in §7). The last one, G_J ≤ g, is at least g^{3/4}. Groups at
level j have between G_j and 2G_j slots; each is cut into ⌊P/G_{j+1}⌋ nearly equal pieces, of sizes in [G_{j+1}, 2G_{j+1}).

**Start.** One group. Sum and distance of two uniforms on [0, M) have density at most 1/M and 2/M. So f₀^τ ≤ 2qM·2/M = **4q**.

## 5. The step

Let level j have f_j^τ ≤ η everywhere, 4q ≤ η ≤ 5q, and G = G_j > g, G′ = G_{j+1}. Deal each group's units to its pieces uniformly at
random (right numbers), independently for different groups.

**Claim.** Some outcome has f_{j+1}^τ ≤ (1 + 2/G + 19 G^{−1/8})·η for both types.

**Mean.** If A, B are in different groups, each X is again uniform on its old group and they stay independent: the expected density is
the old one. If they share a group of size P ≥ G, the joint density of (X_A, X_B) is 1/(P(P−1)) on two different pieces and
(1−1/c)/(P(P−1)) inside one piece of size c; independent points would have 1/P². So E f_{j+1} ≤ (P/(P−1))·f_j ≤ (1 + 2/G)·η.

**Windows.** Put λ = G′²/G^{9/8}, so G^{3/8} ≤ λ ≤ G. Cut [0, ∞) into windows W = [kλ, (k+1)λ). For each W and τ let
Z = (1/λ)∫_W f_{j+1}^τ = (1/λ)Σ_e p_e, where p_e = P(Y_e ∈ W) ≤ 2λ/G′. New supports lie in old ones, so only the edges R whose old
support meets W count. Their old supports have length at most 4G, hence lie within 4G of W; each has total mass 1 under f_j there.
So |R| ≤ η(8G + λ) ≤ 9ηG. **Bad event B(W,τ):** Z > (1 + 2/G + G^{−1/8})·η.

**Concentration.** Z depends only on the pieces of the units at ends of R, at most 2|R| ≤ 18ηG units. Reveal them one at a time
(Doob martingale of Σ_e p_e). Two conditional laws that differ in the piece of the unit just revealed can be coupled so that they
differ by swapping it with one other unit of its group. A unit meets at most 2sΔ edges, so the swap moves Σp_e by at most
4sΔ·2λ/G′ = 8sΔλ/G′; that bounds each martingale difference. By Azuma–Hoeffding, P(X − EX ≥ t) ≤ exp(−t²/(2Σcᵢ²)). Here EZ ≤ (1+2/G)η,
so B needs Σp_e to exceed its mean by t = ληG^{−1/8}:

  P(B) ≤ exp(−t² / (2 · 18ηG · (8sΔλ/G′)²)) = exp(−η G′² G^{−5/4} / (2304 s²Δ²)) ≤ exp(−c G^{1/4}), c = 1/(2304 s²Δ²).

**Local lemma.** The independent variables are the dealings, one per group. B(W,τ) uses at most 18ηG of them. A group has at most 2G
units, so at most 4sΔG edges, and an edge is in R for at most 4G/λ+2 ≤ 6G windows. So a dealing enters at most 24sΔG² events, and an
event shares a dealing with at most d ≤ 18ηG · 24sΔG² ≤ 2880 q sΔ G³ others. By the choice of g, e·(d+1)·exp(−cG^{1/4}) ≤ 1. The
symmetric local lemma gives dealings with no bad event (finitely many events: windows beyond the support never occur).

**Windows to points.** On W only edges of R are non-zero, and each new density is 2/G′²-Lipschitz. So for y ∈ W,
f_{j+1}(y) ≤ Z + |R|·(2/G′²)·λ ≤ Z + 18 η G λ/G′² = Z + 18 η G^{−1/8}. ∎

## 6. All levels

**The product stays below 5/4.** For g ≥ 1100⁸ list the sizes above g upwards, x₀ < x₁ < …. Then
x_{k+1} > (x_k−1)^{4/3} ≥ 2x_k, because G_{j+1} = ⌈G_j^{3/4}⌉ means (G_{j+1}−1)^{4/3} < G_j ≤ G_{j+1}^{4/3}. So
Σ x_k^{−1/8} ≤ g^{−1/8}/(1 − 2^{−1/8}) ≤ 12.1 g^{−1/8}, and Σ(2/G + 19G^{−1/8}) ≤ 20·12.1/1100 = 0.22 < ln(5/4). So by induction every level has
f^τ ≤ 4q·5/4 = 5q, which also justifies η ≤ 5q in §5.

**Bottom.** Final groups have at most 2g slots. Give each group's units its slots in any order. A connecting edge with length in I has
y ∈ J(I), and its Y_e lies within 4g of y, so its whole mass 1 lies in J(I) widened by 4g on each side. Hence their number is at most
2 · 5q · (|I|/s + 2 + 8g) = **10q|I|/s + 10q(2+8g)**.

## 7. The constants, and the end of the proof

Choose in this order:

* s = the smallest s ≥ 2 with 40q ≤ εs, q = ⌊Δ ln s⌋+1. It is O((Δ/ε) ln(2Δ/ε)).
* g = max(1100⁸, ⌈(100 c⁻¹ ln(100 c⁻¹))⁴⌉), with c⁻¹ = 2304 s²Δ². Check of §5: put x = G^{1/4} ≥ x₀ = 100c⁻¹ ln(100c⁻¹). At x₀,
  cx = 100 ln(100c⁻¹), while 1 + ln(d+1) ≤ 1 + ln(2880qsΔ+1) + 12 ln x ≤ 26 ln(100c⁻¹); and cx − 12 ln x increases for x ≥ 12/c.
* K = (Δ+2)L₀ + 6s + 10q(2+8g) + 2sg.

**Small trees.** If M ≤ g then n ≤ 2sg + L₀ ≤ K, and |N(I) − |I|| ≤ n−1 for any numbering.

**Otherwise** run §§4–6 and number as in §2. Adding §3 and §6:

* N(I) ≥ (1−q/s)|I| − L₀ − 4s ≥ |I| − (ε/4)|I| − K;
* N(I) ≤ |I| + 4s + 10q|I|/s + 10q(2+8g) + ΔL₀ ≤ |I| + (ε/4)|I| + K. ∎

The largest term of K is s·g = O(Δ¹⁷ ε⁻⁹ ln¹³), giving C₀ = ⌈2K/ε⌉ as stated. The formulas are uniform in Δ, so Δ may grow with n:
the corollary still says something for Δ up to about n^{1/18}.

**What rests on computation:** nothing. The proof is existential (the local lemma; Moser–Tardos would turn it into an algorithm). Outside
results used: Azuma–Hoeffding and the symmetric local lemma, both in their textbook forms.

## 8. Attack, and what the programs do and do not test

Tried and found sound: whether units stay balanced when a chunk is cut in several parts (yes, the colouring is of the whole tree);
whether a later part can swallow the parent of an earlier one (then that edge is inside the chunk, which only helps); edges between the
two chunks of a unit (excluded by the pairing); the mean step for two units of one group, where the potential uses independent points but
the dealing does not (factor P/(P−1), sharp); folded densities at y = 0; the dependence count over different window families; circularity
between η, g and C (none: s, then g, then K); and trees with M ≤ g (covered by K).

[`check_blurred_B/run.sh`](check_blurred_B/run.sh), one thread, Python 3, about 5 minutes. Written from the first version's text before
opening the writer's or referee's programs, which were not opened at all.

| program | tests |
|---|---|
| `layout.py` | §§1–3 from the definition on random, path, full, comb and spider trees up to n = 200,000 |
| `step.py` | §5 mean step exactly over all dealings; density height, Lipschitz, support; window-to-point, \|R\| and swap bounds; a full descent at toy sizes with the final count bound |
| `constants.py` | §7 for 30 pairs (Δ, ε): the local-lemma inequality, the product, the last inequality |
| `controls.py` | five controls, all failing as they should: unbalanced pairs; adjacent pairs; mean step without P/(P−1); g = 10¹²; units placed by hand instead of dealt (827 edges against a bound of 320) |

**Cannot be tested at proof constants:** the local-lemma step, and with it the whole of §5–6 as a statement about a tree: g ≈ 10⁵⁴ already
for Δ = 3, ε = 1. In the toy descent (g = 4, no local lemma) the density grew from 2.0–5.7 at the start to 3.5–7.9 at the bottom (one random run each), well
under 5q; that is no evidence for the step, only that nothing in the bookkeeping is off.

## 9. Changes from the first version

1. Stated for every interval I, not only aligned blocks, with error (ε/4)|I| + K: the same proof gives it.
2. Explicit constants and the polynomial size of C₀ (the first version said "astronomically large", which is also true).
3. ε ≤ 1 said; windows cut [0, ∞); the bound η ≤ 5q proved before it is used in the local lemma; the exact growth inequality for the sizes
   (referee A's four wording repairs).
4. It contains the C = ⌈K ln n⌉ theorem of [`WRITEUP.md`](../../src/blurred/WRITEUP.md) (take K ≥ C₀/ln 2, so C ≥ C₀ for all n ≥ 2), so
   the gap referee A found in that file's treatment of small n does not need repair for the theorem.

## 10. In print?

Neither this statement nor a stronger one was found. Nearest:

| source | how read | what it gives | how this differs |
|---|---|---|---|
| Letzter, Pokrovskiy, Williams, [arXiv 2511.11331](https://arxiv.org/abs/2511.11331) (v2) | §1 and §3 read, rest searched by keyword | every large tree, **any degree**, numbers exactly n: at least (1−ε)n distinct lengths (Thm 1.3) | It follows that every interval holds \|I\| ± εn edges: stronger than here on long intervals, nothing on intervals shorter than εn. Here the error scales with \|I\| down to a constant length, but no number of distinct lengths follows. Neither contains the other. |
| Adamaszek, Allen, Grosu, Hladký, [arXiv 1608.01577](https://arxiv.org/abs/1608.01577) (v6) | §1, §3.1, Definition 19 read, rest searched by keyword | Δ ≤ ηn/ln n: **all lengths distinct**, numbers up to (1+γ)n (Thm 4); the proof keeps the used and unused labels evenly spread over intervals of length proportional to n | extra numbers; no interval has too many edges, but the lower side is controlled only at length proportional to n |
| S. Li, [arXiv 2610.34877](https://arxiv.org/abs/2610.34877) | abstract and introduction | counts graceful labellings of trees | a different question |

Three web searches (summaries only): equidistributed edge differences in every interval; blocks of consecutive differences with constant
multiplicity; smooth edge-length distribution of tree layouts. A keyword pass over `LITERATURE.md` and
[`public_work_survey_26dec.md`](../public_work_survey_26dec.md) found nothing nearer. Not read: McDiarmid 2002 (not used here: §5 applies
Azuma to the revealing martingale directly), and the usual sources for shuffling in shrinking groups with the local lemma (Beck; Leighton,
Maggs, Rao), named from memory as the method's ancestors.
