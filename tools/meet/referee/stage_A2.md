# Referee A2: the stage lemma, §§3–4 of STAGE.md (31 Dec 2026)

Page: [`STAGE.md`](../../../src/blurred/STAGE.md). Own programs: [`work_stage_A2/`](work_stage_A2/).

## Verdict

**Stands with changes: not yet a proof as written.** One real gap (§4.2), one hole in the statement of the state (§3, §4.4), some small points. I see a repair for each; none of the repairs is written or checked.

## Gap 1. The start values of the tests with χ_g are not what §4.2 says

§4.2 says the coin for stage j is thrown only "on those not dedicated to earlier stages" (and §3: "at most one purpose"). Then, given the past,

> mean of Σ_y J·χ_g(y) = Σ_y J·1[g+y not dedicated to an earlier stage] = 1 − θ, not 1.

θ at place z is about 6ρ × (number of earlier stages i with 4s_i ≥ z), so of order ρ/κ = s^(−a₀)/κ. It is not Chernoff noise and it depends on z: at ε = 0.01, ρ = 10^(−3): θ = 0.053, 0.041, 0.024 at z = 1.65s, 2.0s, 2.5s ([`bias.py`](work_stage_A2/bias.py), exact formula; its small Monte Carlo line is too noisy to count). So θ differs between the range of g+y seen by one F test and the range seen by R(g), and the child of a top node has law c/m times 1 ± order θ. This is exactly the bending that §4.2 says dedication prevents.

**Smallest case:** stage 1, the first with an earlier stage.

**Why it matters.** AA §4.6 takes e = the largest deviation over all core tests, the (g) versions included, and hands it to every inner node. So the conclusion "all tests within s^(−γ/2)" does not follow; only about s^(−a₀) does. Then (S1) is 1 ± s^(−a₀)/κ, the matching is only guaranteed to leave ≤ about s^(1−a₀) over, and §4.4 has only about s^(1−5a₀) choices (kept leaves s^(1−4a₀)). The repair step fails. Taking ρ smaller does not help: leftovers and choices both scale with ρ. Letting the coins of different stages overlap does not obviously help either: places already *used* (the O2/F2 placements of kept leaves, about s^(1−4a₀)) still bias the mean, against a margin of s^(1−5a₀).

**Repair in sight: yes, I think.** (a) Cheapest: the bias sits only near end nodes. The walk low → high → low on the core should forget it geometrically (a Doeblin step from J ≥ μ/s on the core). Then a node k steps from an end node is off by λ^k θ, the sum over a piece of L nodes is at most θL^(1−c′) with c′ > 0 not depending on a₀, and a₀ is chosen after. This needs a strengthened AA §4.6 and separate ideal values for the (g) tests. (b) Or throw the stage's coin with probability ρ/(1−θ(z)); but then one must show that the earlier dedicated sets are equidistributed against a law whose correction term depends on the history. I would try (a).

## Gap 2. The state does not say where the waiting kept leaves' parents are

The "state at the start of stage j" records only that the kept leaves of stage j−1 have no numbers. Lemma S is stated for any such state. A left-over place z in [s, (1+3ε)s) needs a parent x ≤ z − (½+4ε)s < (½−ε)s, which only stage j−1 kept leaves have. If all their parents were on numbers ≥ s/2 (allowed by the state), that place cannot be filled.

**Repair: easy.** Put into the state: for every z ≤ s_{j+1} and both ends, at least cs^(1−4a₀) kept leaves of stage j−1 have a parent x with z−x in the window *and due later than j*. Make this the follower test in stage j−1: Σ V*(x)·1[z−x due later than j]. It involves only sets fixed at the start (a product of two typicalities). The F1 coin at stage j then gives the choices by Chernoff. The test as written, with 1[z−x ∈ (F1)], cannot be "made in stage j−1", since F1 is not yet revealed.

## The helm's two doubts

* **(i) Is N_j still typical given the past?** Yes. N_j is fixed by coins thrown before anything is placed; typicality is checked once; the past only removes or moves O(s^(1−a₀)) elements, which Lemma 3 allows. Nothing piles up there. What the past *does* bend is which elements are still eligible for dedication: that is gap 1.
* **(ii) Were the kept leaves of stage j−1 tested for stage j's places?** Claimed in one line in (Q1), and it can be done, but it is missing from the state and needs the "due later" factor: gap 2.

## Checked, no fault found

* §3 counts: n′−p edges; the count from the beginning, so surplus does not add up over stages; Σ over stages of the numbers due matches the places; moving the surplus to stage j+1.
* §4.1: ρ^(Δ+1)s choices against s^(1/2+2γ) spoiled; several placed neighbours; end nodes among themselves; short lengths stay away from places in use.
* §4.2 apart from gap 1: A, B ≥ μ/2; a piece with two end nodes (opposite end from each g, (g,g′) versions); at most Cs^(1/2+γ) O1 elements used, so χ losing elements without a compensating drift is harmless; revealing stage j's sets at stage j.
* §4.3: weights within a constant factor, thinning, codegrees, size condition for the (Q2) weights.
* §4.4: the two ranges; F2; switches (every left-over value below ½+4.5ε has a switch with gain ≥ ε/2, for ε = 0.01, 0.003, 0.001, [`switch.py`](work_stage_A2/switch.py), a grid check of ranges only); at most 11; each uses a new matched triple and the new edge is not in the matching, so none is undone; counts of slots, numbers, places balance; the old kept leaves all get placed (s^(1−2a₀) choices).
* §4.5: rows agree, except the small point below.

## Small points

1. §3: p depends on n′, so "take n′ with n′−p = |Z|" needs a word; moving single leaves between waiting and kept adjusts by one.
2. §4.5 row "low minus high O(s^(4/5))" is for nodes by parcel coins; the surplus at each end also holds the numbers used in advance, O(s^(1−a₀)). Harmless.
3. §4.3 mentions (Q3); it is nowhere defined.
4. The table row for (Q1) should say the test's weight function (see gap 2).

## Not checked

Lemma 3 and the modes (A1's part), SCALES Lemma 2, the insides of AA §§4.5–4.7 and EGJ. No simulation of a whole stage.
