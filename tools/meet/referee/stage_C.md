# Referee C, the deciding read of the stage lemma (31 Dec 2026)

Read: [`STAGE.md`](../../../src/blurred/STAGE.md) **at commit 4efe76a**, whole (first cold at 69c3342, then the 8 changed lines), with [`SCALES.md`](../../../src/blurred/SCALES.md) §§1–2, [almost every tree](../../../notes/proofs/almost_all_B_31dec.md) §4, [the finish](../../../notes/proofs/switches_B_31dec.md) §2. Only afterwards the reports [A1](stage_A1.md), [A2](stage_A2.md), and [`CORNER.md`](../../../src/blurred/CORNER.md) for its interface with Lemma S. CORNER is **not** refereed here. Not re-proved: the insides of AA §§4.5–4.7, its Base page, Theorem EGJ. By hand; one small program for ranges and moments ([`check.py`](work_stage_C/check.py), [output](work_stage_C/check.out)).

## Verdict

**Lemma S stands with changes.** One step fails as worded (the surplus in §3, change 1). It is repaired by a better count that the page already contains; no new idea is needed. The other changes are formulas and quotations.

| part | verdict |
|---|---|
| Lemma 1 | stands |
| Lemma 2 | stands |
| Lemma 3 | stands |
| §3, counts and state | **stands with changes 1, 2, 3**; point 2 of the state as written is broken by the stage itself |
| §4.1 end nodes | stands, with the quotation of change 3 |
| Lemma 4, near nodes, drift | stands (its start values need change 1); wording 5 |
| §4.3 the leaves | stands with change 4 (weights written twice) |
| §4.4 pushing outwards, point 5 | stands, given change 1 |

## The changes

**1. The surplus of §3 breaks point 2, and with the page's own bound it can empty a test.** §3 moves up to O(s^(1−a₀)/κ) numbers between stages j and j+1, "evenly spread, not dedicated". So stage j uses numbers of N_{j+1} that are *not* dedicated to a stage ≤ j, against point 2 of the state. This is not only a matter of words. §4.2 needs, for every g, that missing elements take away a small share of

> #{y ∈ N_j : g+y ∈ O_j} ≈ ρs = s^(1−a₀), and ρ²s = s^(1−2a₀) for the tests with χ_gχ_g′.

Elements dedicated to earlier stages do this by typicality (two independent coins: a share O(ρ/κ)). Surplus numbers have no such protection: Cs^(1−a₀)/κ of them are *more* than all the y counted here, and "evenly spread" on the line says nothing about g+y ∈ O_j. *Smallest case:* the second stage, one end node g; the surplus taken out of N_{j+1} is allowed to contain every y with g+y ∈ O_{j+1}. Then the normaliser at g is 0 and the draw is not defined. The same holds for (Q1), so for point 5.

*Repair.* "Dedicated" is s^(1−a₀), but *really used* in advance is much less. One stage uses: end nodes and their places s^(1/2+2γ); O_j s^(1/2+2γ); F_j, G_j at most Cs^(1−c₄); K1_j, K2_j at most 2s^(1−4a₀). So replace in §3:

> *Used in advance at scale s are at most Cs^(1−4a₀)/κ elements (point 2′ of the state).* Numbers and nodes therefore agree up to O(s^(1−4a₀)/κ + s^(4/5)) at each end, and so many numbers are moved. As 4a₀ > 2a₀, this is a small share of every count in §4.2 and (Q1), whichever numbers are moved.

and point 2 becomes: *in advance only elements dedicated to stages before j have been used, at most Cs^(1−4a₀)/κ at each scale s; besides, at most Cs^(1−4a₀)/κ numbers of N_j were exchanged with stage j−1; besides, the elements of the start.* It passes on from stage to stage, because the surplus is counted from the first stage and not added up. The rows "used in advance", "nodes minus numbers due", "low minus high" and "sum" of §4.5 change in the same way.

**2. Which numbers may be moved.** Lemma 3 allows added numbers only in the core of the stage that receives them. Taken: in N_{j+1} ∩ I°s_j. Given: in N_j ∩ I°s_{j+1}, that is in [½+4.2ε, ½+5.8ε]s. The page says I°s for the first and nothing for the second. There are ≥ νs of each.

**3. The order is quoted beyond its statement.** SCALES Lemma 2(a) gives C′(√s+m) open edges, not C√s, and is stated for a path as start. STAGE uses "about √s parcels", "O(√s) edges between parcels" and "at most C√s components" at every s ≥ s₀. Say instead: *Take an order with parcels in which, for every s ≥ s₀, the first s nodes placed after the start have at most C√s edges out (edges to the start not counted), are cut into at most C√s parcels, and every window has leaf share ≥ δ/2−o(1).* CORNER §4 claims this order; so **Lemma S now rests on CORNER §4 for the order too,** not on SCALES Lemma 2 alone. An edge to the start counts only when its far node is placed; that node is then an end node, which §4.1 handles.

**4. (S1): the weight w is written with factors that ι brings again.** "w = J_L/((n_h/m_l)c(x)(1−c(y))(1−i(z))), with V, ι(y), ι(z)" is not 1 at the start (there ι = 1, and the slot sum is about 1/((1−c)(1−i))). As in AA the three tests are

> slot x: Σ_y J_L/((n_h/m_l)c(x))·ι(y)ι(z); number y: Σ_x J_L/((n_h/m_l)c(x)(1−c(y)))·V(x)ι(z); place z: Σ J_L/((n_h/m_l)c(x)(1−i(z)))·V(x)ι(y), over both systems.

These start at exactly 1. At the end ι(y) = 1/(1−c(y)) and ι(z) = 1/(1−i(z)) on what is free, up to a power of s, so the sums of w over the free triples are 1±s^(−c₃), as §4.3 needs.

**5. Wording.** (a) In "The walk forgets", the measure on pairs is J_I(x, y)ι(x)ι(y)ι(x+y); the W defined above lacks ι(x). (b) "Good time" is not defined: core tests within s^(−c₃) of their value, side tests within half. (c) First stage: the repairs of CORNER §5, point 5, use up to s₀ more numbers v+i ≥ s₀² that are not dedicated; so the exception in point 2 is 5s₀, not 4s₀. Harmless.

## What was tried against each step

**Lemma 1.** (a) Supports, ∫p* = r∫c* and (1) are right. (b) Q is +1 on both outer zones because the zones of q(t) and q(t/(1+κ)) are disjoint (7ε < 10ε); the moments are 0 at both. (c) Recomputed: 4τ₁V = τ₂V_z and (r+1)τ₁V = −d; sizes C_λh/ε. (d) In units of ε the added pairs have v from 0.2 to 3.2 near α and from 5.1 to 9.0 near β, so all are due, and the partners are core numbers. The parent sum is the tight one: its excess is ½ηr against an error C_λh/ε. The program shows it near 0 for ε = 0.0005, η = 0.01, λ = 1/16, and positive for ε = 0.0002: "ε small against η *and* λ" is really used. (e) Orthogonality is right: an affine mode has sum 0 on outer triples too, and the counts for all four leaf modes hold. The constants come from the core R in the limit picture, which contains no η; so η first, then ε, is a sound order. The ends of the core have partner sets of length 0.2ε: thin, positive.

**Lemma 2.** The four-term identity, the multiplicities, the additivity of G₀, the choice of H, ḡ, and the return to single values: no gap. For a fixed (d, x) only the places x+y and x′+y occur, so e₀s missing places cost a small share. The squares of side ωs reach both ends of the core.

**Lemma 3.** The steering keeps the counts; the coefficient of τ₁ is 1+r. ‖f‖₂ to single values is right, as two elements share at most one pair. (The Riemann sums use that the corrected kernels are piecewise Lipschitz; true, as f = β minus integrals. One line would help.)

**Lemma 4.** *Is spent randomness used again?* No. W is fixed by the past; the set of partners is the fixed set where the kernels of Lemma 1 are ≥ μ; and its count inside N_j, O_j is a statement about the coins of the beginning, for all of the polynomially many g. *Does c₂ depend on a₀?* No: (D1)–(D3) contain no χ, so ν′ and k₁ depend on Δ, δ, ε only; P enters once, as the first oscillation CP, and is beaten by s^(−c′), c′ fixed before a₀. *Side tests at half value* are enough, since only a lower bound for the overlap of two steps is used; the stationary law uses the core tests alone. Conditioning on "no element twice" costs Pk²/s ≤ s^(−γ). *A second touching node* starts a second forgetting; nodes not below it are drawn without it. Near nodes: pieces × 2Δ^(D) ≤ s^(1/2+1.7γ+o(1)), each at most P/s: in all s^(−0.3+Ka₀). This is a full answer to A2's gap 1.

**Lemma 4, one thing it does not cover:** the bias s^(−a₀) of the start values of (g) tests stays in the law of the near nodes. It enters (S1) only through those s^(0.7) nodes. Fine.

**§4.4 and point 5.** Ranges computed exactly, not to first order, for ε = 0.01 to 0.0001: the kept leaves of stage j−1 and F_j meet in ≥ 1.1ε, those of stage j in ≥ 1.8ε; F_j lies 0.1ε or more above the start of stage j+1; x+y for G_j lies 0.1ε beyond the due places; the best switch gains ≥ 1.1ε (½ε is asked). In point 5 for stage j+1 nothing is revealed too early: F_{j+1} is a fixed set, and no other stage may touch it. Choices s^(1−5a₀) against s^(1−c₄) spoiled: right as a₀ is last.

**The counts from the first stage (new text).** Right: nodes placed since = edges placed since + change in the number of components; and Σκs_i = s_{j+1}−s_{j₀}.

## Are A1 and A2 answered?

| point | answered? |
|---|---|
| A1: Lemma 1 (support, two slopes, tilted i); "y from ½−4ε"; h ≤ ω; (T) with ωs/64; the orthogonality line | yes, all |
| A2 gap 1 (start values of (g)) | yes, by Lemma 4 |
| A2 gap 2 (where kept leaves wait) | yes, by point 5 |
| A2 small points | p and n′: yes; (Q3): gone; low minus high: yes; (Q1) weight: yes |

Change 1 is new. A2 passed "moving the surplus" for its size, which is right for Lemma 3; it is the thin sets O_j, F_j that it can hit.

## What Lemma S hands on, and what it needs

**To the last part.** At a stage s = s_j of order N/100, after changes 1–3: every place below s, that is every length above N−s, is used once, and every number of the stages before j at both ends. Beyond that are used at most Cs^(1−4a₀)/κ numbers and places, all below 4s, in sets fixed by coins at the beginning (up to the exchanged numbers); and at most s^(3/5) short lengths, all ≤ 4s ≤ N/25, which the last part must leave out. The free numbers near s/2 have the smooth edge 1−Σ_{i<j}U(t/s_i), of width about 2εs. They are typical in the sense of §1, and beyond the edge all is free. About s^(1−4a₀) leaves have a parent on a number ≤ 0.6s and no number yet, spread as in point 5. The unplaced nodes come in the given order, with at most C√s edges to placed ones and leaf share ≥ δ/2−o(1). At each end nodes and numbers agree up to O(s^(1−4a₀)/κ+s^(4/5)). **Not handed on:** any parity, (S1)–(S4) of the finish, anything about lengths that are differences across the middle, and a law of constant width. The last part must make these itself, and must place the waiting kept leaves. *The dedicated sets of a last stage would reach to 4s; past N/100 their ranges have to be chosen anew.*

**From the corner.** For *given* typical coin sets (not for a law): (i) all places below s₀ and exactly the numbers of the stages before j₀, a random set, used at both ends; (ii) whatever else it uses lies so far out that at each scale s it is at most s^(1−Ka₀) elements for a large K, or is dedicated to earlier stages; (iii) no open edges between placed nodes except kept leaves; (iv) short lengths ≤ s₀^(3/5) in number and ≤ 4s₀; (v) kept leaves as in point 5, or another way to fill each left-over place of the first stage; (vi) an order of the rest as in change 3, from s₀ on. The number of components of the start does not matter. CORNER §§3–5 is written to give (i)–(vi), with slots for (v). I saw nothing in the interface that does not fit, except 5s₀ for 4s₀; whether CORNER proves it is for its own referee, first of all (vi): SCALES Lemma 2 with a start set that is no path and may be disconnected.

## Not checked

EGJ and AA's quoted Base arguments; SCALES Lemma 2 beyond a reading; the eigenvalue programs; no run of a whole stage. Status is not set here.
