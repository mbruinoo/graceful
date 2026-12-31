# Referee A on EXPONENT_DOWN.md (31 Dec 2026)

**Verdict: the theorem (n^(6/13) up to logarithms) stands, with small repairs. No gap found.** Section 8: (i) stands; (ii) is
wrong as worded for some rootings (repair 1). Read against [below_half_B](../../../notes/proofs/below_half_B_31dec.md). No status set.

## Attacked, and it held (by hand)

| place | what was checked |
|---|---|
| 3 (6), B = small variation + small error | The window term is r·v_m ∫ ds/(τ(s+w)−τ(s)), r·v_m ≤ 1. Its derivative is the difference of the two reciprocals, so it costs the second difference of Δ = τ − t over w². Variation of Δ is Σ\|z−z⁰\|/n_j, which is exactly what (3) bounds. So the variation is ≤ Kd/w. End zones are monotone (windows) or nested (end boxes); solo boxes only start, and \|ν\| ≤ m. The error part is ∫g dN with var g ≤ K/w and \|N\| ≤ one K/N share (needs the ν-mass in both order and signs: it is there). The ρ-part of g_i and the by-parts sum give polylog·λR̂²n. 7/15 is not needed. |
| 3 (2) | Each term of δ_i z⁰_i. Rest boxes: speed ≤ 4θ∫dV/(1−s), no factor R; in the last zone V′ cancels against z⁰ = R/V′, leaving θRL. |
| 3 (3)–(5), (7) | Cauchy–Schwarz; no circle in (4) (rest boxes use z ≥ ½); in (5) g is the same for low and high hubs; θ can be fixed after D\*. |
| classes, common P, Q | Equal pieces give (c); B's box identity holds for any P, Q; at a fixed point the lane rates add to 1. |
| order of constants | L-powers in D\* do not depend on the K in θ, nor on C. C is chosen last. |
| trees with no step after U (star) | No lane, so B's Theorem 2, with its mended case. A tree with a lane has steps after U. |
| section 4 | (a), (b) give N·wR ≤ E/16, N·d ≤ polylog·R̂⁴, N·D\*/n ≤ polylog·R̂³, rest contacts R̂⁴ per lane; all below E. |

## Own programs ([work_down/](work_down/); small parameters, nothing saved)

[`mech.py`](work_down/mech.py), written from section 2: R = 2 to 3.1, 500 to 2,000 pieces per lane, up to two lanes plus lane 0,
θ = 0.08, 0.02, 0.005. Every case run settles; rates add to 1; each step is placed once (to 10⁻⁶); slot and tag laws agree to
4·10⁻¹² of up to 18,315 contacts; |D′| ≤ 1.
[`scale.py`](work_down/scale.py): with lane-0 pieces fixed, D range/n goes 0.0066, 0.0024, 0.0006 (R = 2) and 0.0079, 0.0019, 0.0004 (R = 3)
for N = 500, 2,000, 8,000, about 1/N as (6) says. The distance from the even plan falls with N and θ.
At θ = 0.005 some ℓ_a are negative: θ must beat |ΔD|/|J|, as (7) requires.
**Untested:** the rounding lemma, a real numbering, large R, and the variation lemma of (6) on its own (checked by hand only).

## Small repairs

1. **8 (ii), "μ = b + 2".** Exact search over every rooting: for b = 3, μ = 6 (not 5) when the root is any of the 27 leaves, since the
   root's own child then counts in d ([`floor.py`](work_down/floor.py)). Say "rooted on the path", or "μ ≥ b + 2 for every rooting"
   (which is what the conclusion uses; b = 2, 3 agree). In the proof, "some path node has its whole group untouched" also needs the group not to
   hold the root (if only one group is untouched, |U| ≥ b − 1 and the sum is large enough anyway).
2. **8, "What it says":** "with the cut of (i) in place of the cut by size, only the edges from U to the heavy pieces still need
   the row" is not shown. The row's estimates use pieces of size at most X (R ≤ 1 + X/E₁; X ≤ λn in (6)). Mark it as a lead or drop it.
   The title "To n^(1/3)" reads as if the method reaches it; what is shown is a floor for one way of counting.
3. **2, "B ≥ Σō up to the small terms":** write the term. Off the fixed point the lane rates add to 1 + O(θ + λR̂²), which is
   harmless since (θ + λR̂²)·R̂L² → 0.
