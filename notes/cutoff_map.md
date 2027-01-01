# Where "large enough" stops being a number, in Folz's proof (1 Jan 2027 UTC)

**Every step of all three cases gives a number in principle, and no step needs compactness that cannot be replaced by counting. The size as written is set by the middle case: a tower of exponentials whose height is itself huge (my estimate; not computed).** The other two cases cost no tower: long stretches need a constant of ordinary writable size, few non-leaves a constant of about 10^(10^28). So the brief's stop condition did not fire.

Source: F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), commit 7b849d54. One AI reader, paper read (§§2-5, 7-16 closely enough for constants; §6, §8 more lightly; §§17-18 not needed). None of its code run, nothing copied. Every size below is a rough reading of the written argument, **not a computed or checked bound**.

The helm's observation is **confirmed** in the paper (Theorem 1.1, Propositions 1.4-1.6) and in the Lean statements (`Cut/Reduction.lean`): `LongChains` and `FewNonleaves` are stated at every size with constants `∃ A B`, `∃ D`; only `PositiveFractions` has an `n₀`.

| case | what must be large | as written | careful version (guess) |
|---|---|---|---|
| long stretches: edges N ≥ A·(stretches m) | A | no exponential seen; say below 10^1000 | 10^20 to 10^100 |
| few non-leaves: n ≥ D·(non-leaves q) | D | about 10^(10^28) | 10^100 to 10^300 |
| both shares at least η (η = min(1/2A, c/2), c = 1/D) | n₀ | tower, height about 1/ω | one to three exponentials, **only with new arguments** |

Since η is set by the other two constants, **A and D come first and feed n₀**.

**One thing falls out.** Corollary 1.2 (at most c·√N leaves gives an α-labelling, every size) needs only Proposition 1.4: if N > B·m² no edge misses the cut, and m ≤ 2f−3. So its c depends on A and B alone and is free of the tower (the paper says at §1.4 that this construction suffices; its two-line proof goes through N₀ for convenience).

## Table 1. Long stretches (§§2-8)

| choice or "large" | where | depends on | number? |
|---|---|---|---|
| "weight o(1)", "o(H)"; a limit used to minimise errors | Lemma 2.1 | row size b (here 3), δ | yes: finite concentration bound; δ^-1·log(1/δ) rounds, weights grow by about δ^-b; polynomial |
| packet radius K = cM, fixed integer row W | Lemmas 3.1, 4.1 | nothing | yes, c perhaps 10^-8 |
| ε (omissions allowed), by depth and branching of repairs (.96 per step) | Lemma 4.1 | c | yes, polynomial in 1/c |
| γ = 10^-7 | §5.2 | none | given |
| c₀, L "large", Q = 3L², Q₁ | (9), §7.2 | c₀ | yes |
| H = 1000/c*, θ, D₁ | Lemma 6.1 | Q, Lemma 4.1 | yes |
| g > 100/ξ, ν, J | §7 | θ | yes |
| K (Lemma 5.2) > 2MD/δ; δ of Lemma 8.1 | §8 | D = max(D₁, 5, 2/(c*γ)) | yes |
| E, then B* , then A | end of §7 | all above | yes; products and powers only |

## Table 2. Few non-leaves (§§9-12)

| choice or "large" | where | depends on | number? |
|---|---|---|---|
| Λ = 10^4·2^120 | Lemma 9.1 | none | given |
| 100Λq leaves at two parents | Lemma 9.2 | Λ | given |
| counterexample sequence, q = o(N), a subsequence where a weight converges | §9.3 | | yes: a threshold and "one class or the other" do it |
| λ = 10^16, µ = S/λ (so µ ≈ sites·10^-32), donors µ ≥ 64 | §10.1 | none | given |
| L = sites/(15000µ), bounded | §10.3 | λ | yes, about 10^28 |
| J with 1000h/J < µ/100 | §10.4 | h ≤ 200·sites | yes, about 10^40 |
| **"Rounding copies costs a constant": one per type of component of order ≤ L** | §10.4, reversing blocks | L, J | **yes, but exp(10^28): this sets D** |
| B > 100J(C₁+1), W = Bh, r = ⌈W/µ⌉, pile size K ≥ 10^6·r³ | §§10-12 | J | yes, K perhaps 10^250 |
| 64 ≤ µ, i.e. many sites | §12, end | c small forces it (sites ≳ 1/(100Λc)) | yes |

## Table 3. Both shares positive (§§13-16)

Order of choices (§14.1): supplies, then γ, ξ, then the reserve's edit share ρ, then δ, then G₀ ≥ 1/δ, path length L, degree bound Δ*, then opening share α₀, then ω ≈ δ²·α₀, then ε, then component order K₀, then n.

| choice or "large" | where | depends on | number? |
|---|---|---|---|
| **limit s_D of the degree tail, "slowly diverging cutoff"; hubs** | §13.1 | every later tolerance | **yes with work: pigeonhole over about 1/ω scales, each an exponential of the last** |
| "linearly many / o(n)": three alternatives; one supplier or many | §13.1 | later constants | yes, sequential thresholds |
| one rooted tree among components of bounded order | §13.1 | order bound | yes, pigeonhole |
| α₀, α₀n/(3L) paths; G₀, B = 10^4·G₀, L "sufficiently large" | §§13.1-13.3 | η, δ | yes |
| cut components to order K, about 2·degree/ε | §13.2 | ε, degree bound | yes; K₀ = K |
| ρ: repairs per omission (25 per step, ratio .96) | Lemma 4.2 | c | yes; 10^-18 typical to 10^-600 worst case |
| δ, ω, ε | §14.1 | ρ | yes |
| sites ranked by contacts, "a subsequence giving a limit at each rank", unlisted largest o(H) | §15.1 | ν·K₀ ≪ ω | yes with work: a second pigeonhole of the same kind |
| pair load o(1); errors o(H) with rows of size about 3K₀ | §15.2, Lemma 2.1 | K₀, δ | yes; costs about δ^(-c·K₀): **one exponential** |
| "eventually", "all large n" | §16 | | yes |

## What dominates

1. **The middle case, §13.1 with §15.** Components of order K₀ make the selection need a size about (1/δ)^(c·K₀). So "negligible" hubs must be exponentially negligible in K₀, while K₀ must beat the degree below the hubs. The only way the text offers to find such a gap between degrees is to try scales one after another: exp(exp(...)), about 1/ω deep. With ω ≲ δ²α₀ and δ below 10^-18, the height is far above 10^30. §15.1 repeats the pattern for sites with many contacts. *(Doubted by [the next reader](no_gap_in_degrees.md) §2: there the scales can be powers, and no tower arises. Not settled.)*
2. **Few non-leaves, §10.4.** One rounding error per component type.
3. **ρ in Lemma 4.2** is large but only a constant; it matters because it is the bottom of the tower's height.

A careful version of the text as it stands gives **a tower**, not 10^6 or 10^100. 10^100 is not in reach even for the exponent inside one level.

## Wasteful for the proof only

| step | why wasteful | what would help |
|---|---|---|
| degrees split into hubs and the rest with a wide gap between | the gap serves the bookkeeping of which contacts are "many" | handle every parent degree by one placement rule (weights by degree), with no gap: **removes the tower; the best single target** |
| row size = whole component of order K₀ in Lemma 2.1 | whole components are chosen at once | place vertex by vertex or by bounded pieces (rows of bounded size): removes the exponential |
| per-type rounding, §10.4 | types are handled one at a time | balance all components together (section 5): exp(10^28) becomes a power |
| λ = 10^16, Λ = 10^4·2^120, ratios .96 | generous round numbers | plain re-optimising |
| repairs with contraction .96 | worst-case bound used for all steps | count the typical depth |

## Against ours

| statement | what it asks | size | Folz |
|---|---|---|---|
| [`spread_B`](proofs/spread_B.md), Theorem 11 (Proved) | every stretch ≥ 30000·√N; α-labelling | every N | Prop. 1.4 needs only the **average** stretch ≥ A, and gives α when N > B·m²; A, B unstated, and B likely far above ours |
| [`below_root_B`](proofs/below_root_B.md), Theorem 12 (Proved) | bounded degree, stretches ≥ 10^8·Δ²·(ln N)³ and ≥ 10^5·Δ·√((N/m)ln N); α | every N | 1.4 gives graceful, not α, unless N > B·m² |
| [`unequal_B`](proofs/unequal_B.md) §6, Theorem 15 (not yet Proved) | bounded degree, stretches ≥ 10^12·Δ²(ln N)³ + 2·10^15·Δ³ ln N; graceful | every N | 1.4 has a constant in place of (ln N)³; ours is the stronger one only where 10^12·Δ²(ln N)³ < A |
| Wu, quadratic in the non-leaves (as Folz cites; we have not read it) | n at least about q² | | beats D·q until q reaches D/const, which as written is about 10^(10^28) |
| Liu, n ≥ 10^1500·q ([unchecked](papers_read_6_liu.md)) | leaves added to a tree | every size | its constant is far smaller than Folz's as written |
| [Younso route](large_trees_numbers_30dec.md), other Lean proof | four cases | one case a tower from 10^(10^2110930); three with no number read off | Folz is better: a number can be traced in **every** case, and two of three cases need no tower. [The 27 Dec map](large_trees_claim_map_27dec.md)'s gaps do not carry over; this is a different text |

## 5. Own lead (untested): fix §10.4 by balancing vectors

The step needs only this: assign each small component a midpoint z (one of J) so that, through every depth r, the number of demands is near s₀·r/W. The paper spreads each **type** evenly, paying O(1) per type, so the error is the number of types, about exp(10^28). But each component has at most L ≈ 10^28 vertices and touches boundedly many of the O(J) ranges. A signing or ordering bound for vectors in small dimension with bounded entries (Beck and Fiala; Bárány and Grinberg; Steinitz) should give error about J·L ≈ 10^70, independent of the number of types. Then µ need only beat 10^70, sites about 10^103, and **D drops from about 10^(10^28) to about 10^300** (set by K·Λ). What to check: that the types' exact mirror pairing z, 1−z and the closed-neighbour sides can be kept as coordinates of the vector. It is short and self-contained. It would not shrink n₀, but it would shrink the inputs η of the middle case and make the few-non-leaves theorem comparable with Liu's constant.

## Words

| word | plain meaning | example |
|---|---|---|
| stretch (Folz: chain) | bare path between leaves or branch nodes | one leg of a spider |
| site, hub | a node placed early because many pieces hang on it; hub: very many neighbours | the centre of a big star |
| tower of height 3 | 10^(10^10) | |
| α₀, ω, δ, ρ, ε, K₀ | the paper's own letters: opening share, site budget, allowed error, reserve's edit share, cut budget, largest piece | |
