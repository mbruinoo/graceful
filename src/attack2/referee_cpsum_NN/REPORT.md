<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: no gap found. The construction is correct. The written argument needs a few short additions (given in full below) before it can be cited as **Proved**.

I checked every line of the three rules by hand. I then re-implemented them from the REPORT text alone, without importing cpsum.py or slide.py, and checked each output against the original CP definition: n = 2h+1−s, c = n+1, sums = [c−h, c+h] minus {c−s+1, …, c+s−1}. There were 0 failures anywhere.

Where the report is incomplete: the piece lists for G and T(t) *are* in the REPORT ("Low patches" / "Top patches"), and they match the slide.py docstring. What is missing from the whole repo is their verification, which the report puts in "my derivation" (not saved). I supply it in section 3 below.

## Computer checks
Code: /home/user/graceful/src/attack2/referee_cpsum_NN/referee.py
Log: /home/user/graceful/src/attack2/referee_cpsum_NN/run_referee.log
Run with `python3 -B referee.py 400 120`; it takes about 2 minutes.

- **[0] Reformulation.** The (n,q) target E ∪ W ∪ W̄ equals the CP target for all h ≤ 400, 0 ≤ s ≤ h+1. 0 failures.
- **[2] solve(h,s).** All h ≤ 400, 0 ≤ s ≤ h+1: 81,000 instances (I 800, R 27,398, S 52,802). 0 failures.
- **[3] R7, every admissible L.** All CP cases with n ≤ 120: 9,482 instances, 0 failures.
  - The admissible-L set equals my hand formula (section 2) in every case.
  - With the default L, the lengths are ≥ 0 exactly when n−3Q ≥ 2e and n ≤ 5Q−1+4e. Checked for all n and q < 200 with 0 mismatches.
  - The extension L = max(⌈(n−3Q)/2⌉, n+1−2e−4Q) works up to n ≤ 6Q−2+4e, and no L is admissible beyond that.
- **[4] Patch lemmas as stand-alone statements.** F(u), G and T(t) for every q ≤ 240: 29,517 patches, 0 failures.
- **[5] Slide, every (u, t, m ≥ 0).** n ≤ 120: 12,255 instances, 0 failures. Every n ≥ p+r is reached for every q.

Status: **Observation** (h ≤ 400; every parameter choice for n ≤ 120).

## Hand check

### 1. Reformulation
Substituting h = n−q and s = n+1−2q:
- c−h = q+1 and c+h = 2n+1−q.
- The removed set is the odd numbers in [n+2−s, n+s] = [2q+1, 2n+1−2q].
- So the target is [q+1, 2n+1−q] minus the odds in [2q+1, 2n+1−2q]. For s = 0 that odd range is empty.

What remains:
- The evens 2y with Q+1 ≤ y ≤ n−Q. For both e = 0 and e = 1, the first even is 2Q+2 and the last is 2n−2Q.
- The odds in [q+1, 2q], which are exactly W, and their mirror 2n+2−W.

Two disjointness facts make the sum multiset a set:
- W ∩ W̄ = ∅ because 2·max W = 8Q−2+4e < 2n+2 whenever n ≥ 2q−1.
- E is disjoint from both by parity.

The constraints translate as follows: s ≥ 0 ⇔ n ≥ 2q−1; s ≤ h+1 ⇔ q ≥ 0; h ≥ 1 ⇔ n ≥ q+1.

Edge cases:
- q = 0 (s = h+1) and q = 1 (s = h): Q = 0, the target is {2, …, 2n}, and the identity works.
- q = 2: W = {3} and W̄ = {2n−1}.

### 2. R7
Every line of the table checks out:
- the image and mid endpoints;
- the domain chain P0 → P6;
- the image order P5, P3, P2, P6, P1, P4, P0;
- the mid order P3, P1, P0, P6;
- the odd sums P2 + P5 = W and P4 = W̄.

Shift parities are correct:
- even: P0 (2Q+2L), P1 (2L), P3 (6Q+2L−2n−2+4e), P6 (−2Q);
- odd: P2 (2e−1), P4 and P5 (each is 2·(…) − 1 + 2e).

The piece lengths are:
- l0 = n−2Q−2L
- l1 = 3Q+2L−n
- l2 = n+1−2e−3Q−L
- l3 = n−3Q−L
- l4 = Q
- l5 = 4Q+L−n−1+2e
- l6 = L

So the admissible L are exactly:

  max(0, ⌈(n−3Q)/2⌉, n+1−2e−4Q) ≤ L ≤ min(⌊(n−2Q)/2⌋, n−3Q−e).

For the default L = ⌈x/2⌉ with x = n−3Q:
- l0 ≥ 0 needs Q ≥ 1;
- l3 ≥ 0 needs x ≥ 2e;
- l5 ≥ 0 ⇔ ⌊x/2⌋ ≤ Q−1+2e ⇔ n ≤ 5Q−1+4e.

Every CP case already has x ≥ Q−1+2e, so x ≥ 2e holds automatically. The stated range 2q−1 ≤ n ≤ 5Q−1+4e is therefore right, including for e = 1 and at both ends. In (h,s) it reads s ≤ Q+2e, which is 3s ≤ h+1 for q even and 3s ≤ h+4 for q odd. That is correct.

### 3. Slide patches
**P′(J1)** is a bijection [1, J1] → [1, J1−Q] ∪ [J1+g+1, J1+r] with sums W ∪ 2[Q+1, J1].
**P(J2)** is a bijection [1, J2] → [1, J2−r] ∪ [J2−r+Q+1, J2+Q] with sums W ∪ 2[Q+1, J2].
Throughout, r = 2Q−1+2e is odd, so ±r is an odd shift and ±2r, −2Q are even.

**F(u), 0 ≤ u ≤ Q.** The report's list is correct.
- Lengths are u, Q, Q−u and Q−1+2e+u.
- u = 0 empties A; u = Q empties C. Both chains still close: D ends at r = 2Q−1+2e and A starts at r+1.

**G, e = 0** (J1 = 5Q−2):

| Piece | Domain | Shift | Image | Mids or sums |
|---|---|---|---|---|
| a | [1, Q] | +r (odd) | [2Q, 3Q−1] | sums 2Q+1, …, 4Q−1 = W |
| b | [Q+1, 2Q−1] | +0 | [Q+1, 2Q−1] | mids [Q+1, 2Q−1] |
| c | [2Q, 3Q−1] | +2r | [6Q−2, 7Q−3] | mids [4Q−1, 5Q−2] |
| d | [3Q, 4Q−2] | +0 | [3Q, 4Q−2] | mids [3Q, 4Q−2] |
| e′ | [4Q−1, 5Q−2] | −2r | [1, Q] | mids [2Q, 3Q−1] |

- Images in the order e′, b, a, d give [1, 4Q−2] = [1, J1−Q]; c gives [6Q−2, 7Q−3] = [J1+g+1, J1+r].
- Mids in the order b, e′, d, c give [Q+1, 5Q−2].
- Lengths are Q, Q−1, Q, Q−1, Q.

**G, e = 1** (J1 = 5Q+2):

| Piece | Domain | Shift | Image | Mids or sums |
|---|---|---|---|---|
| a | [1, Q+1] | +2Q | [2Q+1, 3Q+1] | mids [Q+1, 2Q+1] |
| b | [Q+2, 2Q+1] | −1 | [Q+1, 2Q] | sums 2Q+3, …, 4Q+1 = W |
| c | [2Q+2, 3Q+1] | +2r | [6Q+4, 7Q+3] | mids [4Q+3, 5Q+2] |
| d | [3Q+2, 4Q+2] | +0 | [3Q+2, 4Q+2] | mids [3Q+2, 4Q+2] |
| e′ | [4Q+3, 5Q+2] | −2r | [1, Q] | mids [2Q+2, 3Q+1] |

- Images in the order e′, b, a, d give [1, 4Q+2]; c gives [6Q+4, 7Q+3].
- Mids in the order a, e′, d, c give [Q+1, 5Q+2].
- Lengths are Q+1, Q, Q, Q+1, Q.

**T(t), −1 ≤ t ≤ Q−1** (J2 = r+1+t):

| Piece | Domain | Shift | Image | Mids or sums |
|---|---|---|---|---|
| α | [1, Q−1−t] | +(r+2+2t) (odd) | [r+3+2t, Q+r+1+t] | sums 2Q+3+2e+2t, …, 4Q−1+2e |
| β | [Q−t, r] | +(2+2t) (even) | [Q+2+t, r+2+2t] | mids [Q+1, J2] |
| γ | [r+1, r+1+t] | −r (odd) | [1, t+1] = [1, J2−r] | sums 2Q+1+2e, …, 2Q+1+2e+2t |

- Images: β then α give [Q+2+t, Q+r+1+t] = [J2−r+Q+1, J2+Q], and γ gives [1, J2−r].
- Odd sums: γ then α give W.
- Lengths are Q−1−t, Q+2e+t and t+1.
- t = −1 empties γ; t = Q−1 empties α; Q = 1 allows t ∈ {−1, 0}. All of these are fine.

**Is the repo enough?** No. The repo contains the G and T(t) piece lists but not this verification, so the text above must be added.

### 3. Slide gluing
**Reflection.** The top patch is placed by σ(n+1−x) = n+1−π(x). Then:
- each sum becomes 2n+2−(x+π(x)), which gives W̄ ∪ 2[n+1−J2, n−Q];
- the image becomes [n−J2−Q+1, n−J2+g] ∪ [n−J2+r+1, n].

**Slide blocks.** U_k → [a_{k+1}+g+1, a_{k+1}+r] and D_k → [a_k−Q+1, a_k+g], using p−2Q = g. The mids tile [a_k+1, a_{k+1}].

**Seven-part image tiling.** Each part starts where the previous one ends, because a_k + r = a_{k+1} − Q and n−J2 = a_m. For m = 1 the middle chain is empty.

**m = 0.** The image of [1, n] splits as:
- [1, J1−Q] from the low patch;
- [J1−Q+1, J1+g] from the top patch;
- [J1+g+1, J1+r] from the low patch;
- [J1+r+1, n] from the top patch.

**Residues.** J1+J2−p−r covers [0, 2Q] ∪ [2Q−1+2e, 3Q−1+2e] = [0, p], because 2Q−1+2e ≤ 2Q+1. So every n ≥ p+r = 5Q−2+4e is J1+J2+mp with m ≥ 0. The slide also needs Q ≥ 1.

### 4. Coverage
For q ≥ 2: R7 covers s ≤ Q+2e and the slide covers s ≥ Q−1+2e (that is, n ≥ 5Q−2+4e), so their union is every s. The identity covers q ≤ 1. Nothing is left uncovered.

For h = 1..8 my rule map is identical to map_h100.txt:
- h=1: RII
- h=2: RRII
- h=3: RRSII
- h=4: RRRSII
- h=5: RRRRSII
- h=6: RRRSSSII
- h=7: RRRRSSSII
- h=8: RRRRRSSSII

## What must be added before citing it as a proof
1. **The reformulation derivation** from section 1: the c±h and removed-odds computation, W ∩ W̄ = ∅ for n ≥ 2q−1, and the q ≤ 1 case. The report only asserts it in one line.
2. **The chain lemma.** If intervals [a_i, b_i] have b_i ≥ a_i−1 and a_{i+1} = b_i+1, they tile [a_1, b_last]. Empty pieces are allowed, and "all lengths ≥ 0" is exactly the hypothesis. Also state that r is odd, which fixes every shift's parity.
3. **The R7 admissible-L formula** and the derivation of the default range from section 2. The report gives only the result.
4. **The G (e = 0 and e = 1) and T(t) verification tables** from section 3. They are absent everywhere in the repo.
5. **The reflection computation, the explicit m = 0 tiling line, and the note that the middle chain is empty when m = 1.** The report says only "the two patches' image sets meet directly".
6. **The residue step written out:** "[0, 2Q] ∪ [2Q−1+2e, 3Q−1+2e] = [0, p] since 2Q−1+2e ≤ 2Q+1", and Q ≥ 1 assumed for R7 and the slide.

One small wording point: the report's "R7 for every admissible L" check (cpsum.py) only covers n ≤ 5Q−1+4e. I also checked the extension up to 6Q−2+4e for n ≤ 120.

Nothing outside /home/user/graceful/src/attack2/referee_cpsum_NN/ was edited. There is no `__pycache__` and no binary, and no processes are left running.
