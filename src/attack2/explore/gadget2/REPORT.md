<!-- Helper hand-back, saved verbatim by the coordinator. -->

# gadget2: every consecutive pair {a, a+1} is a gadget; same-parity pairs reduce to one family F(p,q)

The harness would not let me write `REPORT.md`, so the full report is below. All files are in `/home/user/graceful/src/attack2/explore/gadget2/`. Nothing outside that directory was edited and nothing was committed. "Argument written, not refereed" means the proof is complete here but no referee has read it, so none of it is **Proved** in the README sense yet.

## What was found

1. **Theorem 1: `{a, a+1}` is a gadget for every `a ≥ 1`** (argument written, not refereed). The two halves of `Q(a, a+1)` are two Ferrers diagrams, the staircases `(a+1, a, …, 2)` and `(a, …, 2, 1, 1)`, used through Lemma 21.11 (Ferrers case). `jumps/REPORT.md` §6 had found such splits only for `a ≤ 5`, with no rule. `gadget2.py` builds the permutation of `2Q(a, a+1)` from the formula and checks it for every `a ≤ 59`.
2. **Corollaries** (argument written, not refereed).
   - By the halving lemma, `{2^j a, 2^j(a+1)}` is a gadget.
   - Theorem 22.21 needs no computer certificate for a size vector whose `O′` (the entries of odd multiplicity) can be cut into proved gadget pairs, plus the window `{b}` when `z ≥ 1`.
3. **Lemma 3 (F-split; argument written, not refereed).** If `a ≡ b (mod 2)`, then `Q(a,b) = F(⌊b/2⌋, ⌈a/2⌉) ⊔ F(⌊a/2⌋, ⌈b/2⌉)`, and the two parts have equal size. Here `F(p,q) = 2P_p ∪ R_{2q} = {±2, …, ±2p} ∪ {±1, ±3, …, ±(2q−1)}`.
   - So every same-parity pair reduces to one two-parameter statement, **Conjecture F**: `F(p,q)` is a jump multiset for all `p ≥ 0`, `q ≥ 1`.
4. **Conjecture F, proved cases** (argument written, not refereed). It holds when:
   - `q ∈ {p, p+1}`;
   - `p ∈ {2q−1, 2q}` (multiplication by 3);
   - `q = 1`, every `p` (explicit reversal blocks);
   - `p = 2q−2` (a hole chain);
   - `p = 0`.

   Hence `{1, b}` is a gadget for every odd `b`.
5. **Conjecture F, evidence: Observation for all `p ≤ 30`, `q ≤ 30`** (961 cases, 0 failures).
   - Each case was found as a symmetric design (Lemma 4), turned into a permutation and checked.
   - Separately, for even `p ≤ 16` and `q ≤ 16`, every `F(p,q)` is also realised as a Skolem-type pairing.
   - With Lemma 3, every same-parity pair `{a, b}` with `b ≤ 60` is a gadget (Observation). This is an independent check of that part of the 935 old certificates.
6. **Not reached.**
   - Opposite-parity pairs with `b ≥ a+3`.
   - W and L, apart from sporadic Ferrers cases.
   - A uniform proof of Conjecture F.

   The gadget Conjecture stays a **Conjecture**.

`python3 gadget2.py 60`:
- Of the 1,770 pairs with `a < b ≤ 60`, 164 are built from proved formulas (59 consecutive, 29 by F-split, 76 by halving); all 164 check.
- 655 explicit `F(p,q)` with `p, q ≤ 120` were built and checked; none failed.

## 1. Theorem 1

**Theorem 1.** For `a ≥ 1`, `Q(a, a+1)` splits into two jump multisets of size `2a+1`.

*Proof.* By Lemma 21.11 with all `b_i = 0`, a partition `λ` gives the jump multiset `λ′ ∪ (−λ)`, of size `ℓ(λ) + λ_1`.
- Let `λ = (a+1, a, …, 2)`, with `a` parts. Then `λ′ = (a, a, a−1, …, 1)`, and the size is `2a+1`.
- Let `μ = (a, a−1, …, 1, 1)`, with `a+1` parts. Then `μ′ = (a+1, a−1, …, 1)`, and the size is `2a+1`.
- Positives: `λ′ ∪ μ′ = {1..a} ∪ {a} ∪ {a+1} ∪ {1..a−1} = {1,1,…,a,a,a+1}`.
- Negatives: `λ ∪ μ = {2..a+1} ∪ {1..a} ∪ {1}`, the same multiset.

Together they give exactly `P_a ∪ P_{a+1}`. The parity split (Lemma 22.18(a)) finishes the proof. ∎

*Picture.* Take the staircases `δ_{a+1}` and `δ_a`, which realise `P_{a+1}` and `P_a`. Move the one-cell row from the big staircase to the small one. The first columns change `a+1 → a` and `a → a+1`, so the column heights taken together are unchanged and the two sizes become equal.

The move works only for adjacent sizes. Moving a row of length `r` from `δ_b` to `δ_a` changes the heights by `−{b, a−r+1} + {b−r, a+1}`, which is zero only for `b = a+1`, `r = 1`.

*Novelty.* Not checked against the literature beyond the sources listed in `jumps/REPORT.md`. It is elementary.

## 2. Lemma 3 and the design form of F

**Lemma 3.** If `a ≡ b (mod 2)`, then `Q(a,b) = F(⌊b/2⌋, ⌈a/2⌉) ⊔ F(⌊a/2⌋, ⌈b/2⌉)`.

*Proof.* Write `P_n = R_{2⌈n/2⌉} ∪ 2P_{⌊n/2⌋}`. Pair `R_{2⌈a/2⌉}` with `2P_{⌊b/2⌋}`, and `R_{2⌈b/2⌉}` with `2P_{⌊a/2⌋}`. The two sizes are equal because `a ≡ b`. ∎

The new content is for `a, b` both odd. When both are even, halving already reduces `{a, b}` to `{a/2, b/2}`.

**Lemma 4 (design form).** Let `n = p+q`. Suppose `σ` is a permutation of `[1,n]` and `S` is a set of `q` columns such that:
- the numbers `|σ(c) − c|` for `c ∉ S` are exactly `1..p`;
- the numbers `|2(σ(c)+c) − (2n+3)|` for `c ∈ S` are exactly `1, 3, …, 2q−1`.

Then `F(p,q)` is a jump multiset.

*Proof.* Define `ρ` on odd positions:
- `ρ(2c−1) = 2σ(c)−1` for `c ∉ S`, an even jump `2(σ(c) − c)`;
- `ρ(2c−1) = 2(n+1−σ(c))` for `c ∈ S`, an odd jump `2n+3 − 2(σ(c)+c)`.

Define `ρ` on even positions by `ρ(2n+1−x) = 2n+1−ρ(x)`.
- The odd targets are `{2σ(c)−1}` and the even targets are `{2n+2−2σ(c)}`, so `ρ` is a permutation.
- The mirror negates each jump, so the jumps are exactly `F(p,q)`. ∎

CP-SAT finds these designs in under a second for `n ≤ 60`. Deciding `F` directly with `jm` stalls at about `n = 14`.

## 3. Proved cases of F

Each case below is built and checked in `gadget2.py`.

- **Trivial cases.** `p = 0` is `R_{2q}`. `q = p` is `P_{2p}` and `q = p+1` is `P_{2p+1}` (the shuffle).
- **Multiplication by 3.** The map `x ↦ 3x mod (3t+1)` on `[1, 3t]` has jumps `2P_t ∪ R_t`. The map `x ↦ 3x mod (3t+2)` on `[1, 3t+1]` has jumps `2P_t ∪ R_{t+1}`.
  - *Why:* with `N` the modulus, the jumps are `2x` for `x < N/3`, `2x − N` (step 2, centred at 0) for `N/3 < x < 2N/3`, and `2x − 2N` for `x > 2N/3`.
  - `t = 2q` gives `F(2q, q)`, and `t = 2q−1` gives `F(2q−1, q)`.
- **`q = 1`, `p = 2k+2` (frame and hole).** Let `N = 4k+6`. Take these pairs:
  - `(1+i, N+1−i)` for `i = 1..k+1`, with differences `4k+4, …, 2k+4`;
  - the reversal of `[k+3, 3k+3]`, with differences `2k, …, 2`;
  - its centre `2k+3` paired with `1`, difference `2k+2`;
  - `(3k+4, 3k+5)`, difference `1`.
- **`q = 1`, `p = 2k+1`, `k ≥ 1` (seven reversed blocks).** Let `N = 4k+4`. Define:
  - `1 ↦ 2k+1`;
  - `x ↦ N+2−x` on `[2, k+2]`;
  - `x ↦ N−x` on `[k+3, 2k+1]` and on `[3k+4, 4k+3]`;
  - `x ↦ N−2−x` on `[2k+2, 3k+1]`;
  - `3k+2 ↔ 3k+3`;
  - `N ↦ 2k+2`.

  The images tile `[1, N]`. The jumps are the evens `±2..±(4k+2)` and `±1`, which is `F(2k+1, 1)`. This was read off the CP-SAT solutions for `p = 11, 13, 15` and then generalised.
- **`p = 2q−2` (hole chain).** Take the reversal of `[1, 2q−2]`, then the point `2q−1`, then the reversal of `[2q, 6q−4]`. Pair the point with that reversal's centre `4q−2`, at distance `2q−1`.

## 4. Evidence

- **Designs.** `Fdesign_check.py 30 30` found a design, built the permutation and checked its jumps for all `p ≤ 30`, `q ≤ 30`, with no failures. The run log is `Fdesign_30.log`.
- **Pairings.** `invol.py` found Skolem-type pairings of `[1, 2(p+q)]` with differences `{odd ≤ 2q−1} ∪ {even ≤ 2p}` for all even `p ≤ 16`, `q ≤ 16`. For odd `p` no pairing can exist, for parity reasons.

## 5. Dead ends (kept)

- **Short flipped interval exchanges as halves of `Q(a,b)`** (`fie.py`). With 3 blocks, only `T(1, 2/4/6)` are found. With 4 blocks, `T(2,5)`, `T(2,6)`, `T(4,5)` and most other pairs with `b ≤ 7` are still missed.
- **Exact cover by a library of proved pieces** (`lib.py`). The library was `P`, `R`, ×3 sets, Lemma R and the two lifts. It covers 9 of the 28 pairs with `b ≤ 8`, with no pattern. Pure `P`/`R` unions are impossible.
- **`F` as a skew shape.** This works only for `q ∈ {p, p+1}`.
- **`F` as a Lemma R inflation** (`lrF.py`). None exists for `1 ≤ p ≤ 4`, `q ≤ 4`.
- **Maps `kx + c mod N`.** Only `k = 2, 3` work.
- **One fixed `σ` for every split `p + q = n`** (`univ.py`). No such universal design permutation was found.
- **Nested prefix rotations** (`stair.py`, `nested.py`). These work only when `p − q ≡ 0, 3 (mod 4)` (parity), and fail at `q = 4`, `p ≥ 11`.
- **Rotation sequences** (`tworot.py`, `search_rot.py`). Two rotations give `q = 2` for `p ≤ 20`; three give `q = 3` for `p ≤ 30`. The pattern is periodic mod 4, but there is no two-parameter rule.
- **Seven-block templates for general `q`** (`template.py`). Coverage is sporadic. The `q = 1` template does not extend: placing `R_{2q}` in place leaves the evens `2k+4..2k+2q` uncovered.
- **Skew plus one reversal as halves** (`skewrev.py`). Only `T(1,3)` and `T(3,5)`.
- **Ferrers splits of W and L** (`ferrersO.py`, entries ≤ 8). Only `W(1, b, b+2)` (with `λ = {1..b, b+2}`, `μ = {1, 1..b+1}`), `L(3,1,1)` and `L(8,3,3)`.
- **Gap sets `P_a ∪ ±[a+t+1, a+2t]`.** These would give `T(a, a+2t)`. The run was stopped because the old decider was too slow, so this is undecided, not refuted.

## 6. What would finish it

- **Conjecture F.** For even `p` it is exactly a Skolem-type pairing problem, which looks like it will need mod-4 case splits. The computer's solutions are built from frames, hole chains and reversal blocks. For example, `F(8,4)` is the pair `(1,17)`, plus `R_8` on `[2,9]`, plus `R_15` on `[10,24]`.
- **Opposite-parity pairs with `b ≥ a+3`, and W, L.** No reduction was found.

## Files (all in `src/attack2/explore/gadget2/`)

| file | contents |
|---|---|
| `gadget2.py` | All proved constructions (Theorem 1, halving, Lemma 3, §3), each built and checked. Run `python3 gadget2.py 60`. |
| `Fdesign_check.py`, `design.py` | The Lemma 4 evidence. Run `python3 Fdesign_check.py 30 30` (several minutes). |
| `Fdesign_30.log` | Log of that run: no failures. |
| `invol.py`, `invol_nice.py` | Pairings, and the display of the families they use. |
| `sat.py`, `smooth.py`, `revruns.py`, `riffle.py`, `splits.py` | Searches. `splits.py` needs `g++ -O2 -o jm ../jumps/jm.cpp`; I deleted the binary. |
| `ferrers2.py`, `ferrersO.py`, `skewsym.py` | Ferrers and skew searches. |
| `fie.py`, `lib.py`, `lrF.py`, `univ.py`, `stair.py`, `nested.py`, `tworot.py`, `search_rot.py`, `fastdesign.py`, `template.py`, `tri.py`, `crossS.py`, `crossS2.py`, `design_smooth.py`, `design_runs.py`, `smoothQ.py`, `skewrev.py` | The §5 dead ends. |
