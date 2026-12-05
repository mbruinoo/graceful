<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Unequal hubs and hubs that carry hubs: report

## What was found

1. **Two-size bananas (argument written, not refereed).** The trees B(M_1..M_J) are built by putting nested blocks of new leaves on top of the §20 placements. Each block is centred on J. This gives a centre-0 growth placement in two cases:
   - J odd and exactly one hub size occurs an odd number of times. The minimum size must be at least 2 when J ≡ 3 (mod 4) and J ≥ 7.
   - J ≡ 0 (mod 4) or J = 6, and every hub size occurs an even number of times.

   For odd J this covers every vector with at most two distinct sizes, so "almost equal" ({M, M+1}, any number k of bigger hubs) and "two sizes" are fully covered. This is the brief's "deal mod the number of hubs still alive", with the mids kept on top. It works because, with the mids on top, the dealing offset stays at J, so every row has to be centred on J: hubs die in mirror pairs J ± a, and hub J can die alone.
2. **Why the other version of the idea fails (argument written).** If each mid is dropped in as soon as its hub is full, the offset falls to the number of hubs still alive. Full rows then force the hub labels to be 1, 3, …, 2J−1, and a parity count shows that no seam can then have more than 2 hubs alive.
3. **Every hub-size vector checked has a placement once J ≥ 3 (Observation).** J = 2 does not: 71 of the 136 pairs with sizes up to 16 have no centre-0 growth placement.
4. **Part (b), (J,B,M) with B ≥ 2:**
   - Two impossibility results (arguments written): the fully layered top cannot exist, and neither can §20's "cells 1..2K" low region (K = JB).
   - "JB hubs deal mod JB" does work above a seam. For the 10 pairs (J,B) listed in §4, one base placement at M = 2 plus a direct search at M = 1 gives every M ≥ 1. These certificates have been checked by computer to q = 60 added rows (the lemma covers every q). There is no general formula yet.

None of this is in the repo, and none of it has been checked against the literature. The banana trees themselves are graceful by Sethuraman–Jesintha, as §20 records.

## 1. Which vectors have a centre-0 growth placement (exhaustive search with CP-SAT, `sweep.py`)

| J | sizes tested | vectors with no placement |
|---|---|---|
| 2 | M_i ≤ 16 | 71 of 136, listed in `sweep2.txt`. Smallest: (1,1), (3,1), (2,2). Every (even, even) pair fails up to 16 (Observation). |
| 3 | M_i ≤ 12 (364 multisets) | none |
| 4 | ≤ 7 (210) | none |
| 5 | ≤ 6 (252) | none |
| 6 | ≤ 5 (210) | none |
| 7 | ≤ 4 (120) | none |

So: Observation, every B(M_1..M_J) with J ≥ 3 has a centre-0 growth placement in these ranges.

**Layered placements are a different matter** (mids on the top J labels, mid–hub lengths the next J lengths; growth is then automatic). For J = 3 with sizes ≤ 7 they fail for 34 vectors (`layered.py`).

**Proposition A0 (argument written).** A layered placement needs
- Σ_h M_h·(h − J) = 2D − J(J−1)/2, where D ≥ 0 is the total length of leaves placed below their hub;
- hence Σ_h M_h·h ≡ J·S + J(J−1)/2 (mod 2), with S = ΣM_h.

The derivation is the one in Prop 20.2, with M_h in place of M. Unequal sizes therefore escape the J ≡ 0,1 (mod 4) barrier. For example, B(2,1,1) is layered with J = 3, giving the stems (mid, hub, leaves) (9,4,[5,7]), (10,3,[1]), (8,2,[6]).

## 2. The tool: seams and block insertion

**Definition.** In a centre-0 growth placement of a banana, a *seam* is a pair (p, τ) such that every hub is ≤ p, and an edge has its upper end > p exactly when its length is > τ. Its *offset* is c = p − τ.

**Lemma U0 (argument written).** At a seam, c = J − q, where q is the number of mids ≤ p.
*Proof.* Every edge meets the centre or a hub. With all hubs ≤ p, the graph on the labels [0,p] is a forest with 1 + (J − q) components: the centre's component, which picks up the q low mids and their hubs, and one component for each other hub. So τ = (p + 1) − (1 + J − q). ∎
This was checked on 429 seams.

**Lemma U1 (block insertion, argument written).** Let (p, τ) be a seam with offset c. Let b_1..b_k be hubs (repeats allowed) whose mids are > p, and let σ, π be bijections [1,k] → [1,k] with π(i) − σ(i) = b_i − c. Shift every label > p up by k, and add a leaf of b_i at label p + π(i).

The result is again a centre-0 growth placement. Moreover, (p, τ) and (p + k, τ + k) are seams of it, and every other seam survives (shifted by k if it lay above p).

*Proof.*
- **Lengths.** All hubs are ≤ p, so every edge has its lower end ≤ p. An edge with upper end ≤ p keeps its length, which is ≤ τ. An edge with upper end > p gains exactly k, landing in (τ + k, m + k]. The new leaves get lengths p + π(i) − b_i = τ + σ(i), which fill (τ, τ + k].
- **Growth.** The map ℓ ↦ ℓ (for ℓ ≤ τ), ℓ ↦ ℓ + k (for ℓ > τ) is strictly increasing, so every path that decreased still decreases. A new leaf has length ≤ τ + k, while its hub's mid–hub edge crossed p and is now > τ + k. Then apply Theorem 7.
- **Seams.** Each case is checked the same way, using τ' ≤ τ for any seam p' < p. ∎

**Lemma U2 (argument written).** The §20 bases have the seam (2J, J), of offset J:
- Theorems 20.6 and 20.7: [1,2J] is exactly the hubs plus the first leaves, with lengths 1..J. Dealt leaves and mids are all > 2J.
- Theorem 20.3, J = 3: seam (5, 2). Its only edges inside [0,5] are the leaves 1 and 5, with lengths 2 and 1.
- Theorem 20.3, J = 6: seam (10, 4). The leaves 1, 2, 6, 10 have lengths 4, 1, 3, 2.

This was confirmed by computer for J ≤ 79 and M ≤ 7. Theorem 20.3's J = 7 formula has no seam; Family 3 is used for J = 7 instead, which needs M ≥ 2.

**Lemma U3 (explicit blocks, argument written).** Each entry gives a shift t, then its length offset σ and label offset π.
- Full interval [−r, r]:
  - t ≥ 0: σ = t + 1, π = 2t + 1;
  - t < 0: σ = t + 2r + 2, π = 2t + 2r + 2.
- Punctured interval [−r, r] ∖ {0}:
  - t > 0: σ = t, π = 2t;
  - t < 0: σ = t + 2r + 1, π = 2t + 2r + 1.

Both were checked for r < 400.

## 3. Theorem A (nested centred rows; argument written, not refereed)

**Statement.** Let the distinct hub sizes be v_1 > … > v_r, with multiplicities n_j, and put N_j = n_1 + … + n_j.

**Hub shifts.** The base's hubs, shifted by J, are:
- the full interval [−(J−1)/2, (J−1)/2] for J ≡ 1 (mod 4), J ≡ 3 (mod 4) with J ≥ 7 (Family 3), and J = 3;
- the punctured interval [−J/2, J/2] ∖ {0} for J ≡ 0 (mod 4) and J = 6.

**Construction.** Use nested sets U_1 ⊂ … ⊂ U_r (all hubs), where U_j is:
- the punctured interval of radius N_j/2 when N_j is even;
- the full interval of radius (N_j − 1)/2 when N_j is odd.

The nesting holds exactly when the even N_j all come before the odd ones. That is the same as: at most one n_j is odd when J is odd, and all n_j are even when J is even. A hub whose shift lies in U_j ∖ U_{j−1} gets size v_j.

Start from §20's S(J,2,v_r). For each j < r, insert v_j − v_{j+1} copies of block U_j at the seam (2J, J), using Lemma U1 and Lemma U3. Hub sizes then telescope to v_j.

**Range.** The minimum size must be ≥ 1, except ≥ 2 when J ≡ 3 (mod 4) and J ≥ 7. J ≡ 2 (mod 4) with J ≥ 10 is not covered.

**Checked against the definition** (`theorem_a.py`):
- all 878 eligible multisets over J ∈ {3, 4, 5, 6, 7, 8, 9, 11, 12, 13} with sizes up to 9 / 8 / 7 / 6 / 6 / 5 / 4 / 3 / 3 / 3;
- 1840 random eligible vectors for J ≤ 61 with sizes ≤ 40.

**How much of the multiplicity patterns it reaches** (`chains.py`; any realizable set blocks allowed, ordered compositions of J):

| J | patterns reached |
|---|---|
| 3 | 3/4 |
| 5 | 8/16 |
| 7 | 21/64 |
| 9 | 56/256 |
| 11 | 154/1024 |
| 4 | 2/8 |
| 8 | 9/128 |
| 12 | 60/2048 |
| 10 | 41/512 |

Using non-interval blocks adds a few more patterns, for example (3,3,3) at J = 9 and (5,3) at J = 8. B(3,2,1) at J = 3 (three distinct sizes) has a placement by search but no rule.

## 4. Dead ends (kept)

- **Mids dropped as soon as their hub is full (Proposition N2, argument written).** If full rows of the a hubs still alive sit at seams with the dead mids below, Lemma U0 makes the offset a. Then Σ(alive hubs) = a², which forces hub labels 1, 3, …, 2J−1. Parity then fails: at a seam, the odd lengths come from even-labelled leaves and from one edge of each low mid. That gives ⌊p/2⌋ + q_odd-mids = ⌈(p − J + q)/2⌉, so q ≥ J − 2. A seam therefore exists only when at most 2 hubs are alive. A solver run agrees: no seam with hubs {1,3,5} at offset 3, nor with {1,3,5,7} at offsets 3 or 2, for small sizes.
- **Pumping each hub on its own by a solid run.** No J = 3 base with sizes ≤ 4 lets even two hubs be pumped simultaneously (`psat.py`). Lemma U0 explains part of this: a run of hub h needs a seam of offset h.
- **Bases with seams at two offsets (J = 3, offsets 3 and 2).** 174 bases were found (`bases3.json`). Taking the cones of rotation blocks from these, plus Theorem 20.3, still leaves 363 of the 4960 vectors with sizes ≤ 30 uncovered (`cover.py`). So there is no complete J = 3 theorem; my hand cone argument was wrong at first, because the dying hub is not alive at offset 2.

## 5. Part (b): (J,B,M), centre, J mids, B hubs per mid, M leaves per hub (K = JB)

**Direct search.** A centre-0 growth placement exists for every case tried, all M = 1..3: (2,2), (3,2), (2,3), (3,3), (4,2) (`bsym.py`, `tsat.py`). Placements with the mids forced onto the top J labels also exist for small cases (`bsym_top.py`).

**Prop B1 (argument written): no layered placement when B ≥ 2.** Layered here means mids on the top J labels and mid–hub lengths = the next K lengths.
- The mid grouping forces ΣH = K(K+J)/2.
- The D identity then gives 2D = (K/2)·[(J − 1) − MJ(B − 1)] < 0, which is impossible.

**Prop B2 (argument written): §20's cells 1..2K do not work when B ≥ 2.** Suppose labels 1..2K are the hubs plus K leaves with lengths 1..K. Comparing label and length sums above 2K gives B·Σmids = (r+1)K² + K(3K+1)/2, where r = M − 1. That exceeds the largest possible sum of the J mids unless K ≤ J. Growth is not used. So the top must bend, and so must the bottom.

**Rows mod JB work (certificates).** Lemma U1 applies unchanged to these trees. Given a base at M_0 = 2 with an offset-K seam, all hubs ≤ p < all mids, and H − K realizable (found by `bsym_seam.py`, stored in `jbm_bases.jsonl`), it gives every M ≥ 2. `rowpump.py` inserts q = 0..60 rows and checks each result against the definition.

Pairs done, as (J,B) → seam p:
- (2,2) → 8
- (2,3) → 13
- (3,2) → 15
- (2,4) → 17
- (4,2) → 16
- (3,3) → 17
- (5,2) → 19
- (2,5) → 21
- (4,3) → 24
- (3,4) → 25

M = 1 for each of these comes from direct search (`jbm_m1.txt`, plus the cases above). So for these 10 pairs, (J,B,M) has a centre-0 growth placement for every M ≥ 1. The finite condition is the existence of such a base; it holds whenever searched, with M_0 = 2 always and M_0 = 1 never. There is no general (J,B) formula; seam positions vary (2K, 2K+1, 2K+3, …).

## Files (`/home/user/graceful/src/attack2/explore/unequal/`)

- `check.py`: independent checker against the definition.
- `bsat.py`, `sweep.py`, `layered.py`: banana search.
- `seamsat.py`, `cover.py`, `cone3.py`, `psat.py`: seams and cones.
- `ublocks.py`, `bases.py`, `theorem_a.py`: Theorem A builder and its tests.
- `chains.py`: pattern coverage.
- `tsat.py`, `bsym*.py`, `collect_jbm.py`, `rowpump.py`, `jbm_bases.jsonl`: part (b).
- Run outputs: `sweep2.txt`, `sweep3_12.txt`, `sweep456.txt`, `sweep7.txt`, `jbm_m1.txt`.

`bases.py` and `theorem_a.py` import `stems` from `../allJ/coord_allj.py`. Nothing was committed, no other repo file was edited, and no binaries were left.

## Status summary

| Result | Status |
|---|---|
| Lemmas U0–U3, Theorem A, Props A0, N2, B1, B2 | argument written, not refereed. Two referees are needed before "Proved". |
| (J,B,M) for the 10 listed pairs, all M ≥ 1 | Lemma U1 plus computer-found certificates |
| Existence tables in §1 | Observation, to the stated bounds |
| J = 2 failures | Observation; smallest failure is (1,1) |
| Novelty | not found in this repo; not checked against the literature |
