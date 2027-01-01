# Bookkeeping audit: "almost every tree" and Theorem V (1 Jan 2027)

[Brief](../../../notes/briefs/2027-01-01_almost_all_audit.md). Pages: [almost_all_B](../../../notes/proofs/almost_all_B_31dec.md), [vanishing_B](../../../notes/proofs/vanishing_B.md), [leafy_B](../../../notes/proofs/leafy_B_31dec.md), [switches_B](../../../notes/proofs/switches_B_31dec.md). An AI reader; no new mathematics, no program run, nothing changed in the proof pages.

**Finding: nothing breaks.** No circle among the constants in either page; the leaf budget closes with room; the three quoted theorems are used within their printed hypotheses. Two small places want words and two are harmless.

Not covered: the lemmas themselves, the table T1-T7, Base beyond the places cited, and (apart from §§3.6, 3.7, 4.6) a line-by-line rereading.

## 1a. Constants, almost_all_B

| constant | chosen from | used in | must satisfy there | met by |
|---|---|---|---|---|
| δ ≤ 1/100 | given | §1, §7 | | §7 takes 10^-15 |
| γ = 1/10 | fixed | §4 | | |
| ε | δ; absolute ε0 | §§1, 3.6, 3.7, 6 | 12.5ε < δ; 31U ≤ N/32; 231U < 0.48N; Cε below 0.1μ | ε ≤ min(δ/200, ε0) |
| C1, ε0 | absolute | §§3.4, 3.7 | C1 after the bounds (i)-(iii), ε0 after C1 | yes |
| η = ε³ | ε | §3.2, 3.6 | ηN/U ≤ 9η/ε = O(ε) | yes |
| K, U | ε, n | everywhere | εn/9 < U ≤ εn/3; N ≥ 20·3^K | yes |
| κ0 | ε (through μ/U) | (L3), §4 | lower bound of c, J | depends on ε only |
| K1 | κ0 | §4.6, 4.7 | not on c2 | 1/β sits inside K^e, K^ℓ |
| K2 | fixed list of exponents | "at most P" | V, V*, 1/β | see slip 1 |
| c2, β = n^-c2 | K1, K2 | §§4, 4.8 | (2K1+2K2)c2 ≤ γ/4; L/h_s = n^-0.6 much less than β | yes |
| c (P_F = n^c) | c2 | §§5, 6 | 12c < κ = 1/4000; 4c < κ; 10c ≤ c2/6; (1-c)/900 > 0.0011 | min(10^-6, c2/60) |
| c1 | c | degree, §§4.5-6 | 90c1 < c/2; n^c1+12 ≤ P_F; c1 < c2/2; 3n^(-0.4+c1) ≤ n^-0.2 | c/200 |
| n0 | all | | every "n large", incl. Δ^(1/810000) > 2 ln n for the matching theorem | last |

Order: δ → ε (with ε0 ← C1) → η, K, U → κ0 → K1; K2 (a list) → c2 → β → c → c1 → n0. No arrow goes back.

§4.7 recomputed: e_T ≤ 10 e^(2K1) n^(-γ+K2c2+2K1c2) ≤ Cn^(-3γ/4); followers K2c2 ≤ γ/8; Azuma exponent n^0.2/(8P²).

**Where a power n^c is needed, not just P or o(n):**

| place | bound | why o(n) or P is not enough |
|---|---|---|
| property 5, max degree | n^c1 | (4.1), the counts of §6, slots per number ≤ P_F |
| extra spares | n^(1-c2/2) | (4.1) changes tests by n^(-c2/2+90c1), which must be below P_F^-10; also 4.8 open places need this to beat n^(1-c2+c1) |
| β | n^-c2 | 1/β must be at most P (followers); ln(1/β) in q_C gives n^(2K1c2) |
| factors after the last piece (§8 item 7) | n^c1 and 1/κ0 | with P = n^(K2c2) raised to the 90th the change is not small |
| test errors | n^-γ/2, n^-c2/3 | (S1) asks 1 ± n^(-10c) |
| S, pieces | 3n^(1/2+γ), n^(1/2-γ) | sum of ω, Azuma |
| finish | h = n^(1-κ) | switches |

Front's O(log n) terms and the law's errors only need to be small constants.

## 1b. Constants, vanishing_B

A = absolute (depends on Δ); "power" = σ^±A.

| constant | chosen from | used in | must satisfy | met by |
|---|---|---|---|---|
| σ = min(L/n, σ0) | σ0 depends on Δ | all | A ≤ 1/σ for the finitely many A | σ0 |
| γ, λ = σ/8, η = σ⁴, ε = σ⁹ | σ | §3 | ε ≤ σ³ηλ; η ≤ σ²λ | yes for σ ≤ 1/8 |
| μ, ν, C, e0 | powers of λ, η, ε | §§3, 9 | free of K and g | they are (Lemmas 2, 9, 10 use no K, g) |
| K1 | e0 | §8, s1, Lemma 6(e) | σ^K1 ≤ e0²/A | yes |
| C8, K | K1 | §§4, 6 | C8 ≥ A·K1 | yes |
| C1, g | K | §4 | K ≤ g ≤ C; g large | yes; ρ ≤ A/g ≤ 1/(100Δ) |
| c2, c3, c4, a | Δ | §§10, 11 | c3 = min(c2,γ)/4; a = c4/8 < c4 | yes |
| c5, c6 | a | §12 | 2c5 = a/4 ≤ a/2 | a/8, a/16 |
| K0, s0 = σ^-K0 | all earlier exponents | §§6-11 | gains s^-b beat every power; K0 much larger than K1 | chosen after them |
| m, T | g, s0 | §5, §6 | T ≥ g^(10^4), T ≥ s0³; g ≤ T^(1/10) | yes; m ≤ n^(1/2) by step 14 |
| s1 | T, K1 | §6 | s1 ≥ Tσ^-K1 | yes |
| B, W, T1 | s1 | §7 | 2s1 ≤ T1^(1/4) | T1 = (Δ\|W\|+2s1)⁴ |
| c_F | a, Δ | §12 | c_F ≤ 10^-6; 10c_F < c5; 200c_F ≤ c5/4; 60c_F < c6/2; c_F(Δ+1)/200 < a/2 | min(10^-6, a/(10^4(Δ+1))) |
| c | all powers, c_F | §0 | every power ≤ n^(c_F/1000), so τ = n^(-c_F/200) is below every power | last but n0 |
| n0 | all | | | |

Order: Δ → σ0 → (λ, η, ε) → μ, ν, C, e0 → K1 → C8, K → C1, g; c2..c6, a from Δ alone → K0, s0 → T → s1 → T1 → c_F → c → n0. No arrow goes back. The one possible loop (e0 → K1 → K → g → e0) is open because the law's constants do not involve K or g.

**Power, not o(n):** leaves n^(1-c) with c tiny (the share σ may be a power); C_a s^(1-a) used in advance; kept leaves s^(1-a) against leftovers s^(1-c4); last stage reserve τ = n^(-c_F/200), loose sets τ1 = n^(-30c_F), leftovers n^(1-c6) ≤ n^(1-30c_F); each e0, μ, ν must be a power so that s^-b beats it.

## 2. Leaves and nodes in almost_all_B

Supply: (1/3+δ)n leaves (property 4). U ≤ εn/3, 3^K = 3U ≤ εn.

| use or loss | size |
|---|---|
| front: u 5, v 6 | 11 |
| front: 3^K-1 stars × 12 (includes the ⌈βh_s⌉ held for open places) | ≤ 36U |
| front: single edges, one leaf each, (3^K-1)/2 | ≤ 1.5U |
| extra spare stars, 12 each; extra spare pairs, 1 each | 13·⌈n^(1-c2/2)⌉ = o(n) |
| further leaves at u and v (cannot wait) | ≤ 2n^c1 = o(n) |
| waiting leaves, m_L = ⌈(n+1-42U)/3⌉ | ≤ n/3 - 14U + 2 |
| **total** | **≤ n/3 + 23.5U + o(n) ≤ n/3 + 7.84εn + o(n)** |

With ε ≤ δ/200 this is ≤ n/3 + 0.04δn + o(n) < (1/3+δ)n. **Closes.** The 12 leaves of the spares become finish slots (§4.8); they are counted above once. Random trees: 1/e - 1/3 = 0.0345, and δ = 10^-15.

| nodes | needed | excluded | supply |
|---|---|---|---|
| property 2 (13 neighbours, 12 leaves) | 3^K-1 + ⌈n^(1-c2/2)⌉ ≤ εn+o(n) | u, v and their neighbours, ≤ 2n^c1+2 | δn: closes |
| property 3 (2 neighbours, one a leaf) | (3^K-1)/2 + ⌈n^(1-c2/2)⌉ ≤ εn/2+o(n) | same | δn: closes |

The two kinds are different nodes (13 against 2 neighbours). Non-front count: inner m-15S, waiting m_L, spares 15S add to f = N+2-42U (S = ⌈n^(1-c2/2)⌉). Free lengths N-37.5U+½ = h0+m+m_L: checked. In §7 the constants 4.7·10^-15 and k = 13 for property 1 are right.

## 3. Quoted theorems against the print

Read from arXiv, versions as cited (1907.09946v1, 1405.6559v2, 1611.02246v5).

* **EGJ, Theorem 1.2.** Printed: ε = δ/(50r²); Δ(H) ≤ Δ; codegree ≤ Δ^(1-δ); e(H) ≤ exp(Δ^(ε²)); at most exp(Δ^(ε²)) weight functions; conclusion for ω with ω(E) ≥ max ω·Δ^(1+δ). The quotations (r = 3, δ = ½, ε = 1/900) agree.
* **Montgomery, Lemma 2.8:** 3 | n, sides n and 2n/3 + 2n/3, degree ≤ 40, any n/3 of Z removed. **Kwan, Lemma 5.3:** 3n, 2n + 2n, remove n. switches_B uses n = h = ⌈n^(1-1/4000)⌉ in Kwan's form: agrees.

| use | codegree | edges, weights | ω(E) large enough | other |
|---|---|---|---|---|
| switches §5 (almost_all §5 and all finishes) | ≤ 2P ≤ Δ^½ | ≤ n² edges; ≤ 9n²+1 functions | n^(2-2κ-4c) ≥ Δ^(3/2) | max degree ≤ Δ: ok |
| leafy 7.4, 8.4 | ≤ 2·(tree degree) | polynomial; ≤ one per number | νs² ≥ s^a·(Cs)^(3/2) | ok (slip 2) |
| vanishing Lemma 7 | 1 | ≤ T²; 5 functions | T^1.49 ≥ 2T^(3/4) | weights ≤ T^-½, so probabilities ≤ 1; b = 1/2000 < 1/1800: ok |
| vanishing 11.4, 12.4 | ≤ 2Δ | as leafy | νs² ≥ s^a (power)(Cs)^(3/2) | D = (1+2s^-c3)s/C: ok (slip 2) |
| Montgomery/Kwan, switches §3 | | | | Z has 2h, h removed; at most 40 neighbours matches (S4) k ≤ 40: ok |

**Theorem SW's own hypotheses** (leafy 8.7, vanishing 12.7, almost_all §5): numbers and lengths in range after the shift (even change of the sum); w ∈ [1/(2n*), 9/(τ²n*)] inside [1/(P_F n*), P_F/n*]; at most Δ (almost_all: n^c1+12) slots per number; |A| = |Y| = |D|; smaller c allowed by SW's remark, which matches the inequalities listed there. No uniformity beyond 3-partite triples is asked.

## 4. Sections 3.6, 3.7, 4.6 of almost_all_B

θ: (4·0.0018+0.0181)/19 = 0.001332 ≤ 0.00134 = 0.623μ; with 2·10^-5, 0.633μ ≤ 0.65μ; two terms below 0.1μ leave at least 0.1μ: ok. s_k/50 ≥ 1/300 > μ: ok. 19 partner blocks of ≥ U numbers: ok. §3.6: ηN/U = O(ε), h0 = 4.5U-1.5: ok. §4.6: first-order terms cancel as stated, K1 free of c2: ok. The fresh reader's five corrections are in the text.

## List of slips

| no. | place | what | grade |
|---|---|---|---|
| 1 | almost_all §0.3, steps 6 and 9 | K2 must cover powers of n^c1, but c1 is chosen three steps later. It is fine because c1 ≤ c2 always (c1 ≤ c2/12000). Add: "with c1 ≤ c2". | needs words |
| 2 | leafy 7.4 and vanishing 11.4 | The bound ω_y(E) ≥ νs² is the (Q2) count on all triples; the matching theorem is applied to the thinned hypergraph, and the page invokes Chernoff for degrees only. Add: "and, by Chernoff, each ω_y keeps at least a constant multiple (a power) of its mean". | needs words |
| 3 | leafy 8.7, quoted (S3) | "u ≠ u′" where switches_B says "different elements, also two leaves at one number". The table covers that case (coincidences are one equation each). | harmless |
| 4 | almost_all §4.8 | "and last a pair": say it is one of the ⌈n^(1-c2/2)⌉ spare pairs (the count m-15⌈..⌉ assumes so). | harmless |

No slip of grade "breaks".
