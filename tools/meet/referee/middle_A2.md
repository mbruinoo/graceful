# Referee M2: MIDDLE.md §§3–5, placing and finishing (31 Dec 2026)

Read at commit 0c61524: [`MIDDLE.md`](../../../src/blurred/MIDDLE.md) §§3–5, with what it quotes from [`STAGE.md`](../../../src/blurred/STAGE.md), referee C's ["What Lemma S hands on"](stage_C.md), [`CORNER.md`](../../../src/blurred/CORNER.md), [the finish](../../../notes/proofs/switches_B_31dec.md), [almost every tree](../../../notes/proofs/almost_all_B_31dec.md) §§4–5. Own program: [`check.py`](work_middle_A2/check.py), [output](work_middle_A2/output.txt). Not read or not re-proved: §§1–2 (Lemmas 6–8 are taken as given), the proofs of SW and EGJ, the drift argument of STAGE §4.2.

## Verdict

**Does not stand as written: two statements are false.** Both look repairable with tools already on the page; the repairs below are suggestions and have not been made or refereed. The finish itself (step 6) and the final counts survived.

## Break 1. §3, "made exact by putting at most n^(1−a₀/2) elements aside" is false

`Y₁` takes a share τ₁ of **all** free numbers of the stage (about n of them). `A₁` takes a share τ₁ of the **waiting leaves** only (about λn′, λ = δ/8). `Z` has no loose set. With F free numbers (about as many free lengths), Y_R, A_R, D_R all of the same mean:

> |X| − (m+n_L) = |A_R| + |A₁| − |Y_R| − |Y₁| + (small), mean about **−(1−λ)τ₁F**;
> |Z| − (M+n_L) = |A_R| + |A₁| − |D_R| + (small), mean about **+τ₁λF**.

These are of order n^(1−30c), and c is tiny against a₀, so this is far more than n^(1−a₀/2). Simulation of the coins as written (λ = 1/16, τ₁ = 0.02, F ≈ 10⁶): |X|−(m+n_L) = −18530, |Z|−(M+n_L) = +302 (one sample; mean +1250). It fails for every λ < 1.

`|X|` is **too small**, so putting numbers aside makes it worse. One must put aside about (1−λ)τ₁n main leaves and τ₁n lengths. Consequences:
* Lemma 8's hypothesis |X| = m+n_L, |Z| = M+n_L is not supplied by the page.
* Step 1's "at most 2n^(1−c₄)" is false (n^(1−30c) is much larger than n^(1−c₄)).
* The put-aside **lengths must not be long**. If they are taken evenly, a fixed share exceeds 0.9n*, of order n^(1−30c) of them, and step 2 has only about n^(1−60c) pairs for each length and uses up loose elements of which there are about τ₁n = n^(1−30c). The page gives no argument for that; keep them ≤ 0.9n*.

*Suggested repair:* put aside lengths ≤ 0.9n* and main leaves as above, and count them in step 3, whose bound Cn^(1−30c) then still holds; or add a loose set of lengths and give waiting leaves a larger probability.

## Break 2. §5 step 4 after steps 2–3: q may have no choice left when deg q ≥ 6000

Step 4 has at least ν·τ^(k+1)·n = n^(1−(k+1)c/200) choices (k = deg q). Steps 2–3 may already have used up to Cn^(1−30c) elements of the reserve, and nothing on the page keeps them off q's candidates. For k ≥ 6000 the second number is larger than the first. "Steps 2–4 not in each other's way" does not follow. The theorem claims every Δ.

*Smallest case:* a tree whose only non-leaf of even degree has degree 6000 (Δ ≥ 6000); q is then forced.

*Suggested repair:* choose q's number **before** step 2. The parity is already known then: every node placed in steps 2–3 is a leaf, of weight 1+1 = 2 in Σ(1+deg v)·number. Steps 2–3 then avoid k+1 elements. (Or let τ depend on Δ.)

## The helm's doubt (i): is every node placed by someone? Yes

| node | gets its number |
|---|---|
| path P, slot neighbours, ends of early-number edges | CORNER |
| end, inner and waiting-leaf nodes of earlier stages | STAGE |
| kept leaves of stages before j−1 | STAGE 4.4 |
| kept leaves of stage j−1 still waiting | §5.3 (slot) |
| end nodes of the last stage, including all neighbours of q (leaves too) and all nodes next to a placed node | §4 |
| nodes of pieces, including leaves next to end nodes | §4 |
| main leaves | §5.1, or §5.3 if left over or put aside |
| loose leaves A₁ | §5.2, or §5.3 |
| reserve leaves A_R | SW Theorem 1, or §5.3 |
| q | §5.4 |

| edge | gets its length |
|---|---|
| among nodes placed by CORNER or STAGE | there |
| old node to an end node of the last stage (also to a neighbour of q) | when the end node is placed, any free \|y−g\| |
| end node to end node | the same |
| end node to piece, inside a piece | drawn with ι(\|x−y\|) |
| waiting leaf, kept leaf of stage j−1 | when the leaf is placed |
| q to its neighbours | §5.4, from D_R |

A waiting leaf is never next to q or an end node, so no edge falls between two methods.

**Counts at the end.** Slots = free numbers = free lengths follows by itself once every placed node has a number and every edge between placed nodes a different length (n numbers, n−1 lengths, one unplaced edge for each unplaced leaf). Components and kept leaves do not enter. Stands, given Break 1's repair.

## The helm's doubt (ii): do the STAGE counts survive the reserve? Yes, with one wording point

* Y_R lies in [0.6s_j, N−0.6s_j]; numbers **due** before stage j are at most about 0.51s_j from an end. D_R consists of lengths ≤ n*/2, that is places ≥ about N/2, far beyond 4s. Y₁ takes only numbers of stage j or later.
* Earlier stages do meet Y_R and Y₁ in their dedicated and exchanged numbers. The reserve is **much larger** than the thin sets (τs ≫ ρs = s^(1−a₀)), so "few elements are missing" is not the argument. It is that the reserve comes from independent coins and so removes only a share O(τ) of each thin set. This holds by Chernoff.
* STAGE's "Typical" then holds with relative error O(τ), or with s^(−1/3) if the expected values include the reserve coins. Lemma 3 needs only a small constant. The new sentence in STAGE §5 ("The stages do not see them") should say this.

**The new sentences of STAGE and CORNER (q and neighbours kept back).** They hold. STAGE gains at most Δ² components and open edges, a constant. One line is missing in CORNER: T minus q and its neighbours is a **forest**, and Lemma 5 is stated for a tree. Take a component with at least (δn−Δ)/Δ² leaves; its leaf share is a positive constant.

## The rest of the attack: stands

* **What is random and when.** Y_R, D_R, Y₁ before the placing, A_R and A₁ after. No circle found.
* **(S1), "the same sum as in SW §6".** True. Numbers: Σ_x r′c(x)p_R(x)·w·1[\|x−y\| ∈ D_R] = Σ_x (τg(x)/n*)·w·1[…], concentrated over the D_R coins. Lengths: the same over the Y_R coins. Slots: the reserve coins only. Many leaves on one node enter through V(x) and McDiarmid, with at most Δ leaves at a number. Used-up elements change a sum by at most about n^(−30c)/τ², below n^(−10c).
* **SW Theorem 1, hypotheses.** m equal in the three parts: see counts. At most Δ ≤ P_F leaves at a number. w ≥ 0 depends on values only, between 1/(P_Fn*) and P_F/n*. (S2)–(S4): SW counts values with one representative each, so the probability that value x is present is 1−(1−p_R)^V(x), not V(x)p_R(x); it is at least V p_R/Δ, which costs a constant only. Parity: the identity was checked on 3000 random trees; the shift by q₀ is even. The smaller c is allowed, as SW's proofs use only upper bounds on c.
* **Test (K).** At place s the core x form an interval of width about 1.6εs, a constant share of n; larger places have more. So every length above 0.9n* has its n^(1−60c) pairs.
* **Ranges in step 3.** A number or slot outside N* is within q₀ of it, and has at least n*/4 partners. Lengths ≤ 0.9n* have x and x±ℓ both in N*. Stands.
* **Short lengths** used earlier are negligible.

## Small points

* §3, "and else into the loose set A₁": it is not clear whether "else" means x ∉ N* or "not taken into A_R". Test (K) works either way; say which.
* "(S1) for the main part" needs weights normed by r′c−p₀ main leaves on x, not r′c; with the repair of Break 1, p₀ must include the leaves put aside.
