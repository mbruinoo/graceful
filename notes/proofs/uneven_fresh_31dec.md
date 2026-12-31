# Fresh reader on "Trees of diameter at most 6: every length is right up to a power of log n" (31 Dec 2026)

**Verdict: stands, with small repairs of wording. No gap was found that touches the bound 2|U| + 60,000·(log₂ n)⁴.**
First point where the page says less than it needs: the choice lemma quoted in section 1 (repair 1). It is true with the stated constant; a proof is below.

Page read: [`uneven_B_31dec.md`](uneven_B_31dec.md), alone. Not opened: UNEVEN.md, the referee reports, the check programs, and the four write-ups the page takes its tools from. I re-proved those tools instead. No status is set here.

## What was checked by hand

| part | result |
|---|---|
| Counting | Right. With g edges given up and Δ the largest difference, the edge of rank j has its slot within g + 1 + Δ of j |
| Filling | Right. The z_i are the minimum of Σz_i − Σlog z_i − Σw_J·log Z_J, which is strictly convex and grows to infinity |
| Order, signs | Right for any norm; the sketch on the page is enough |
| Choice per item | Right with ρ = 8(λ+1)(λ+2); not provable from the page (repair 1) |
| Lemma 1 | Right. 1−h is the determinant ratio; the smaller lattice is all of E′ ∩ Z², so a basis extends and the old determinant is t²·(new), t ≥ 1 whole. Start values n⁴ and n² right, also at rank 1. Count N/4 + N/4 right. R ≤ λ right |
| (1)–(5) | All constants recomputed. x_{2q} is within 4α and x_{2q−1} within 6α, hence 5α for half the difference. (5) gives 42D ≥ 336 > 300 |
| Lemma 2 | Right. The separating function is allowed to be 0 on the family (then the strict inequality fails at once). 5DL ≤ (5/48)M < M/9, against at least M/2. The corner has no or two broken θ; rounding costs at most 2^(k−1) − 1 leaves |
| Section 4 | At the end where G_b's hubs sit, the kids before stretch b carry exactly Λ_b leaves; so one border kid at most, and matched kids never share a position |
| Lemma 3 | Every interval recomputed, both cases, also F = 1 and w = 1. 17, 22, 11 and 23 are right |
| Kid edges, 137 | Right. Both σ and pl are monotone and the group changes at whole counts, so shifting by 23 kids is legitimate at group borders |
| Section 6 | (6), 0.14, 1.41, 1.25 (I get 1.21), 2.7, δ, both shifts of real against planned slots, |U|−1, and all coefficients of (7) recomputed: right |
| Numbers | Right. λ ≤ 36 is trivial, also at 36 (1.008·10¹¹ against 6.9·10¹⁰); for λ > 36 the total is below 57,000λ⁴ |
| Theorem 1 from 2 | Right, also for diameter 5 (either middle node) |

## Repairs (none changes a constant)

1. **Choice lemma, section 1.** It is cited from two other files and its proof is not on the page. A paper needs it. Short proof: give every option a place in a binary tree over (end, unit cell of time) and one over unit cells of slot; each option lies in at most 2(λ+2) tree intervals. Keep "chances of a leaf add up to 1" exact, and drop a tree interval once it has at most 4(λ+2) unsettled options. Every leaf still open has two unsettled options, so there are always fewer conditions than unknowns and one can go on. Each tree interval ends within 4(λ+2) of its expectation, a prefix is at most λ+1 of them, and all leaves are low plus high: 8(λ+1)(λ+2).
2. **Counting and filling, section 1.** The same: two lines of proof each would make the page self-contained. "No edges in its set G" means nothing to a reader of this page.
3. **Ties, section 6.** "Just before a node of planned time y": all hubs of a group have the same planned time, so nodes *at* time y can come before it. The bounds must hold for "≤ y" as well as "< y". They do, because the plan is continuous in y. One sentence.
4. **Kid edges, section 5.** The "22 more for kids of this half that ended before τ_B" cannot happen: the low half starts exactly at Λ_B, so all its kids lie in stretch B. The proof is right as it stands; 137 could be 115.
5. **Numbers, section 6.** 48·5.23·11.56 is 2,902.02, a hair above the 2,902 printed. The unrounded product is below 2,896, so the bound is true; print 2,903 or round later. 19.6 · 2,903 is still below 56,900.
6. **Lemma 3, stretch B.** Say that the 3m also contains the change of the mean caused by the inexact cut (at most m/2 on the low line, already inside "at most m").

## What was tested by programs of my own

Written from the page, nothing imported, not committed (this unit writes one file).

| test | result |
|---|---|
| Lemma 1, greedy removal: 300 load tables (random, heavy, geometric ladders), each with L and with L/10 so that hubs really are removed | no failure; at most 0.26 of the proved count |
| Order, signs and the relations (2), (3), with α = D√L: 75 random families, 1 to 3 classes | no failure; signs reach 0.75 of 2D, (3) about 0.10 of its bound |
| Lemma 3, kid edges, leaf edges: 54,569 lines of kids with orders swung to the allowed extremes and random or extreme cuts, loads up to 127, also F from 1 | no failure: 2.7 where 22 is proved, 1.6 for 11, 5 for 137; slots and tags of leaf edges agree to 4 decimals |
| Hub edges alone, 167,746 mass profiles random or at the limits ⅛ and 0.14 | no failure: 1.05M where 2.7M is proved |
| Whole trees numbered by the plan, small M, real numbers given out: 6,476 | every node number used once; real slots inside the claimed window; error at most 0.23 of the final sum with measured δ and Δ |

A first version of the last program did not enforce (4) and (5). It stopped once, in a stretch with almost no kids, and showed hub differences up to 3.4M. With conditions like (4) and (5) enforced neither came back (hub differences at most 1.21M). So those conditions are needed, and the page does prove them.

## Not checked

* **The true M.** It needs trees far larger than I can run. The small groups in the whole-tree test are well mixed by hand, not by the order lemma. Lemma 2 at its constant is checked by hand only.
* **The choice lemma by program.** In the whole-tree test leaves were placed by a simple random rule and the resulting δ measured. Its constant rests on the proof in repair 1.
* **The four source files** of the tools: not opened, so whether they say what the page quotes was not compared. The quoted statements are true.
* **Prior work.** One quick search: Hrnčiar and Haviar for diameter 5, and [Superdock](https://arxiv.org/abs/1402.6570), who calls diameter 6 open (2014). Nothing newer that settles diameter 6 turned up; that search was not thorough. The two papers named as nearest results were not opened.
