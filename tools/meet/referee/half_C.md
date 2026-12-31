# Referee C on "every tree, error of smaller order than √n" (README 48), 31 Dec 2026

**Verdict: the proof of Theorem 1 stands.** Page read: [`below_half_B_31dec.md`](../../../notes/proofs/below_half_B_31dec.md), line by line, by hand. No gap in the argument for Theorem 1.
**One hole, in a degenerate case of Theorem 2, mended in one line** (item 1). Theorem 1 uses Theorem 2, so the line has to go in: as printed, the page does not cover the star.
The verdict was formed, and this part written and pushed, before opening `BELOW_HALF.md`, `half_A.md`, `check.py` or their outputs. The page itself quotes A's four repairs in its section 10; I saw those.

## 1. The first place that breaks: a star (section 4)

"All light branches get solo boxes … those at U from time |U|." If every component left by U has fewer than h nodes, there are **no steps after U**. The boxes are then empty, Z_J = 0, and Lemma 2 does not apply.
*Smallest shape:* a star; U = {centre}, N = 0. Theorem 1 meets it: N ≤ n^(1/2−a) sends the star to Theorem 2.
*Mend:* start the boxes of U's branches at the **last step of U**, time |U|−1, and plan U's hubs there. That step has g = 1 like any other; hubs of U are then planned at |U|−1, the slots move by less than |U|, and the count in Theorem 2 is unchanged.
My program uses this mend: the star on 2,501 nodes gets error 0. In the runs on all small trees the case also occurs for many trees that are not stars, when X is small.
Section 7 is not touched: there the row always gives steps after U.

## 2. Smaller things, none of which changes a bound

1. *The component that holds the root, if it has fewer than h nodes* (sections 4, 5): it has no contact edge, so it is a branch with no hub. Give it to any node of U as a branch whose contact edge does not exist: cost 1. The page says it "has none" and stops there.
2. *Lemma 3's wording:* "largest coordinate at most 1" must mean largest in absolute value; the proof uses that, and the use in section 5 has it (entries in [0,1] minus their mean).
3. *(U)* bounds ∫g dN₁ − ½M_ℓ∫g by KωnB with B the variation of g. Integration by parts also leaves the end term g(1)·Kωn. In all four uses |g| is at most of the size of the bound given for B, so nothing changes; say "variation and size".
4. *Contacts of hubs in the last X steps:* the page gives up their rest-contacts only. That is right, but the counts (iii), (iv) of Lemma 5 must then be taken over the contacts that are kept.
5. *Section 8, (6), rich steps:* there only the bound "rate at most σ" is needed and g ≤ 1+ρ̄; fine as it stands.

## 3. What was attacked, and why it holds

| place | attack | outcome |
|---|---|---|
| Lemma 1 | contact placed before its hub (second hub of a pair box) | such edges are not in G; they are counted by equal laws. Holds |
| Lemma 2, last claim | terms with z* far from z | the tangent bound is exact, slack ≥ 0; tested |
| Section 2 | either order of the hubs, uneven P and Q, low–low edges | both sides are κ dy on J; the off-by-one is a shift of 1 |
| Lemma 5 | can the held rows use up all freedom? | branch rows ≤ f/2, dyadic rows < f/2, so a free direction always exists |
| Section 5 | order of constants; one piece with nearly all contacts | rich pieces number ≤ ω⁻¹log n + 1 whatever the contacts do; the row keeps ≥ N/2 pieces; tightest slack 4a (156a < 1/2), enough for the logarithm |
| (2) | hubs with many contacts but little mass, and the reverse | steps, contacts and mass are ordered separately; a shift of Kω in share costs KωM_ℓ + KX(1+r) ≤ Kωn |
| Lemma 6 | r large with w small | needs rw ≤ 1/8 only; power −3 |
| Set of (ρ, ℓ), Brouwer | is each of (3)–(9) true at *every* point of the set, not just at fixed points? | yes; Σz = n and p, q ≥ 0 are used at the fixed point only |
| (6) | circular use of z ≤ 1000R | no: only (5), z ≥ ½ and the mass count are used before the contradiction; −24 against −30 |
| (7) | is it the same g for low and high hubs? | yes, after hubs are moved to their shares; needs the pairing to be symmetric, which it is |
| (8), (9) | K₀ depending on itself through (7), (8) | no: those constants come from the 1000 in (6), not from θ |
| (10) and section 9 | edges from U to the row; one huge star at U | even to K·N·n^(−3a) = K·n^(1/2−a); this, ηX and \|U\| are the three terms that fix the exponent |

*Order of constants:* 1000 in (6) → constants of (7), (8) → K₃ → K₀ → K₁, K₂ → n large. No circle. Each comparison of powers was redone in exact fractions: [`powers.py`](half_C/powers.py), [output](half_C/powers.out). Every comparison that must beat a constant or a logarithm has room; those with slack 0 are the ones that define the exponent.

## 4. Own program, from the page alone

[`half_c.py`](half_C/half_c.py) builds the whole plan (cut, rich pieces, local branches, Lemmas 3 and 4 as algorithms, the row of section 6, Lemma 2 by Newton, the fixed point by iteration), rounds it, numbers the tree and compares each step with the page, measured quantities in place of the constants.
Rounding is a simple one, **not Lemma 5**. The theorem's own bound says nothing at these sizes: n^(1/320) is about 1.03 at the largest, and K and Lemma 5's constants exceed n.

| what | result |
|---|---|
| Theorem 2's construction on **every tree with 3 to 16 nodes** (32,506 trees), four choices of (X, h) each ([`run1.py`](half_C/run1.py), [output](half_C/small.out)) | always a numbering; Σz = n; p, q ≥ 0; slot and tag laws agree within 10⁻⁸; error at most 5; no step after U in 552 of 130,024 runs (item 1, mended) |
| 23 awkward and random trees, 2,026 to 4,807 nodes ([`run2.py`](half_C/run2.py), [output 1](half_C/big0.out), [2](half_C/big1.out)) | 22 have a plan; slot and tag laws agree within 7·10⁻⁸; error 0 to 38, at most 0.63√n; in each the error is at most 1 + given up + open + uneven, and the contacts' share at most what the Consequence in section 3 gives with the measured rounding |
| the one without a plan: 80 pieces, all hubs of a piece in one colour ([`scale.py`](half_C/scale.py), [output](half_C/scale.out)) | too few pieces for that w. With w = 1/10 the family (5-node spines) has no plan at 80 pieces and one at 160, 320, 480; largest \|ΔD\|/Z falls from 1 to 0.03. This is (9) needing ω small against w; it is not a counterexample |
| the same family, w held fixed | error grows in proportion to N (26, 49, 75), and the term that grows is the edges from U to the row, 0.14·N pieces off even. That is (10)'s KwR·N; the page beats it by letting w shrink with n |
| controls ([`control.py`](half_C/control.py), [output](half_C/control.out)) | hubs counted at the wrong end: laws differ by 5 to 6 contacts instead of 10⁻¹⁰. No order and no signs: one tree loses its plan, the other goes from error 36 to 53 |
| Lemma 2 on 300 random box systems; Lemmas 3, 4 on 20 random families each | inequality never violated; partial sums ≤ 1.44 (bound 3), ≤ 4.52 (bound 10) |

A first version of my rounding always put a hub's largest branch in the same place and gave errors to 2.3√n. That was my rounding, not the plan; the present one balances sizes.

**Not tested:** Lemma 5 as an algorithm; (6), (7) at sizes where they bite. **Machine-only steps:** none.

## 5. After opening the other pages (added after the push of the above)

* The star hole is **also in the first writer's page** ([`BELOW_HALF.md`](../../../src/blurred/BELOW_HALF.md), section 4, "for U: from time |U|"), and [referee A](half_A.md) and reader B do not mention it. It is mended the same way there.
* *Wording for section 4 of the clean page:* "those at U from time |U|−1, the start of the last step of U (so that there is a step even when no component has h nodes, as in a star); the hubs of U are planned there." If U is empty and n ≥ h, the whole tree is one component with at least h nodes, so there is always a step.
* A's four repairs: agreed. The clean page has 1, 3 and 4. On 2, I side with reader B: Kω/w is enough, because at the comparison point the time of KωS steps is at most Kωn and the model's boxes last at least ½wn.
* A's runs that did not settle (N = 60 with 12-node spines) look like what `scale.py` shows: at fixed w and θ too few pieces leave no plan, and more pieces bring one. I did not rerun A's trees.
* I changed neither proof page. Status is not set here.
