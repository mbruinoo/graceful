# Fresh reading of Theorem V, a vanishing share of leaves (31 Dec 2026)

[Brief](../briefs/2026-12-31_vanishing_fresh.md) · page read: [`vanishing_B.md`](vanishing_B.md) · for the quoted theorem also [`switches_B_31dec.md`](switches_B_31dec.md) · small program [`check_vanishing_fresh/small.py`](check_vanishing_fresh/small.py) · no status word is set here.

## Verdict

**Stands, with the words below.** I read all of §§0–13 line by line and found no step that fails. The new rule of pairs (§5.2) does what it is asked to do: the two fronts stay within an absolute constant of each other at every time, and Lemma 6(d) follows with A/T. **No argument changes;** the corrections W1–W6 are to wording or to a stated bound whose proof is already on the page.

What it rests on: Theorem SW (its page read for the statement and for how its proof uses c, not refereed again), Theorem EGJ (statement compared with the source of the arXiv version; proof not checked), Steinitz, McDiarmid, Chernoff, Azuma.

## Words to put in

* **W1, Lemma 2 (lower bound for leaves).** The lemma gives c ≤ (1−μ)U and |ψ−1| ≤ ε. Lemma 10 needs c/(ψU) ≤ 1−μ. This does not follow from the statement, since the power μ may be smaller than ε. *The proof gives it:* the leaves' share is ψU−c = l\*+½ηQ−τ₁U\*(t−t̄) exactly, with the last term ≤ Aε, so it is ≥ ½η−Aε ≥ η/4 on the outer zones and ≥ λ/A times U on the core, both far above ε. *(Corrected on 31 Dec: my first wording had "up to A(η+ε)", which would not give the bound on the outer zones.)* Add to the statement: **ψU−c ≥ μU on I.** In Lemma 3(b) the same is clear, as τ is below every power.
* **W2, §8 (weights in "typical").** 7.1(α), (β), and point 5 of the state for j = 0, use "typical" for sums over the *stock slots*. Their indicator is not of variation ≤ C. Only an upper bound is needed, and variation is used only to turn sums into integrals. Say it directly: S is fixed before the coins, and for each place z the number of x ∈ S with z−x ∈ 𝒴 is at most (A/g)\|S\|+\|S\|^(2/3), by Chernoff. This is far below KT/(1000g), as g ≥ K_\*. It counts all of S, so it does not matter that the unused slots depend on the coins.
* **W3, §8 and 12.5 ("at most 90 conditions").** The choice of q asks for k_q+1 conditions at once, and k_q can be as large as Δ. Write **90+2Δ**. The number stays absolute, and nothing else moves.
* **W4, §8 ("all integer shifts").** Write "all integer shifts of size at most s^A" (in the last stage, at most 2n). The sum over failures needs a bounded number of shifts, and no larger ones are used.
* **W5, 5.2 (border at path k₀).** The place jumped *between* the last node of path k₀−1 and the first node of path k₀ is meant to stay open: 5.3 puts it into 𝓗₁. "Come before the first node of path k₀" can be read the other way. Also, a block ends with fewer than C₄+2 far nodes of rows 2–6, plus those of row 1, of which there are at most H(C₂g) ≤ C₃C₂. So in "l−h ≤ 1+A+C₄(…)" write C₄+2, one more for the two roundings, and the row 1 term. All are absolute.
* **W6, 12.7 (smaller c in Theorem SW).** The remark is right; I went through the SW proof for it. There c enters through 12c < κ, 4c < κ, (1−c)/900 > 0.0011, powers P^k with k absolute on the harmful side, and P → ∞. All get easier, or stay true, for a smaller fixed c. It would be cleaner to state Theorem 1 of that page for every fixed 0 < c ≤ 10^(−6).

## The places the brief asks about first

**5.2, is there always a good block?** Yes.
* *First condition.* After the zone is taken out, the room for x is at least z/15 by program (the page uses z/20), in at most two intervals. Losing 4g for the moving borders and two part blocks per interval leaves at least z/(20C₀g)−5 blocks, which is ≥ z/(40C₀g) from z = C₂g = 240C₀g on.
* *Second condition.* A used slot is met by at most 2 blocks and a far node by one, so at most 3C₃z/g counts in all. With C₄ = 240C₀C₃ at most z/(80C₀g) blocks are bad: exactly half of the lower bound.

**Does the second of a pair find its slot at the other end?** Yes.
* The next jump comes at most g+1 places later, so z″ ≤ z+2g, and the block was tested for every such z″ in the same row.
* If the row ends first, there is no second; this leaves at most one single far node per row, five in all.
* Near a zone: every x tested is outside (0.04T, 0.05T], where R₀ lies, and below 0.42T, so also outside R.
* Slots: at least 61 whole paths give 61·K/2 greedy slots at both ends together. The ends differ by at most 6K. So each end has more than 8K = C₀K/4, against fewer than 2(C₄+2) spoiled.

**The joint induction.** There is no circle. H(z) at a time uses the fronts only at earlier times, and only through 2y−A−1 ≥ 1.19z′, which g ≥ K_\* pays for. C₃ comes from the recursion alone (by program about 24). Then come C₄ and the bound A for the fronts, then K_\*, then σ₀.

**5.3.** (i), (ii), (iii) are right.
* (i) uses that far nodes ≤ 0.04T are all made at places ≤ 0.06T, while R₀ starts at place 0.082T.
* (ii) holds because no far node is passed between k₀ and k₁, and because a new piece makes no shift: it leaves one place unused, but the count of places goes on.
* (iii) holds because all far nodes are made before k₀.

**Lemma 6(c), (d).**
* (c): the direct comparison of two stages is right, and E enters once. The factor (½)(1+κ)φ is below 0.6 from 20T on; below that there are finitely many steps down to 0.005T, where ρ = 0.
* (d): the first two parts differ by at most A elements of 𝓗 over \|R₀\| ≥ T/A. The third is partial summation with item 3 of Lemma 5. The drop of ρ̄ to 0 at s₁ is inside "sup+variation".

**Lemma 7.** Adding the failure chances over all values q′ is legitimate: for fixed q′ and fixed rotations in R, the set 𝓗₁ is fixed while *all* rotations in R₀ vary. All six kinds of sums have the stated means. The loss T^(1−1/1800) from EGJ (D is about T^(1/2)) is below T^(1−1/2000).

## Section by section (all line by line)

| section | verdict | what I redid |
|---|---|---|
| 1 | stands | order of the constants, step by step; no arrow goes back. EGJ as printed: ε = δ/(50r²) = 1/900, exp(Δ^(ε²)), weights ≥ max·Δ^(1+δ), maximum degree only |
| 3.1, Lemma 1 | stands | G(h), h ≤ 8ε²/λ |
| Lemma 2 | with W1 | the two equations with ψ again: leaves do not feel e, parents feel re; signs also in exact fractions; zones, bumps, modes |
| Lemma 3 | stands | constant width in the middle; ∫E = 0; block core; (b): β₀, and that only counts are modes |
| 4 | stands | count of nodes and distances; g+1 is a power of 2, so g is odd |
| 5 | with W5 | above; table of ranges; item 4 by nodes minus edges |
| 6 | stands | above; (b), (e) |
| 7 | with W2 | recursion of Lemma 8; at most two edges from X₀ to W; (O) |
| 8 | with W2–W4 | equal means; McDiarmid at scale s |
| 9.1 | stands | the four-term identity, with exactly the elements asked for in (T); G₀ nearly linear; slopes in the last stage; Stability |
| 9.2, Lemma 10 | stands (uses W1) | ideal kernels with places missing: P(y)P(z) = (1−ρ̄)²ψU leaves ∫K/(ψU); slope equation; last stage: v = β₀c/(fX)−p |
| 10.1–10.3 | stands | cancelling to first order for ι and V; two-step bound with c(x′)ι(x′)/m; no power of σ in the contraction |
| 10.4, Lemma 12 | stands | the (g′) tests start at 1±C(n^(−1/4)+Θ₀/n), since the ideal law is fixed before the coins; the case where parent and child both have a factor χ |
| 10.5–10.6 | stands | sum of ω_p; the logarithm in the exponent gives a power; all exponents |
| 11 | stands | 11.1: the count from the first stage on, the mean of 𝒵 in a stage against 𝒴 with that label, each end by Lemma 6(d); ranges (Q1), (Q2); repairs νs^(1−a) against s^(1−8a) |
| 12 | with W3, W6 | counts (12.1); a_R and θ; Σv = n_L; parity (12.3); left-overs 30c_F against c_F/100; each hypothesis of SW with its table |
| 13 | stands | every node, number and length placed once |

**EGJ at its three uses** (Lemma 7, 11.4, 12.4): two elements lie together in at most 1, 2Δ and 4Δ triples, below D^(1/2). The numbers of edges and of weight functions are powers of T, s, n. The functions ω_y in 11.4 meet νs² ≥ Cs^a·(Cs)^(3/2), as a < ½. No regularity is required by the printed theorem.

## Program

[`small.py`](check_vanishing_fresh/small.py) (about half a minute, no code shared with the page's own checks). *Expected before the run:* all holds, coincidences a constant over N. So it came out.
* C₃ ≤ 24; at least 2.6 times as many blocks meet the first condition as the page claims, at 200,001 places z.
* The equations (3.2) with τ₁, τ₂, in exact fractions.
* (S3), (S4): the share of parameters where a slot and a number have the same value falls like a constant over N (sampled elements and lists of 8, N = 400, 800, 1600). So no such coincidence is an identity beyond the one the page leaves out (a₁ = y); at most 1 value t is lost for a pair.
* Ranges of 11.3: least lengths 1.8, 1.7 and 0.5; the page asks 1, 1 and 0.2.

The proof does not rest on these.

## What was not checked

The proofs of the quoted theorems; the rest of the history in §15 of the page (I read §§14–16 but did not compare them with version 2); the page's own programs (not rerun, as the brief says).
