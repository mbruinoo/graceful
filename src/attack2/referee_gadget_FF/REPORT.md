<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE FF REPORT (gadget / unequal4b + a3bool). Own code is in src/attack2/referee_gadget_FF/ (ff1_gadgets.py ... ff10_excl.py, plain python3; REPORT.md could not be written, harness refused). Nothing else edited, nothing committed, no other referee_* directory read.

SUMMARY: no gap in Lemma A, Theorem B, Corollary B', the top-layer lemma, the parity statement, the Σb identity or the sum identities. One slip, in the halving lemma (the pair (b,c)=(1,1)). It is harmless and repaired below.

## Verdict table

| Statement | Verdict |
|---|---|
| unequal4b Lemma A (profile) | No gap found. |
| Theorem B (reduction to T, W, L) | No gap found. |
| Entries of every gadget used are ≤ k | Yes, since O ⊂ [1,k]. |
| Case "no size difference is odd" (O′=∅) | Covered (pairs plus fixed points), but not a bullet of its own. Add one sentence. |
| Halving lemma | Proof correct. The consequence "L(2b,2c) ⇐ L(b,c)" fails for (b,c)=(1,1). Repair below. |
| Corollary B′ (U.9 for odd 5 ≤ J ≤ 33) | No gap found. Certificates complete and valid. |
| a3bool 3.1 top-layer lemma | No gap found. |
| a3bool 3.1 parity statement | No gap found. |
| a3bool 3.2 hook skeleton and Σb = J²+1 | No gap found. The general identity is Σb = J²+Δ. |
| a3bool 3.3 sum identities | No gap found. |

## Part 1: line-by-line

**Lemma A.**
- Hubs ±a get p_a, the middle hub gets c, so ±a occurs f_a = Σ_{b≥a}Δ_b times and 0 occurs c−2 times. This is Q(O) ⊎ z·{0}.
- Δ_b ≥ 0 because the p_a are sorted descending.
- "Exactly one odd multiplicity" means removing one copy of c leaves k equal pairs.

**Theorem B.** I re-derived each piece.
- Pair {b,b}: interleaving two copies of the shuffle on odd and even positions gives 2P_b ⊎ 2P_b.
- |O′| ≥ 2: the elements are distinct, so 2-blocks plus at most one 3-block are T and W gadgets with a<b<c.
- O′={b}, z ≥ 1: the window 2(P_b ⊎ {0}) is the jump multiset of R_{2b+1}. It has exactly one 0.
- O′={b}, z=0: L(b,c) with a pair c, (b,c)≠(1,1). A suitable pair is missing exactly when O_pairs is empty (α) or b=1 with all pairs {1,1} (β).
- Everything else is fixed points.

Gaps and nits:
- O′=∅ has no bullet, but it is pairs plus z fixed points and never excluded. It is true and trivial; one sentence would close the presentation gap.
- The text "|O′| = {b}" should read O′ = {b}.
- Entries are b ∈ [1,k] because Δ is indexed by a=1..k. So gadget entries are ≤ k.
- L(b,c) is needed for all ordered (b,c) ∈ [1,k]²∖{(1,1)}, including b>c and b=c. The file has all of them.

**Halving lemma.**
- The proof is correct: P_{2c} = (odd part = jump multiset of R_{2c}) ⊎ 2P_c, and both halves have equal size Σ2c_i.
- Slip: the stated consequence L(2b,2c) ⇐ L(b,c) cannot be used at (b,c)=(1,1), because L(1,1)={1,1,1} is not a gadget. I checked all 720 permutations of [1,6]: none has jumps {±2}³.
- Repair: add "for (b,c)≠(1,1)". L(2,2) = {2,2,2} is then a base case. It is not derived by halving, but the file has a direct certificate.
- Consequently "Conjecture G reduces to gadgets with at least one odd entry" holds with the single extra base case L(2,2).
- The remaining halving consequences are fine. I built the halved permutation (odd positions from the reversals, even positions from the certificate of O/2) for all 147 gadgets with entries ≤ 8 (28 T, 56 W, 63 L). All 147 are valid jump multisets.

## Part 1: computations

**Certificates** (`ff1_gadgets.py`):
- gadgets_16.jsonl.gz has 935 rows, no duplicates.
- Every row has ρ a permutation of [1,D] with D = 2ΣO, and sorted jumps equal to sorted 2·Q(O). Failures: 0.
- Kind constraints hold: T has a<b, W has a<b<c, L is (b,c,c) with (b,c)≠(1,1).
- Completeness: the needed set is 120 T, 560 W and 255 L, 935 in all. Missing: 0. Extra: 0. Maximum entry is 16.

**Theorem 22.8 core** (`ff2_build.py`, my own code typed from the README formulas):
- Hypotheses (T), (B), (S), (K), (P), (O) hold for every odd J = 5..401.

**Builder and tree checker.**
- I wrote the Theorem B builder and the Lemma 22.17 placement myself.
- The tree checker covers: labels 0..m once, lengths 1..m once, connectivity, centre 0 of degree J, J stems of 4 edges, hub-size multiset exact, growth (longest first, one used foot per edge).

**Exhaustive** (all vectors with exactly one odd multiplicity):

| J | sizes | built | excluded | failures |
|---|---|---|---|---|
| 5 | 2..9 | 283 | 5 | 0 |
| 7 | 2..6 | 171 | 4 | 0 |
| 9 | 2..5 | 135 | 5 | 0 |
| 11 | 2..4 | 58 | 5 | 0 |
| 13 | 2..4 | 78 | 6 | 0 |
| 15 | 2..3 | 9 | 7 | 0 |

These counts match the report's table. In every range, "excluded" equals "(α) or (β)" under my independent classifier (0 mismatches).

**Random, odd J ≤ 33, sizes up to 30:**
- 3000 draws gave 2412 built, 588 excluded (571 α, 17 β), 0 failures.
- A targeted run with z=0 and |O′|=1, which exercises L, gave 113 built and 6 excluded (β), 0 failures.
- No built vector was α or β.

**Every certificate in place** (`ff5_allgadgets.py`):
- For every T, W and L, I built a vector that forces that gadget at J = 2·max(O)+1 and at J = 33, with z = 0, 1, 2.
- That is 5,610 trees (T 720, W 3,360, L 1,530). All were accepted by the tree checker.

**Negative controls:**
- 800 mutations (400 endpoint changes, 400 wrong size requests): 789 rejected. The remaining 11 are mutations that happened to leave the edge unchanged (new endpoint equal to the old one), so not real mutations.

**Exclusions** (`ff10_excl.py`, own exact jump-multiset decider over all arrangements, tested by deciding whether the doubled shift multiset is a jump multiset):
- Unreachable: J=5 (3,3,2,2,2), (3^4,2), (5,5,2^3), (7,7,2^3), (9,9,2^3); J=7 (3,3,2^5), (3^4,2^3), (3^6,2), (5,5,2^5).
- Reachable controls: J=5 (4,3,3,2,2), (3,3,3,2,2); J=7 (2,3,3,4,4,2,2).
- So (α) and (β) are correctly excluded at these sizes.

## Part 2: a3bool §3.1-3.3

**Derivations.** All checked line by line against Lemma 22.1, no gap.

3.1 top-layer lemma:
- (T) with {u₁}=[0,J−1] gives hubs and top leaves filling [J,3J−1], i.e. [1,2J] after the shift.
- (P): h+δ = e+2J−1, so e fills [J+1,2J] and d = δ−J fills [1,J].
- (O)-top: h ≥ J > J−1 ≥ u₁.
- (K): the first layer x₁ = u₁ fills [0,J−1], so the rest of (K) is exactly the third bottom-puzzle condition.
- (B) and (O)-bottom are the first two puzzle conditions.
- The statement must include s=J (equivalently T=3J) among the core hypotheses. It does.

Parity:
- ΣH′ = J², Σt·h′ = J²+Δ, and Σlengths = J(J+1)/2.
- So Δ ≡ J(J−1)/2 (mod 2). That is odd for J ≡ 2,3 (mod 4) and even for J ≡ 0,1 (mod 4). The hook has Δ = (J+1)−J = 1.

3.2:
- Hook BB stem: A=2 hub J has d=1, so δ=J+1, and h = 2J−1.
- Hook TT stem: A=2 hub J+1 has d=J−1, so δ=2J−1, and h = 2J.
- Σ(2−t)h′ = J²−1 for the hook.
- Summing the shifted target [1,3J] gives **Σb = J²+1**. I re-derived it: S_b = 9J²/2+3J/2 − J(2J+1) + J(J−1)/2 − J² − (J²−1) = J²+1.
- Generalisation: for any Δ, Σb = J²+Δ.

3.3:
- Summing (K) per stem gives, for TB stems, 2u₁+2b₂+2h+lb.
- With Σh = 2J²−J this gives 2Σu₁+Σb₂ = 2J²−J and Σ(lb−b₂) = 4Σu₁−2J²+3J. Correct.
- With TT/BB stems: 2Σu₁+Σb₂ = 2J²−J + Σ_TT h − Σ_BB h. Correct.

**Numerics** (`ff7_a3.py`, `ff8_family.py`, `ff9_misc.py`, my own checkers) on all 27 stored cores (12 in certs_hook.jsonl at J=10, 14, 15, 18, 19, 22, 23, 26, 27, 30, 35, 38; 15 in certs_u0.jsonl at J=8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 29, 32, 33, 36, 40):

- **Hypotheses:** (T), (B), (S), (K), (P), (O) hold for all 27, with T=3J, B=2J, s=J, K=4J, and {u₁}=[0,J−1] in all 27. This includes the u0 cores.
- **Trees:** S(J,3,M) against the tree definition, M = 2..8 (189 trees), then M = 9..40, 60, 100 (918 more trees). Failures: 0.
- **Top-layer lemma:** for all 27, d = δ−J is a permutation of [1,J], e fills [J+1,2J], the top leaves fill [1,2J]∖H′ with lengths 1..J, and the bottom puzzle {u+b}∪{b+h}∪{h+ℓ} = [J,4J−1] holds. 27 of 27.
- **Parity:** Δ is 1 for all 12 hooks. For the u0 cores Δ is even for J ≡ 0,1 (mod 4): 0, 0, 16, 0, 2, 14, 10, 34, 34, 4, 50, 54, 100, 114, 104. All satisfy Δ ≡ J(J−1)/2 (mod 2).
- **Σb:** Σb = J²+Δ for all 27, so Σb = J²+1 for all 12 hooks.
- **Sum identities:** the TT/BB-general identity (first one in 3.3) holds on 27 of 27. The all-TB identities (the 2Σu₁+Σb₂ and Σ(lb−b₂) forms) could not be tested, because no stored core is all-TB; they follow from the derivation above.
- **Hook skeleton:** the top of each of the 12 hook cores equals Theorem 20.8 Family 3 (J ≡ 3) or Family 4 (J ≡ 2), typed independently from the README tables. Slots and first leaves agree for all 12, and my tables are self-consistent (bijection onto [J+1,2J], d = 1..J, cells, lengths 1..J). Each hook core has one BB stem (h=2J−1, δ=J+1) and one TT stem (h=2J, δ=2J−1).
- **J=8 example:** the hubs with two top leaves are {8,11} and the hubs with none are {7,12}. This matches the report.
- **Negative control:** 240 of 240 perturbed hook cores were rejected by my hypothesis checker.

## Repaired statements
1. Halving lemma: "if every element of O is even, Q(O/2) ∈ 𝒮 ⇒ Q(O) ∈ 𝒮". Add "so T(2a,2b) ⇐ T(a,b), W(2a,2b,2c) ⇐ W(a,b,c), and L(2b,2c) ⇐ L(b,c) for (b,c)≠(1,1)". L(2,2) is a base case with its own certificate. "Conjecture G reduces to gadgets with at least one odd entry" then needs "or L(2,2)".
2. Theorem B proof: add one line, "if O′=∅ the pieces are pairs and fixed points".
3. Optional: the 3.2 Σb identity generalises to Σb = J²+Δ, verified on all 27 cores.
