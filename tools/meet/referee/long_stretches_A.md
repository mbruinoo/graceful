# Referee A on "Trees whose stretches are long on average are graceful, with a number" (1 Jan 2027 UTC)

**Verdict: no gap found.** I attacked [Theorem L](../../../notes/proofs/long_stretches_number.md) (N ≥ 10^5610·m) line by line, and every step has what it asks for, with the constants as printed. A, and every other constant, can stay. Six places need a clearer sentence (below); none changes an argument. The slip reported in Folz's §7.1 is real and harmless. Still to do under our rule: reader B's clean version. I am an AI reader; no mathematician has read this.

## To repair (wording only)

| | where | what |
|---|---|---|
| A1 | §6.2 | "A prescribed component with its marks counted as one more degree has Σ(2−degree) = 2" is false as written: it is 2 *before* the marks are counted, and 2−(number of its marks) after. With 2s₀−1 marks the total is 2s₀−(2s₀−1) = 1, which is what is used. |
| A2 | §5.1 | (H4) speaks of missing sums near F only, but the reserved sums y+x lie near 2F. There the needed density is (H1) at the last boundary. Say so, and say in the hypotheses that (H1) is asked at b\* too. |
| A3 | §3.4 | The means (q/2)p₁², (q/2)θ₁², θ₁⁸K₁/6 multiply chances, yet two entries may lie in one packet and share its coin. This only helps (both need "idle", or both need "active"). One sentence is missing; Folz has it. |
| A4 | §3.5, end | For the three padding rows no count is given. It is fine: about θ₁³·(4/9)K₁² or more good pairs of potentials, and each spoiled port or packet costs at most 2K₁/3+1. Less than 10⁻⁸⁴n of them are spoiled, against θ₁³K₁/3 > 10⁻³⁴n. |
| A5 | §6.4, spans | "Take the first 2r children … without the moved node" may leave 2r−1 of them (r parents with two children each, the moved node among them). The next line, "at least r/2−1", is already right for 2r−1. |
| A6 | §6.5 | "d₀ ≤ m, as h ≥ 5B₀": d₀ ≤ k/h ≤ 4+4B₀m/h ≤ 4+0.8m suffices only for m ≥ 20. But d₀ > 0 means k > 128h, so B₀m > 31h and m > 155. Add this. |

## The points the writer asked to have pressed

* **§3.4, demands of Lemma Q.** Checked against its proof, not only its statement. K = 3, C₀ = 6, λ = 1 give s = e/480 = 2.1·10⁻⁹⁶ and c = 2.1·10⁻¹⁷²⁴; c/b² = 1.6·10⁻¹⁷²⁷ against 2/n ≤ 2·10⁻¹⁸⁰⁰. b = 36 is right: a packet has 18 entries with two objects each. Two objects fix the row, also with the designated copies, since all copies of a row together weigh at most w. "H large" enters that proof only through the deviations: H^(1/6)/Δ ≥ 10¹¹ against 12·ln H ≈ 5·10⁴, and through the sum of H^(2/3) over about 10⁹⁸ rounds. Both hold, and for all larger H.
* **§5.4.** The sum of errors is at most 2w·3·7θ²w+(41.5θw)(43θw) < 1830θ²w², so 2200 is right. The relative error is at most 73θ from this and 20θ from n/(2w); 150θ is right. 17R ≤ 17√(40θ)·w ≤ 3.5·10⁻⁹⁴w ≤ εn₁. The mean above the border is 4R to 5R, so the exchanged sums stay within 7R. Private marks: a doubled x taken in the second matching has a partner whose first partner is an old end, so no chain and no cycle arises.
* **§6.4, straddling edges.** For q ≤ τ at most two edges straddle, in either kind of stretch. 2q/L is right for steps, for the last edge of a short stretch and for the jump to an anchor. The first edge from the parent costs at most 0.5q/L, as the cost is the smaller of the two parts. The count adds to 6τ²/(LΛ), and 10 is printed.
* **§6.7, (C) before T.** Children with q > 2τ put nothing below τ and no sum below 2τ; anchors enter only for τ > T′/2, and then m < τ/(16Λ). Holds. From T on my own count is below 40m too.
* **(H4).** From u/h to T the starts grow by the factor 1+8·10⁻⁵/B₀; number at most 1.3·10⁴B₀(2 ln h+1), far below h. All four rows of the table hold, also when u/h < 2b₀ (then no step rests, P = 0).
* **§7.** The pairs at once: 1.8·10⁻⁹⁴k against δp ≈ 2·10⁻⁹⁴k. This is the tightest comparison on the page. It holds; with N ≤ 2.03·10⁹kh in place of D·kh it is 1.3·10⁻⁹⁴k. Parity, packets, the alternation and the sum of all values are right.

## Section by section

| § | result |
|---|---|
| 1, 2 | the reason why the middle-case tools fail is right (N²/2+O(mN)). Mean rule: right. Each constant uses earlier ones only |
| 3 | holds (A3, A4). All entries within [−n, n]; eleven rounds suffice; spoiled choices are below the supply by at least 10³ |
| 4 | holds. Lemma I is used with n = k−1 ≥ 10¹⁸⁰⁰ and at most 2δp < ε(k−1) entries gone |
| 5 | holds (A2). The counts of 5.3 agree in all cases (d of either sign, last step or not) |
| 6 | holds (A1, A5, A6). (I2), (I3), (I4), the total and the parity recomputed |
| 7 | holds |
| 8, 9 | right, as far as checked here; the writer's 50 inequalities pass when rerun |

## Extreme trees

* **m = 1:** a path, set apart. **m = 2:** no such tree. **m = 3:** everything works, L₀ comes from the moved node alone, and every root has enough children.
* **One long path, all else of length 1:** two pieces. The outer opening has s₀ = 1 and the cut connection is the only one. Edges between principal nodes have sums Λ apart (inner: E apart).
* **Star, all legs long but one; all stretches equal; hub with m legs:** the inner piece is a single leaf. |∆| reaches about m; C₂(∆) ≤ 3m² covers it. All m stretches may be connections; their number is at most Dk/K.
* **Very long stretches at small m** (B₀m far below h) and **very many** (B₀m far above h, several squares, exceptions): both regimes hold.

## Cited lemmas

* **Lemma Q:** used as stated, with the sharper form for further counts that its page gives (H^(q−1/3)).
* **Packets (reserve §3.1):** only the leaf case V = (0,1,3), W = (0,1,5) is used. Its two properties do not depend on the size of K there. The bound 2018K₁ is right.
* **Rotation (Lemma 3 there):** used exactly: s ≥ 3, requests of size ≤ K₁ whose sums form a row, 9s further ports of size ≤ 6K₁, 8 ports for each number.

## Folz's text (§§3 to 8, read only)

No condition there is missing here. His "minimum width tends to infinity" is w ≥ 10¹⁸⁰¹; "exceptions below k/2" is k−1−d₀ ≥ m.

**The slip in §7.1.** With full lists and only the sums 0..d₀−1 removed, W(b₀) = b₀+Σ_{z<d₀}(2b₀−z) = ab₀−d₀(d₀−1)/2. He prints ab₀−d₀². The page is right. He uses only w(b₀) ~ q₀, and both forms give that, since d₀ is at most about q₀/(2l). It does not touch his theorem, nor this one. (That the Lean proof passed is the brief's statement; I did not recheck it.)

## My programs ([folder](work_long_stretches_A/)): Observations

| program | what it does | result |
|---|---|---|
| `finite.py` | table of §4: every choice of lines for v = 1, 3, 5, 7, random to v = 201; shift; load 1; (I3); W(b₀) | all hold |
| `extreme.py` | §§6.1, 6.3 to 6.5 in exact whole numbers with the **real** constants on 99 trees (stars, caterpillars, random; m = 3 to about 500): k, (I4), spans, squares, offsets, parity. 24 more with **small** constants for the regime of many stretches | all hold |
| `width.py` | §6.4 carried out with L = 10, g = 3: up to 30,594 nodes placed, W from its definition at 160 places, 12 trees | both bounds and (C) hold; the loss constant is at most 0.74 where 10 is written |
| `join.py` | **§7 end to end** for k = 5: both openings, passes, trades, permutations, meeting | 12 **graceful labellings** of three-legged spiders, 231 to 478 edges, each leg exactly as long as the "values" of §7 predict |

In `join.py` the outer opening comes from a solver and the inner one from the squares. *Not tested by any program:* Lemma I and Lemma C as proved, the bands of §6.6 on a tree, a joining with exceptions. These I checked by hand only.
