# Referee A: past the wall (Theorem 15, with 13 and 14) — 1 Jan 2027 UTC

Read: [`unequal_B.md`](../../../notes/proofs/unequal_B.md) §§1–6 against [`below_root_B.md`](../../../notes/proofs/below_root_B.md), [`spread_B.md`](../../../notes/proofs/spread_B.md), [`weave_B.md`](../../../notes/proofs/weave_B.md) (taken as given) and [`UNEQUAL.md`](../../../src/blurred/UNEQUAL.md). [Brief](../../../notes/briefs/2027-01-01_past_the_wall_referee.md). Own programs: [`work_past_the_wall/`](work_past_the_wall/). The page's programs were not run, before or after. I am an AI model.

| claim | verdict |
|---|---|
| **Theorem 15** (§6) | **stands.** One added sentence after it (growing degrees) is false as written; see word 1 |
| **Theorem 13 (B)** and its general form (§4) | **stands** (as changed; by reading only) |
| **Theorem 13 (A)** (§3) | **stands** (by reading only) |
| **Theorem 14** with Lemma 16 (§2) | **stands** (by hand) |

I found no break in any of the four proofs.

## Words

1. **§6, "Degrees may grow: all degrees at most (ln N)^A and all stretches at least (ln N)^(3A+2), N large" breaks for A ≤ 1.** Theorem 15's own length is 10¹²Δ²(ln N)³+2·10¹⁵Δ³ln N. With Δ = (ln N)^A the first term is 10¹²(ln N)^(2A+3), and 2A+3 ≥ 3A+2 when A ≤ 1. Smallest case: bounded degree (A = 0) gives (ln N)², below (ln N)³. At A = 1 the exponents are equal and the factor 10¹² is not covered. Right as written for A > 1. For all A ≥ 0: "at least (ln N)^(max(2A+3, 3A+1)+1)".
2. §6.3, "there are always at least 0.08R values": not for r₂ ∈ [0.48R, 0.5R] (0.02R values), nor for r₁ ∈ [M/10, M/5] (at least 40V values). The counts still suffice: at most 12 rows exclude at most 48V in all, far below 0.02R; with one interval S has two rows only, r₁ and M−r₁ each closed on about a quarter of any V values, and r₂−r₁ ≥ 0.6M puts them in different periods.
3. §6.3 takes "the counts of 3.3". There a is from [2V, ½M]; for a stretch of T₂ rows must be from K+2V on, counted from below, and 2V < K+2V. Say a from [3V, ½M].
4. §6.1, the table needs s ≥ 2, as its heading says; it does not give q = 4 (the example's pairs are separate). No use is affected (k ≥ 8, q ≥ 3280).

## Theorem 15, in the brief's order

1. **The one-row end.** Lengths N−q, …: the turned-over own places 0…q−1 are exactly the lengths 1…q; bipartite edges take places 0…N−q−1. Skolem table right for q = (3^k−1)/2, k = 3…13, and for all q ≡ 0, 1 (mod 4), 8 ≤ q ≤ 3000. Balance of the first row with F = q, the plain stage, z, rows 5.1 with a = 0, b = d−2, and Lemma T with the sides exchanged: right, by hand and by program.
2. **Sides (P).** λ ≡ [ends on different sides] + short edges. Both ends in T₁: sides are the tree's, special pieces and caps given to S there: p is even, and T₁'s special pieces have no short edge, so the count is even. T₂: each leaf piece but z has one short edge; a branch piece has one, on the one strand of my choosing; each cap has exactly one (nothing is joined in T₂). So σ is well defined and κ ≡ σ gives M whole. H needs no check: its length is N minus the rest.
3. **Short stretches and lenders.** All ranges of μ for σ = 0, 1 give the interval lengths stated (within 0.04R…0.39R) and use κ, p or σ caps as counted. σ = 1: strand counts from above are 0, 2, 4 and then 4 at row R; each lower end of an interval has two different arcs, as the arc born at r₂ lies above it. Step 1 of 6.4: a cap is odd, so arc+cap changes the parity; |Λ−F| ≤ 2R+20h follows; gifts (also the parity pair of a later family) cannot run out before the last family, by the count of 6.4.2. Halves, 8 rows for each i, 20m rows, strands 160n′: right.
4. **First part.** T₁'s supply, Lemma 3, heights and arcs use T₁ only: m ≤ ΔB, B₁ ≥ m/(2Δ), u₁ ≤ 144,000Δ³, and u₁ = w is covered. T₂ is built without reference to T₁ or to s. The one thing that crosses is s, which depends on the number of edges of T₂; the order (T₂, T₁ but its rows 5.3, s, rows 5.3, R) has no circle. T₂ with no branch node and T₁ with all of them: run.
5. **Constants.** h ≥ the sum of the table of §4 with u = 144,000Δ³; R ≥ 10⁶h from the stated length (checked in numbers too). Small m: w ≥ 2000m ≥ 6000 gives k ≥ 8. Δ large: u cut to w is allowed.

The writer's question, whether the first part uses the second: it does not (item 4).

## Own whole trees

[`build.py`](work_past_the_wall/build.py) (own builder: fan, rows 5.1–5.4, Skolem row, Lemma T, shares, passing on, tracks, end sorting) feeds only labelled edges to [`final_check.cpp`](work_past_the_wall/final_check.cpp), which checks the labels and differences, that the graph is a tree, and that it is the given tree with all stretch lengths. The checker rejects the same labelling against a tree with one edge moved between two stretches.

| w | trees | what | graceful |
|---|---|---|---|
| 27 | 1 branch node in T₁, 0 or 1 in T₂ ([`w27.out`](work_past_the_wall/w27.out)) | short stretches in both parts | 50 of 50 finished |
| 81 | 3 and 2 branch nodes ([`w81.out`](work_past_the_wall/w81.out)) | σ = 0, 1; one and five intervals; p > 0 | 50 of 50 finished |
| 243 | 5 and 2 ([`w243.out`](work_past_the_wall/w243.out)), N up to 1.2·10⁸ | the same | 10 of 10 finished |
| 243 | 6 and 0, long legs on a small core, like Y ([`w243_Y.out`](work_past_the_wall/w243_Y.out)) | z alone in T₂ | 6 of 6 finished |

Every case of 6.3 occurred in both parts where it can (counts in the outputs). No wrong labelling.

**Narrower than the page.** w = 27 to 243 in place of 2000m; degrees at most 4; first part always u = w (**no growing steps**), no rows with copies; strands moved by the 3-cycles of Lemma 2(b), not by Lemma S; "short" below 12R, one loan for each 5R of a lender; R about 30 to a few hundred heights, so c_S is not always small against R (I allowed M−pR down to 0.05R); rows placed by trial, at most 3 exchange rows in a period. Random trees that found no lender, arc or row at these sizes were given up (counts in the outputs). So the programs test the new end and the bookkeeping, not the constants.

## Theorems 14, 13 (A), 13 (B)

* **14.** (I) and (II) redone line by line; (II) is exactly what substitution gives. Lemma 16: S ≤ a(p+ℓ)/2+p₂ and (p+ℓ)² ≤ 3(p²+ℓ²/2). 2.4: core in b+1 rows; turning over keeps rows and passing nodes; β ≤ D−2; the share 3a/D+1.5(b+1)/√a holds for a ≥ 2; it implies UNEQUAL's 1/8.
* **13 (A).** R ≥ 10⁶ĥ; the centre's strands (positions y ≤ 3^j−2, arc turned 2y+1 rows up); 4w/9 strands for the exchange in every block, 2w/9 fresh arcs; heights; the three cases of 3.3; balance of families; first gifts; 86n′ arcs; 10m exchange rows.
* **13 (B).** u_j: (a), (b), (c) right; supply within part j alone; heights 2.125ku_j+157Δ²k³ with the spare K+3 inside. General form: equally many parts is the same as Σ(2−d) = 1 in T₂; the parity of T₂'s side uses degrees only.

Not re-checked: the pages taken as given, and §5's corollary.
