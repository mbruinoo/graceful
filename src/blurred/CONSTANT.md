# Blocks of constant length on the line (31 Dec 2026)

**Theorem.** For every Δ and every ε > 0 there is a C such that every tree on n nodes with at most Δ edges at a node has a one-to-one numbering
by 0..n−1 in which every block of lengths (jC, (j+1)C] holds between (1−ε)C and (1+ε)C edges (the last, shorter block: its size ± εC).
**C does not depend on n.** Graceful is C = 1; this is not graceful, and C here is astronomically large.

**Status:** argument written here, **unrefereed**. Self-contained: it does not use [`WRITEUP.md`](WRITEUP.md), whose C = O(ln n) theorem it
contains. The route is the helm's (brief `notes/briefs/2026-12-31_blurred_constant.md`: reshuffle inside shrinking groups, local lemma), with two changes
made by the worker: balanced units (§2), and a smoothed density carried down the levels in place of the counts (§4). Exact counts are not reached.

![17 nodes: four chunks, two balanced units, numbered from both ends](../../figures/blurred_units.png)

*A tree of 17 nodes, chunks of s = 4 ([script](../figs/blurred_units.py)). Edges inside a chunk in slot 0 are the long ones, those in slot 1 shorter.
Dashed edges join chunks and can have any length.*

## Words

| word | plain meaning | example |
|---|---|---|
| chunk | exactly s nodes forming a few whole subtrees of what is left of the tree | a colour in the figure |
| unit | two chunks, not joined by an edge, placed together: s nodes numbered low, s high | blue with purple or so |
| slot | the unit's place; slot a takes numbers as..as+s−1 and n−as−s..n−1−as | slot 0: 0–3 and 13–16 |
| group | an interval of consecutive slots; groups are split into smaller groups, level by level | |
| connecting edge | an edge between two units | dashed |
| density f(y) | expected number of connecting edges per unit of y, if every unit sat at a uniformly random point of its group | |

## 0. Plan

Edges inside a chunk get a length fixed by their slot, one edge per length, **whatever order the units are in** (§3). So only the few connecting
edges matter, and only an upper bound on them: the order must be chosen so that no block gets many. Choose it by splitting all slots into groups,
each group into smaller ones, and so on down to groups of constant size; at each split, deal the units of a group to its subgroups at random and
use the local lemma to keep the density of connecting edges almost what it was.

## 1. Chunks

Root the tree. From a subtree R containing the root, with more than s nodes, one can remove exactly s nodes as at most q = ⌊Δ ln s⌋+1 whole
subtrees, taken one after another: with k still to take, let v be a deepest node with more than k nodes below and including it; its largest child
subtree has between k/Δ and k nodes; remove it; k shrinks by a factor 1−1/Δ. Repeat until at most s nodes remain (the **remainder**). So there are
chunks of exactly s nodes; **each has at most q edges to chunks cut later or the remainder**, every edge between chunks is one of these, and a chunk
has at least s−q edges inside it. The chunks, joined when an edge runs between them, have at most sΔ neighbours each.

## 2. Balanced units

Colour the tree's nodes in two colours so that every edge joins different colours. Let d be the difference between the two colour counts in a chunk
(0 ≤ d ≤ s). Among chunks with the same d, pair off chunks **not** joined by an edge as long as possible: while more than sΔ+1 are unpaired, one can
be paired. So at most (s+1)(sΔ+1) chunks stay unpaired; with the remainder that is at most L₀ = s(s+1)(sΔ+1) + s nodes, a constant.
In a pair (A, A′) number low the larger colour class of A and the smaller of A′; high the other two classes. **Each unit has exactly s low and s
high nodes**, and no edge joins its two chunks.

With M units, slot a ∈ {0..M−1} takes low numbers as+r and high numbers n−1−as−r, r ∈ [0,s). The left-over nodes take the middle numbers
sM..n−sM−1 in any order. This is one-to-one onto 0..n−1 for every order of the units, with no running balance to keep.

## 3. Edges inside chunks

An edge inside a chunk joins a low and a high node, so in slot a its length lies in (n−1−2as−2s, n−1−2as]. A unit has between 2(s−q) and 2s such
edges. For a block I of size ℓ ≤ C: the slots whose window lies in I number at least ℓ/(2s) − 3, apart from lengths of order L₀ at the short
end (where there are no slots); those whose window meets I at most ℓ/(2s) + 3. So the inside edges with length in I number between
ℓ − qℓ/s − 6s − 2L₀ and ℓ + 6s. The edges at left-over nodes number at most ΔL₀.

## 4. Connecting edges

Let e join units A ≠ B; say it is **opposite** if its ends are on different sides (one low, one high) and **same** otherwise. If A, B are in slots
a, b then an opposite edge has length n−1−(a+b)s − r − r′ and a same edge has length |(a−b)s + r − r′|. So write y = a+b, or y = |a−b|.
Lengths in I force y into an interval of size ℓ/s + 2.

**Potential.** A *level* is a partition of the slots into groups (intervals) together with the set of units assigned to each. For such a level let
X_A be uniform on the real interval covered by A's group, X_B likewise, independent; Y_e = X_A+X_B or |X_A−X_B|; and f^τ(y) = Σ over connecting
edges e of type τ (opposite or same) of the density of Y_e at y. If all groups have at least G slots, each density is at most 2/G and is Lipschitz
with constant 2/G² (a trapezoid, folded for |·|), and Y_e lives on an interval of size at most the sum of the two group sizes.

**Levels.** G_0 = M, G_{j+1} = ⌈G_j^{3/4}⌉, stopping when G_J ≤ g, a large constant chosen below. Groups at level j have between G_j and 2G_j slots;
each is split into consecutive subintervals with sizes between G_{j+1} and 2G_{j+1}. (If M ≤ g, then n is bounded: take C ≥ n.)

**Start.** One group. There are at most 2qM connecting edges (§1: at most q per chunk, 2M chunks). Sum of two uniforms on [0,M) has density
at most 1/M, their distance at most 2/M. So f_0^τ ≤ η_0 = 4q.

**Step.** Let level j have f^τ ≤ η everywhere (η ≥ 4q ≥ 1), G = G_j, G′ = G_{j+1}. Deal the units of each group to its subgroups uniformly at
random (with the right sizes), independently for different groups. **There is a choice with f_{j+1}^τ ≤ (1 + 2/G + 19 G^{−1/8})·η everywhere.**

*Mean.* For A, B in different groups E[density of Y_e] is exactly the old one. In the same group of size P ≥ G, the joint density of (X_A, X_B)
after dealing is at most 1/(P(P−1)) (different subgroups: exactly; same subgroup c: (1−1/|c|)/(P(P−1))). So E f_{j+1} ≤ (1 + 1/(G−1)) f_j.

*Windows.* Put λ = G′²/G^{9/8} (about G^{3/8}; so λ ≤ G′/4) and cut the y-axis into windows W of size λ. Let Z = (1/λ)∫_W f_{j+1}^τ =
(1/λ) Σ_e p_e, p_e = P(Y_e ∈ W) ≤ 2λ/G′. Only the edges R whose level-j support meets W can have p_e > 0. Their old supports lie within 4G of W,
so |R| ≤ ∫ f_j ≤ η(8G + λ) ≤ 9ηG. **Bad event B(W,τ):** Z > (1 + 2/G + G^{−1/8}) η.

*Concentration.* Z depends only on the subgroups of the at most 2|R| ≤ 18ηG units at ends of R. Reveal these one at a time. Changing the subgroup
of the revealed unit can be coupled to swapping it with one other unit; a unit has at most 2sΔ edges; so Σp_e moves by at most 4sΔ·2λ/G′ = 8sΔλ/G′.
By Azuma's inequality, with t = ληG^{−1/8},
P(B) ≤ exp(−t²/(2·18ηG·(8sΔλ/G′)²)) = exp(−η G′² G^{−5/4}/(2304 s²Δ²)) ≤ exp(−c G^{1/4}), c = 1/(2304 s²Δ²).

*Dependence.* The independent choices are the dealings, one per group. B(W,τ) uses the dealings of the groups containing units at ends of R: at most
18ηG groups. A group has at most 2G units and so at most 4sΔG edges, and each edge is in R for at most 4G/λ + 2 windows. So each dealing is used
by at most 32sΔG² events, and each bad event shares a dealing with at most d ≤ 18ηG·32sΔG² others: d = O(G³). For g large (depending on s, Δ),
e·(d+1)·exp(−cG^{1/4}) < 1 for every G ≥ g. By the **local lemma** (symmetric form) some dealing avoids every bad event.

*From windows to points.* For y in W: only edges of R are non-zero on W and each is 2/G′²-Lipschitz, so
f_{j+1}(y) ≤ Z + 9ηG·(2/G′²)·λ = Z + 18 η G^{−1/8}. ∎

**Bottom.** The product Π(1 + 2/G_j + 19 G_j^{−1/8}) is over sizes with G_j ≥ G_{j+1}^{4/3} (up to rounding), smallest above g; it is below 5/4
for g large. So f_J^τ ≤ 5q. Now order the units inside each final group in any way. A connecting edge with length in I has y = a+b (or |a−b|) in an
interval of size ℓ/s+2; its Y_e lies within 4g of that y (final groups have < 2g slots). So it contributes its whole mass 1 to the integral of f_J
over that interval widened by 4g on each side. Hence the number of connecting edges with length in I is at most
2 · 5q · (ℓ/s + 2 + 8g) = 10qℓ/s + 10q(2+8g).

## 5. Putting it together

Choose **s** so large that 10q/s ≤ ε/4, q = ⌊Δ ln s⌋+1 (so s is of order (Δ/ε)·ln(Δ/ε)). Then **g** large for §4 (in terms of s, Δ). Then
**C** large compared with 10q(2+8g)/ε, s/ε and ΔL₀/ε. A block of size ℓ ≤ C holds

* at least ℓ − qℓ/s − 6s − 2L₀ ≥ ℓ − εC (inside edges alone), and
* at most (ℓ + 6s) + (εC/4 + 10q(2+8g)) + ΔL₀ ≤ ℓ + εC.

For the finitely many n too small for any of this, C ≥ n. ∎

**What rests on computation:** nothing. The proof is existential through the local lemma (Moser–Tardos would make it an algorithm). The only outside
results are Azuma's inequality and the symmetric local lemma.

## 6. Checks

[`units.py`](units.py) builds §1–§2 and a random order of the units on random trees (n = 20,000 and 100,000, Δ = 3, 4) and checks from the
definition: one-to-one onto 0..n−1, the window of every inside edge, and the y-ranges of every connecting edge. **§4 is not and cannot be tested by
program**: g is far beyond any tree that can be built. It rests on reading.

## 7. Where to attack (for the referee)

1. The mean step when A, B are in the same group (§4): the potential uses independent points even then.
2. |R| ≤ 9ηG uses the pointwise bound at level j over an interval of size 8G + λ.
3. The coupling in the concentration step, and that edges of the swapped unit outside R stay zero.
4. Pairing in §2 (non-adjacent partners; the number left over is constant in n).
5. Short lengths: there are no slots below about L₀; same edges cluster near y = 0 but are covered by the factor 2 in f_0.

## 8. Exactly C edges: what a repair would need

Each block is off by up to εC in either direction: inside edges are short by up to qC/s plus O(s), connecting edges add up to εC/4. A repair must
move about εC edges per block **without** an error that accumulates along the n/C blocks. It would need a reserve of nodes (free leaves, or the
five-node gadget of [`constant_B`](../../notes/proofs/constant_B_30dec.md) §4) spread through the slots, whose lengths can be steered from a block to
a neighbouring one, and an absorbing step that closes the last defect. Making s larger shrinks ε but never removes it. Not attempted.

## 9. Prior work

As in [`WRITEUP.md`](WRITEUP.md) §9. [Adamaszek and others](https://arxiv.org/abs/1608.01577) give distinct lengths with (1+γ)n numbers;
[Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) (abstract) give (1−ε)n distinct lengths with exactly n numbers. The statement here
(every block of a constant length filled to within εC) was not found; no new search was made beyond that of WRITEUP §9. Shuffling in shrinking
groups with the local lemma is a standard device (Beck; Leighton, Maggs and Rao's packet-routing proof is the best-known instance).
