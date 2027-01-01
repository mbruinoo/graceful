# Long's claimed bound 10^550000: how it works, and a first attack (1 Jan 2027 UTC)

*Added 1 Jan, later: [a stronger reader](proofs/pair_theorem.md) followed the pair theorem (§2, step 1) and found no gap. Used alone in our proof it does **not** lower the height, as this page hoped: the ladder of degree limits costs as much by itself.*

**He avoids our exponentials in two places, both checkable without the rest of his paper: (1) a matching theorem whose rows (whole pieces of the tree) need only be a small power of n in size, and (2) degree thresholds that are fixed powers of n, with no ladder of scales. The long-stretch case (Part V5 §1) is our route (Folz's) with smaller constants; no error was found in what was checked by hand. No verdict on the whole: about a third of the text was read.**

Source: C. D. Long, *An explicit order bound for graceful trees*, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), 131 pages, CC BY-SA 4.0. Primarily AI-generated, not refereed, not formally verified. His theorem is **a claim**, not Proved here. One AI reader (Sonnet); nothing of his was run or copied. Brief: [long_bound_map](briefs/2027-01-01_long_bound_map.md). Lengths of quantities below are in his letters; N = edges, n = nodes, H ≥ n/2.

## 1. Map

| case (n ≥ 10^550000) | served by | used without proof |
|---|---|---|
| long stretches: N ≥ 10^1320·m (m stretches) and N ≥ 10^1900 | Part V5 §1 | [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§3 to 8 as procedures (his Lemmas 3.1, 5.2, 8.1), with new constants |
| otherwise, and at most 10^−1500·N non-leaves | one citation | [Liu](https://arxiv.org/abs/2612.24069), Theorem 1.1: graceful if N ≥ 10^1500 × non-leaves. The one whole theorem taken as a black box; [we read](papers_read_6_liu.md) the statement, not a check of the proof |
| at least 10^−1501·n leaves and as many non-leaves | Parts A, P, S, O, L, V6, and V5 §2 onwards | Folz §§3 to 8 and 13 to 16; initial trees and one floor estimate from **his own version 2** (§§7, 12, 15), not all restated; Younso's constructions, adapted |

* **Younso** supplies the design, not a number. **Zhang** is only compared with; nothing rests on him. Standard concentration inequalities are cited.
* Inside the third case there are three openings: one busy supplier (a node with many small pendant pieces), few nodes that have a leaf (long-path mode), and otherwise a forest of bounded degree.
* V5 §1 cites "Section 2 and Appendix A" of his version 3. The same text is Part V6 §2 and the appendix of v4 (§2 compared with v3: only a renamed reference).

**Which statement is live.** Parts amend each other, applied in the order V6, V5, L, O, S, P, A; later wins.

| item | live version | replaced |
|---|---|---|
| final parameters and theorem | Part A (10^550000) | Part P's 10^2000000; earlier parts' towers |
| main matching | Part P's pair theorem, with Part A §5 (one low-probability request per row) and §§6.2 to 6.4 | S §5, O and L rounding on the main scale |
| small scales | L §1.4 with P §2.4 | |
| boundary | P §2 with A §§2, 3 | V5 version |
| private reserves | S §§4, 7, rotations from A §4 | |
| completion | S §6, V6 §8, L §4.4 | |
| long stretches | V5 §1 | V6 §2 (needs N/m ≥ 10^(10^9)) |

## 2. Where the exponentials go

**Ours** ([Lemma Q](proofs/contacts_B.md), [middle case](proofs/middle_case_B.md) §9): pair loads must be below c = (e·s^(2K+2)/…)², K the row size, because a weight may grow by (1−s)^(1−K) each round; and the degree ladder λ_(j+1) = c₁λ^(K+6) has ⌈40K₀/ω⌉ rungs.

**His step 1: the pair theorem** (Part P, "Simultaneous matching by an estimate on pairs of rows"). Rows are whole pieces, of size r ≤ about k₀ = 10^31000 in Part P. Pair loads never have to survive a worst-case growth:

1. The matching runs continuously up to time ln K, where K is the **accuracy** wanted, not the row size.
2. Two live rows: the drift of w_e·w_f is at most [|e∩f| + (Kd+s)·r_e·r_f]·w_e·w_f (d, s: caps on marked and unmarked pair loads). **Checked by hand, holds:** the drift is −2 plus the rate of rings meeting both.
3. A pair x, y whose rows reach Σ√r_e·w_e ≥ s is simply **deleted**. The expected loss is at most J/s, J a second-moment sum over pairs of rows.
4. The squared jump rate is then at most a multiple of s^(4/3)·(N+M₄)^(1/3), M_j = Σ(piece size)^j, by Hölder. **Checked by hand, holds.**
5. Each row's weight is first cut by exp(−ν·r²/2), at cost ν·M₃, which pays for the factor exp(t·(Kd+s)·r_e·r_f).
6. The remaining overlaps are paid by counting independent requests (Part O, basis lemma: u independent requests in a piece of c nodes have weight at most (A·c/H)^u).

Everything needed is then a power of H: M_j ≤ 10^15·H·k₀^(j−1) ≤ H^(1+0.016(j−1)), that is k₀ ≤ H^0.016. This is why log₁₀H must be of the order of log₁₀k₀/0.016, about 2·10^6 in Part P (Part A lowers it). **The number is one exponential of a constant.**

**His step 2: no ladder.** "Heads" are nodes of degree above H^0.868 (at most 5H^0.132), "medium" sites above H^0.695; heads get one uniform number per block of H^0.171 places, and a row may ask for at most one head (the few rows that ask two are thrown away).

**In a form we could try (untested).** In Lemma Q add the deletion rule of item 3 in place of the growth bound s^(−2K), and test whether K ≤ H^0.01 is then allowed. It would aim at the s^(2K+2) of §9, which costs one exponential in each of the four chained runs; the ladder costs another in each and needs step 2 as well, and two more per run (g^K_path, g^(−2ℓ)) come from the opening, which this pass did not compare. His note that large components are not harmless "if [one] is the only supplier of a pin" is the hypothesis to watch.

## 3. First attack: Part V5 §1 against our [Theorem L](proofs/long_stretches_number_B.md)

Same route: Folz §§5 to 8, with a three-interval matching lemma proved by packets and repair.

| | Long | ours |
|---|---|---|
| condition | N ≥ 10^1320·m and N ≥ 10^1900 (or N ≥ 10^1900·m) | N ≥ 10^5610·m |
| matching lemma: size, omissions | 10^700, 10^−44 | 10^1800, 10^−93 |
| packet chance; floor for a designated entry | 0.006; 10^−11 | 10^−9; 10^−18 |
| rounding tool | his block lemma (rows of 3) | Lemma Q |
| layer thickness θ; B₀; smallest h | 10^−98; 10^363; 10^945 | 10^−191; 10^1010; 10^2800 |

**Why smaller:** packets are switched on far more often, so omissions of 10^−44 are tolerated instead of 10^−93; θ is about the square of the omissions, and h grows like a power of 1/θ, so the saving is magnified at each step. He also keeps Folz's "θ⁴" errors at a free value ξ = 10^−205, and charges the part linear in m and the quadratic part to two separate conditions. The packet chance is something we could borrow.

**Checked by hand, holds:** the nonnegativity of the fractional weights (0.2625 < 0.35); the designation floor; contraction of displacements over eight rounds; terminal count 60εM·Σ4^i < 6·10^6·εM; supplies 10^−28 against losses about 10^−31; h(h+B₀m) ≤ γN at h = 10^945; K > (M′+3)H′+2M′D/δ; KE/B₀ = 10^−3; 200J₀ν < θ/100; 10³R/w < 10^−44.

**Tight:** 10^10·B₀²/h < ξ holds only by 10^4 at h = 10^945 (this is what fixes h).

**Not checked:** the block lemma's proof; that every place in Folz §§5 to 8 that asked for θ⁴ or θ^100 survives with ξ = 10^−205 (he says the stronger tests were slack; checking it needs Folz's text beside his). So the case is **not verified**.

## 4. Where an error would be fatal

1. **Part P's pair theorem and what feeds it** (the basis lemma, and the "forward estimate" of V6 §7.4 under it). The whole dense case, and the absence of a tower, rests here. Items 2 and 4 above are right; the rest of the proof (second moments, pinned loads, all prefixes) was read once, not checked.
2. **The substitution of constants into Folz's procedures**, both in V5 §1 and in §§13 to 16 across seven parts of amendments. Each comparison is short; the risk is one stated for an earlier parameter set and no longer true for the live one. A table of all live comparisons, checked by our own program, would be the natural next attack.
3. **The budget of cuts and omitted nodes** (Part A §§1 to 3): it must keep M₂ to M₄ small while the sites stay closed and the parity survives.

Outside his own text: Liu's theorem carries one of the three cases.

## 5. Read and not read

* **Read:** abstract, introduction, guide; Part A §§1 to 3; Part V5 §1 in full; most of V6 §§1 to 3 and its two matching lemmas (read, not checked); Part O's basis, variance and rounding lemmas; Part P's pair theorem, final parameters and assembly; the provenance statement.
* **Not read or only glanced at:** Part A §§4 to 6; V6 §§4 to 8; V5 after §1; all of L and S; Part P's boundary; most of O; his version 2; Folz, Younso and Liu for this pass.
