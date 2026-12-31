# Referee A1: the law of one stage (STAGE.md §§1–2), 31 Dec 2026

Read: [the brief](../../../notes/briefs/2026-12-31_stage_referees_A.md), [STAGE.md](../../../src/blurred/STAGE.md), [SCALES.md](../../../src/blurred/SCALES.md) §§1–2, [almost_all_B](../../../notes/proofs/almost_all_B_31dec.md) §4. Own programs in [work_stage_A1](work_stage_A1/). §§3–4 were not judged.

## Verdict

| part | verdict |
|---|---|
| Lemma 1 | **Fails as written** (statement about α, and the proof). Repair in sight, checked numerically, not written |
| Lemma 2 | stands; one small wording fix |
| Lemma 3 | stands, given a repaired Lemma 1; one step needs a line |

## 1. Lemma 1: restricting the law by places does not keep "parents = r × inner"

Proposition 1 of SCALES balances parents and inner nodes only after summing over **all** places. The places [1, 1+κ) alone do not.

* **Support.** A leaf edge at place z has its parent at z(½−h−ξ), so parents reach down to ½−ε−h, below α = ½−ε.
* **Shares.** For x in ((1+κ)(½+ε−h), (1+κ)(½+ε)) the restricted law has inner-edge ends but no parents. For x in (½−ε−h, ½−ε) it has parents but no inner-edge ends. So "∫K_L(x→y)dy = rc(x), r constant" is false for it. Example, ε = 0.005, λ = 0.25: at x = 0.49497 inner density 0, parent density 0.0008; at x = 0.53021 inner 0.0025, parents 0.
* **The proof.** "All sums are right" is therefore false, and so is "exactly right in the outer zones": adding ηQ does not remove the mismatch. The error is **not orthogonal to the modes**: with c the inner share, ∫t·rc − ∫t·(parents) is about λκh(1+κ/2)/2 per end (2.1e-5 at ε = 0.018; program `moment.py`), not 0. Only the prescribed changes have moment 0.
* **Consequence.** "At each place inner edges 1−λ, leaf edges λ" cannot be kept by this construction. The inner and leaf sum conditions are two equations, and need two free slopes.

**Repair.** Take α = ½−ε−h. Set c from the inner ends and put parents = rc. In the two outer zones reset all three sums (inner, parent, leaf). Steer with the two slopes of Lemma 3, so i(z) becomes 1−λ plus a small tilt. Then use Lemma 2 on the core. The mismatch is of relative size about h/ε, small for ε small against λ.
**Checked** (`limit.py`, every number present with weight U; λ = 0.25): at ε = 0.018 and s = 2000, 6000 all core entries stay positive (least J·s 0.48–0.55, against 2.94 before correction); at ε = 0.005, 7.0 against 11.9. No entry negative. With 0.3, 1 or 3 % of numbers and places removed: still positive (0.48–1.24).

**Smaller points.**
* "For x near β, y from ½−4ε": such y are below the core (≥ about ½−0.8ε). The interval from the core's lower end to ½+3ε is still long enough. With the new α, "y from ½+ε" near α should be ½+ε+h.
* h ≤ ω = ε/20 is a real restriction: at λ = 0.25, ε = 0.05 gives h = 0.0067 > ω = 0.0025, and K_L is then 0 on part of the core. ε ≲ 0.018 works. This is covered by "ε small against λ".

**The continuous Lemma 2.** Using it inside Lemma 1 is not circular.

## 2. Lemma 2: stands

Checked line by line: the four-term identity; each s-value at most Cs² times; inequality (1), including the x-dependent number of pairs; all three error terms in the additivity of G₀; the choice of H and the step to G₀(d) ≈ αd; equal slopes for F and G; g as a mean; missing places; the four modes for leaf edges, and the three conditions against (2).

* **Wording fix.** (T) is stated for intervals of length ≥ ωs/8, but "F₁ is constant on each interval of length H/2" uses H/2 ≥ ωs/16. State (T) with ωs/64; Chernoff is the same.
* **Own program** (`modes.py`, ε = 0.05, core numbers only): 3 modes (inner) and 4 (leaf) for s = 800 to 6400 (leaf to 3200), also with places removed and numbers added. The next eigenvalue stays at 3.4e-4 to 6.9e-4 and does not fall with s. At s = 400 there are extra zero modes from elements with no pair: the margin at the top edge of the core is only about 0.1ε−h, so degrees there are thin until s is large. This is consistent with the lemma ("s large").

## 3. Lemma 3: stands, given Lemma 1

* **Steering.** Centring t at each end separately keeps the counts; both coefficients M/m + n/m − 1 are positive; the total of the right sides does not move; the second slope fixes the first equation without undoing the sum. Both ends and all counts hold at once (also in the program, to 1e-16).
* **Single values.** The bound from ‖f‖₂ and degrees ≥ cs is right. It needs every core number and place to have ≥ cs pairs, which holds for large s.
* **One missing line.** After the numbers outside the core are fixed, why is the rest β still orthogonal to the modes? It is: extend a core mode affinely to all numbers; it gives s = 0 on every edge, outer ones too, so ⟨β, f⟩ on the core equals the same sum for the whole residual. Please write this. The program confirms it (the linear system is solvable to 1e-14).
* **Added numbers** in I°s are harmless: they are core numbers, and their pairs come from typicality of the other end.
* Lemma 3 starts from i° = 1−λ. With the repaired Lemma 1 it should start from the tilted i. Nothing else changes.

## 4. The finite-size test, for honesty

With a random N_j (`build.py`, s = 2000 to 8000, ε = 0.018 and 0.05) the construction gives **negative** entries (about −7 to −27, against 3 to 18 at the start). A place there has only some tens of pairs, so the random error is not yet small. This is neither evidence for nor against the statement for large s; the sizes where a random stage becomes positive were not reached.
