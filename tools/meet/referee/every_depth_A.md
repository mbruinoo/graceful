# Referee A on [EVERY_DEPTH](../../../src/blurred/EVERY_DEPTH.md) (31 Dec 2026)

**Verdict: stands with small repairs. One of them is needed: without it the bound does not follow from the text. No gap found is fatal.** The points were attacked in the [brief](../../../notes/briefs/2026-12-31_every_depth_checks.md)'s order. Not re-proved: the choice lemma ([even_branches_B](../../../notes/proofs/even_branches_B_31dec.md) section 3, statement read) and the counting lemma. [UNEVEN](../../../src/blurred/UNEVEN.md) was read for what this page takes from it.

## The first gap: the last stretch has parents at both ends (point 6)

The group `g_{J-1}` and the *extra* nodes are all placed at `t_{J-1}`, at **opposite** ends. Their children in the last stretch take either end with chance 1/2. "Lone stretches, the same law" needs about half of the children **of each parent end** at each end: a child at the other end from its parent has a slot in the lower part of `[t_{J-1}, n]`, a child at its parent's end has one in the upper part. The rows chosen in section 4 fix only how many nodes of G are low and how many are high. They say nothing about which parent. The rounding may send every child of a low parent high and every child of a high parent low, with every stated row exact. Then all these slots land in the lower part and the error is of the order of `M_F` times the children per node, which is not bounded by `Λ^K`.

Run ([`last.py`](work_every_depth/last.py): root, m equal hubs, k leaves each, numbered from the text, every number once, error counted from the edges):

| m hubs | k leaves | M | n | error, all crossing | error, split by parent |
|---|---|---|---|---|---|
| 400 | 100 | 20 | 40,401 | 1,980 | 40 |
| 400 | 500 | 20 | 200,401 | 9,980 | 40 |
| 400 | 2000 | 20 | 800,401 | 39,980 | 40 |
| 100 | 5000 | 5 | 500,101 | 24,995 | 10 |

**Repair (one sentence, section 4):** for each child family G add to the choice lemma the prefix counts, in the last stretch, of low and of high children **with a low parent** (a fixed number of extra rows; the expected values are half each). Then each parent end is a lone stretch up to ρ. This is needed in every layer. Sections 4 and 5 are otherwise unchanged.

## The other points, in order

1. **Lemma 1, the repair process: holds.** V of a family changes only if a child family, which is earlier in the list, is cored again, or the node itself leaves (taking its whole subtree). So while nothing earlier is cored, F_k only loses nodes, its determinant gives at most `K/β + K` spoilings, and the dictionary order ends. The number of cores depends on β and D only, so the bound on `|P_(i+1)|` counted over all cores holds for large n. Program ([`lemma1.py`](work_every_depth/lemma1.py), [`run1.py`](work_every_depth/run1.py), [`run2.py`](work_every_depth/run2.py); 3 and 4 layers, small thresholds in place of the powers of n, random and planted trees): it ended every time, with up to 2 repairs, and no earlier family's V changed. Control ([`control_v.py`](work_every_depth/control_v.py)): the same test over all families, later ones included, does fire. **Limit:** in these small runs the families stayed within the bound even without repair, so they do not test regularity; that rests on reading.
2. **Z and the restart: holds.** A node of Z is in no child family, so removing what hangs at it changes no V. A family recored into Z counts as a coring of that place, and its parents' family is later and run again.
3. **(6): holds.** `2 Σ_{p<q} x_p = 2 P_s(t_q)` exactly, so nothing adds up over moments. The chain has at most D links, each losing a power of Λ; `f̄ ≥ 1/Λ` turns averages over G_i into averages over G.
4. **(3) and the constants: hold.** `|A| ≤ Λ f̄` and the loss `KΛ` per layer check. There is no circle: D fixes the exponents of M layer by layer and then K₀; then β = ε/K. The number of families depends on β but enters only the constants in front, not the exponents.
5. **(2): holds.** The choice lemma is deterministic rounding, so independence of drafts is not needed. Columns are bounded because `|u|² ≤ rΛ` and there is a bounded number of families.
6. **Last stretch:** the gap above. The nesting itself is right: every family's last stretch ends at the end of time.
7. **Unnamed cases:** leaves and non-leaves in one family, a layer missing in part of the tree, many child families, and extra contacts with U (with Z added to U) cause no trouble. A family with children is large because `f̄ ≥ 1/Λ`.

## Smaller repairs

* **Section 5, "rates of G in neighbouring stretches agree up to ζ"** is used and not argued. It is true: a child family's share of a parent stretch is a ratio of linear functions of x_j, so by (3) and the identity in (6) it is the same in every stretch up to a small relative error; by induction from the top each family runs at a nearly constant rate over all time. Write this out.
* **Lemma 1:** say that the descendants of thrown nodes leave the earlier families (that is how those get spoiled); say that the dictionary's places are fixed *possible* places (series, round number), since the number of rounds changes on a rerun; say that "core it again" starts from what is left of the family.
* **Section 5, "for families without children by ρ":** from (2) as stated it is `E = KΛρ`. This is harmless.

## Limits of this report

One pass, by reading, plus the small programs above. No program builds the whole numbering for three or more layers from the text, so (6) and the nested stretches rest on reading.
