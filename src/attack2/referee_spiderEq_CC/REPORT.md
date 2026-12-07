<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report (CC) on src/attack2/explore/spiderEq/REPORT.md: no gap found in the theorem.** For every K ≥ 1, the spider with K legs of length 4 has a valid deal, and the written proof is complete once the bookkeeping below is added. I checked every leg, both tilings and every decrease by hand for general a, including the patch legs and a = 0, 1. My own code, built from the report text alone, confirms it for every a ≤ 2000 (K = 4..4005) and for K = 1, 2, 3.

Problems found, none of which breaks the theorem:
- **Wording against CLAUDE.md:**
  - The heading "Theorem (new, …)" claims novelty, but the report says no literature search was done.
  - The lemma is labelled "proved", but only a sketch is given.
- **The fattening lemma is not stated precisely enough to be a lemma** (item 3). It needs repair; the theorem does not depend on it.
- **Dead end 2 is correct but not sharp for even L** (item 4). Pure alpha zigzag deals are impossible for every K ≥ 2 with even L, not only for K ≥ L.

Code is in `/home/user/graceful/src/attack2/referee_spiderEq_CC/`:
- `check_L4.py` re-implements the formulas and checks them from the definition. Run `python3 check_L4.py 2000`; it takes about 20 s.
- `alpha_zigzag.py` is an exhaustive search for pure alpha zigzag deals.

I did not read the helper's .py files or the other referee's folder. No other file was edited, and there are no binaries or `__pycache__`. `src/attack2/explore/topblock3/cpobs_1_60.log` shows as modified in `git status`; I did not touch it.

---

**1. Hand check of the written proof**

A label at level j is the label at level j−1 plus or minus the j-th number. Every line below was verified.

**Even case: K = 2a+4, m = 8a+16.** The legs are A_u (u = 1..a), B_v (v = 1..a+1), T1, T2 and T3, so 2a+4 legs with 4 edges each, giving m = 4K.

(a) Labels follow from the numbers:

| Leg | Moves |
|---|---|
| A_u | 4a+9+u − (4a+7−u) = 2u+2; + (3a+5−u) = 3a+7+u; − (2u+1) = 3a+6−u |
| B_v | 7a+14+v − (7a+13−v) = 2v+1; + (6a+11−v) = 6a+12+v; − 2v = 6a+12−v |
| T1 | 4a+9 − (4a+7) = 2; + (3a+5) = 3a+7; + (2a+3) = 5a+10 (the last move is up) |
| T2 | 7a+14 − (7a+13) = 1; + (6a+11) = 6a+12; − (3a+6) = 3a+6 |
| T3 | 4 divides m. m − m/2 = m/2 = 4a+8; − m/4 = 2a+4; + 1 = 2a+5 |

(b) Numbers by level:

| Level | Pieces |
|---|---|
| 1 | T1 + A = [4a+9, 5a+9]; T2 + B = [7a+14, 8a+15]; T3 = 8a+16 |
| 2 | A [3a+7, 4a+6] + T1 4a+7; B [6a+12, 7a+12] + T2 7a+13; T3 4a+8 |
| 3 | A [2a+5, 3a+4] + T1 3a+5; B [5a+10, 6a+10] + T2 6a+11; T3 2a+4 |
| 4 | A: odd numbers 3..2a+1; B: even numbers 2..2a+2; T1 2a+3; T2 3a+6; T3 1 |

In order these give 1, [2, 2a+2], 2a+3, 2a+4, [2a+5, 3a+5], 3a+6, [3a+7, 4a+7], 4a+8, [4a+9, 5a+9], [5a+10, 6a+11], [6a+12, 7a+13], [7a+14, 8a+15], 8a+16. That is exactly [1, m], and it matches the report.

(c) Labels by level:

| Level | Pieces |
|---|---|
| 1 | Same as the level-1 numbers |
| 2 | A: even labels 4..2a+2; B: odd labels 3..2a+3; T2 1; T1 2. Together [1, 2a+3]. T3 4a+8 |
| 3 | T1 3a+7 + A [3a+8, 4a+7]; T2 6a+12 + B [6a+13, 7a+13]; T3 2a+4 |
| 4 | T3 2a+5 + A [2a+6, 3a+5] + T2 3a+6 = [2a+5, 3a+6]; T1 5a+10 + B [5a+11, 6a+11] = [5a+10, 6a+11] |

In order these give [1, 2a+3], 2a+4, [2a+5, 3a+6], [3a+7, 4a+7], 4a+8, [4a+9, 5a+9], [5a+10, 6a+11], [6a+12, 7a+13], [7a+14, 8a+15], 8a+16. That is exactly [1, m], and it matches the report.

(d) Numbers decrease along every leg:
- A_u: the gaps are 2u+2 and a+2. The last step needs 3a+5−u > 2u+1, that is 3u < 3a+4, which holds for u ≤ a.
- B_v: the gaps are 2v+1 and a+2. The last step needs 6a+11 > 3v, which holds for v ≤ a+1.
- T1: 4a+9 > 4a+7 > 3a+5 > 2a+3, because a+2 > 0.
- T2: 7a+14 > 7a+13 > 6a+11 > 3a+6.
- T3: m > m/2 > m/4 > 1, because m ≥ 16.

Edge case a = 0 (K = 4, m = 16). There are no A legs. The legs are:
- B_1: numbers 15, 12, 10, 2; labels 15, 3, 13, 11.
- T1: numbers 9, 7, 5, 3; labels 9, 2, 7, 10.
- T2: numbers 14, 13, 11, 6; labels 14, 1, 12, 6.
- T3: numbers 16, 8, 4, 1; labels 16, 8, 4, 5.

Numbers and labels are each 1..16 once. For a = 1 the A family has one leg and nothing degenerates; empty ranges such as [2a+5, 3a+4] at a = 0 are harmless.

**Odd case: K = 2a+5, m = 8a+20.** The legs are A (a of them), B (a+1), T1, T2, T3 and T4, so 2a+5 legs.

(a) Labels follow from the numbers:

| Leg | Moves |
|---|---|
| A_u | 7a+19+u − (7a+16−u) = 2u+3; + (6a+13−u) = 6a+16+u; − (2u+1) = 6a+15−u |
| B_v | 4a+11+v − (4a+9−v) = 2v+2; + (3a+7−v) = 3a+9+v; − 2v = 3a+9−v |
| T1 | 7a+17 − (7a+16) = 1; + (6a+14) = 6a+15; − (6a+13) = 2 |
| T2 | 7a+18 − (3a+7) = 4a+11; − (2a+5) = 2a+6; − (2a+3) = 3 (down, down, down) |
| T3 | 7a+19 − (4a+10) = 3a+9; + (2a+4) = 5a+13; + 1 = 5a+14 |
| T4 | 8a+20 − (6a+15) = 2a+5; + (4a+11) = 6a+16; − (4a+9) = 2a+7 |

(b) Numbers by level:

| Leg family | Level 1 | Level 2 | Level 3 | Level 4 |
|---|---|---|---|---|
| A | [7a+20, 8a+19] | [6a+16, 7a+15] | [5a+13, 6a+12] | odd 3..2a+1 |
| B | [4a+12, 5a+12] | [3a+8, 4a+8] | [2a+6, 3a+6] | even 2..2a+2 |
| T1 | 7a+17 | 7a+16 | 6a+14 | 6a+13 |
| T2 | 7a+18 | 3a+7 | 2a+5 | 2a+3 |
| T3 | 7a+19 | 4a+10 | 2a+4 | 1 |
| T4 | 8a+20 | 6a+15 | 4a+11 | 4a+9 |

Each interval in the report's list comes from these pieces (leg and level in brackets):

| Interval in the report | Pieces |
|---|---|
| [1, 2a+3] | 1 (T3, level 4) + [2, 2a+2] (A and B, level 4) + 2a+3 (T2, level 4) |
| [2a+4, 3a+6] | 2a+4 (T3, level 3) + 2a+5 (T2, level 3) + [2a+6, 3a+6] (B, level 3) |
| [3a+7, 4a+8] | 3a+7 (T2, level 2) + [3a+8, 4a+8] (B, level 2) |
| 4a+9 | T4, level 4 |
| 4a+10 | T3, level 2 |
| 4a+11 | T4, level 3 |
| [4a+12, 5a+12] | B, level 1 |
| [5a+13, 6a+12] | A, level 3 |
| 6a+13 | T1, level 4 |
| 6a+14 | T1, level 3 |
| [6a+15, 7a+16] | 6a+15 (T4, level 2) + [6a+16, 7a+15] (A, level 2) + 7a+16 (T1, level 2) |
| [7a+17, 8a+20] | T1, T2, T3 (level 1) + [7a+20, 8a+19] (A, level 1) + 8a+20 (T4, level 1) |

The pieces are consecutive and the total is m. **The report's number list is right.**

(c) Labels by level:

| Leg family | Level 2 | Level 3 | Level 4 |
|---|---|---|---|
| A | odd 5..2a+3 | [6a+17, 7a+16] | [5a+15, 6a+14] |
| B | even 4..2a+4 | [3a+10, 4a+10] | [2a+8, 3a+8] |
| T1 | 1 | 6a+15 | 2 |
| T2 | 4a+11 | 2a+6 | 3 |
| T3 | 3a+9 | 5a+13 | 5a+14 |
| T4 | 2a+5 | 6a+16 | 2a+7 |

Level-1 labels are the level-1 numbers. Each interval in the report's label list comes from these pieces:

| Interval in the report | Pieces |
|---|---|
| 1 | T1, level 2 |
| 2 | T1, level 4 |
| 3 | T2, level 4 |
| [4, 2a+5] | A and B, level 2, together [4, 2a+4] (at a = 0 this is B alone, 4) + 2a+5 (T4, level 2) |
| 2a+6 | T2, level 3 |
| [2a+7, 3a+8] | 2a+7 (T4, level 4) + [2a+8, 3a+8] (B, level 4) |
| 3a+9 | T3, level 2 |
| [3a+10, 4a+10] | B, level 3 |
| 4a+11 | T2, level 2 |
| [4a+12, 5a+12] | B, level 1 |
| 5a+13 | T3, level 3 |
| [5a+14, 6a+14] | 5a+14 (T3, level 4) + [5a+15, 6a+14] (A, level 4) |
| [6a+15, 7a+16] | 6a+15 (T1, level 3) + 6a+16 (T4, level 3) + [6a+17, 7a+16] (A, level 3) |
| [7a+17, 8a+20] | Level 1 |

**The report's label list is right.**

(d) Numbers decrease along every leg:
- A_u: the gaps are 2u+3 and a+3. The last step needs 6a+12 > 3u, which holds.
- B_v: the gaps are 2v+2 and a+2. The last step needs 3a+7 > 3v, which holds for v ≤ a+1.
- T1: 7a+17 > 7a+16 > 6a+14 > 6a+13.
- T2: 7a+18 > 3a+7 > 2a+5 > 2a+3.
- T3: 7a+19 > 4a+10 > 2a+4 > 1.
- T4: 8a+20 > 6a+15 > 4a+11 > 4a+9.

All of these hold for a ≥ 0. With a = 0 there are no A legs; this is K = 5, m = 20, and the lists above still tile.

**Small cases** (each verified by hand):
- K = 1: numbers 4, 3, 2, 1 give labels 4, 1, 3, 2. The report does not give these labels.
- K = 2: 7−6 = 1, 1+5 = 6, 6−4 = 2; 8−3 = 5, 5−2 = 3, 3+1 = 4.
- K = 3: 10, 1, 9, 3; 11, 6, 2, 4; 12, 5, 8, 7.
- In each case the numbers and labels are 1..m once.

**Minor fixes the proof text needs:**
- The odd-case decrease line only names the two A and B inequalities. The patch legs and the first two gaps should be listed as above.
- The odd case gives no per-leg move lines for T1–T4.
- The K = 1 labels are not given.

**Status and context:**
- `rule4even.py` reaches a ≤ 3000; my independent check reaches a ≤ 2000.
- README §22 (Corollaries 22.2 and 22.7, Theorems 22.26 and 22.27) has the hub-size-1 case S(J,3,1) only for finitely many J. So the report's "closes that case" is consistent with the README.
- The novelty word "new" still needs the literature search.

**2. Independent implementation**

`check_L4.py` is written from the report text only. It checks from the definition:
- labels are in [1, m] and distinct;
- the |label difference| along each leg equals the stated number, and the lengths are distinct;
- the lengths strictly decrease outward.

Result: all K = 1, 2, 3 and every a ∈ [0, 2000] for both formulas pass, so every K ≤ 4005. A mutation test, perturbing any single label by ±1 for a ≤ 5, is rejected every time.

**3. "Generalised fattening" lemma**

The idea is sound and the L = 4 legs are instances of it:
- A and B follow the step triples (1,1,2), (2,1,1), (1,2,1), and each triple is realised by an offset map of ±identity.
- The patch legs are groups of size 1.

As stated it is not precise enough to be a lemma. What is missing:
- **(i) The decrease hypothesis is wrong as worded.** "One group's level-j block lies below its level-(j−1) block" must be "every group's, for every j ≥ 2". As written it does not give decrease along every leg.
- **(ii) The offset maps are garbled.** The text writes them with q and r swapped. Write label offset r and number offset q. A leg must satisfy e_j·r_j = e_{j−1}·r_{j−1} + σ_j·d_j·q_j, where σ_j is the group's common sign at level j, matching P_j = P_{j−1} + σ_j·N_j. The maps should be stated in terms of r_{j−1}:
  - (1,1,2): q_j = σ·r_{j−1}, r_j = r_{j−1}.
  - (2,1,1) and (1,2,1): q_j = −σ·r_{j−1}, with r_j = r_{j−1} and r_j = −r_{j−1} respectively.
  - (1,1,1) and (2,2,2), k odd: r_j = δ(r_{j−1}) and q_j = σ·(δ(r_{j−1}) − r_{j−1}). These are permutations by Theorem 13 (τ = x − δ(x) is a permutation).
  
  The text's "q_j = q_{j−1}, −q_{j−1} or δ(q_{j−1}); r_j = ±q_{j−1} or ±(δ(q)−q)" mixes the indices and the roles.
- **(iii) Parity is not stated.** For even k the offset set is half-integers. The parity of N_j and P_j and the meaning of "step d" in that case should be stated (N_j is a half-integer when d = 1, an integer when d = 2). The tiling forces this, but it should be said.
- **(iv) Small definitions are missing:**
  - empty groups (k = 0, needed at a = 0);
  - that "tile" means an exact disjoint union, with step-2 blocks not intervals;
  - that Σ(k·L) = m.

With (i)–(iv) fixed, the argument is a direct generalisation of the Theorem 13 proof and I see no further gap. It should not be called "proved" until it is written out in full and refereed. The sentence "this gets around the sum obstruction" is heuristic.

**4. Dead end 2 (pure alpha zigzag deals)**

**Odd L: the argument holds.** Let λ = K(L−1)/2. The even-level labels are {0..λ} and the odd-level labels are {λ+1..m}, with m = KL. Let T be the sum of the tip labels.
- Sum all edge lengths as (upper − lower). Interior vertices have degree 2, the centre is at 0 and the tips are upper with degree 1. This gives T = m(m+1)/2 − 2λ(λ+1).
- So the coordinates c = m − tip sum to K·m − T = K(K−1)/2 + K(L−1)/2. I verified this identity for K < 60 and odd L < 60.
- Decreasing lengths force the upper labels to decrease along each leg, so each tip is the smallest upper label of its leg.
- Hence λ+1 is a tip, with coordinate K(L+1)/2 − 1. The report says "at least"; it is exactly this.
- The other K−1 distinct coordinates then sum to (K−1)(K−2)/2, so they are exactly {0..K−2}.
- But a tip has (L−1)/2 ≥ 1 upper labels above it on its leg, so its coordinate is at least (L−1)/2 ≥ 1. Coordinate 0 is therefore impossible, a contradiction for K ≥ 2.
- The report's wording should say: c = m − label, and "uppers decrease along each leg".

**Even L: the claim "they need K ≤ L−1" is true but weak.** The same count, with tips now lower vertices of degree 1, gives T = 2λ(λ+1) − m(m+1)/2 = λ = KL/2. The largest lower label λ is a tip, because lower labels increase along each leg. The other tips are positive and sum to 0, so **K = 1**. Pure alpha zigzag deals exist only for K = 1, for every L. The report's K ≤ L−1 follows from the weaker bound T ≥ K(K+1)/2.

Exhaustive search (`alpha_zigzag.py`) agrees:
- none for K ≥ 2 at L = 2 (K ≤ 6), L = 3 (K ≤ 6), L = 4 (K ≤ 6) and L = 5 (K ≤ 4);
- one exists for K = 1 at L = 2..5.

L = 4 with K = 2, 3 have none, which shows K ≤ L−1 is not sufficient. I recommend recording the sharp form, with the one-line proof above, in place of "K ≤ L−1".
