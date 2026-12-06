<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Referee EE: the unequal-hub reduction (unequal4b) and the A = 3 top-layer split (a3bool)

The harness would not let me write `REPORT.md`, so the full report is below. My code is in `/home/user/graceful/src/attack2/referee_gadget_EE/`. Nothing else was edited and nothing was committed.

**Result.**
- **unequal4b:** Lemma A, Theorem B, the halving lemma and Corollary B′ have no gap. All 935 gadget certificates are valid, and the list is complete for entries ≤ 16.
- **Theorem B builds:** my own builder assembled Theorem B on the README's Theorem 22.8 core. It covered 1,309 + 3,573 vectors exhaustively and 2,981 at random, and every tree passed my checker.
- **Exact decision:** for J = 5, 7, 9, 11, (α) and (β) are the only one-odd-multiplicity vectors this core does not reach.
- **Theorem C is wrong as written.** Its condition 3 uses "the parity of |X_sym|", and the excluded vectors meet it without any rotation pieces. Smallest counterexample: J = 5, sizes (3,3,2,2,2), which is case (α) itself. The code in `goal2.py` (`is_C`) is right; a corrected statement is below.
- **a3bool:** §3.1–§3.3 have no gap. In §3.4, bullet 1 is right. Bullet 2 needs a one-line reduction to Prop 22.3. Bullet 3 has no written argument.
- **Stored A = 3 cores:** all 27 satisfy (T), (B), (S), (K), (P), (O), including J = 38 and J = 40. Every placement of S(J,3,M) for M = 2..60 passes the tree definition: 1,593 trees, 0 failures.

All code was written from the README text. Nothing from `explore/` was imported; only the gadget and core certificates were read, as data.

## Verdicts

| Statement | Verdict |
|---|---|
| unequal4b Lemma A (profile) | no gap found |
| unequal4b Theorem B (reduction to T, W, L) | no gap found (one wording omission, below) |
| gadget entries always ≤ k | no gap found: O ⊂ [1,k] because f_{k+1} = 0 |
| "2-blocks plus at most one 3-block" | no gap found: any n ≥ 2 is 2a or 2a+3 |
| halving lemma | no gap found |
| Corollary B′ (odd 5 ≤ J ≤ 33) | no gap found; certificates verified, list complete |
| excluded families are the only vectors not reached | confirmed exactly for small J; short proof for all J below |
| unequal4b Theorem C | **wrong as written**; smallest counterexample J = 5, (3,3,2,2,2); repaired below |
| a3bool §3.1 top-layer lemma | no gap found |
| a3bool §3.1 parity Δ ≡ J(J−1)/2 (mod 2) | no gap found |
| a3bool §3.2 "a core exists iff BP_J is solvable" | no gap found, read as "a core with {u_1} = [0,J−1] and this top" |
| a3bool §3.2 Σb = J² + 1 | no gap found |
| a3bool §3.3 sum identities (TB, and with TT/BB) | no gap found |
| §3.4 bullet 1 (TB with {u_1} = [0,J−1] ⇔ every bottom pair consecutive) | no gap found |
| §3.4 bullet 2 (x_4 = [3J,4J−1] ⇒ {b_2} = [1,J] ⇒ J ≡ 0,1 mod 8) | gap with a repair: the mod 8 step is not argued; it follows from Prop 22.3 |
| §3.4 bullet 3 (lb_i = g+i only for g = J+1) | gap: no argument written; it stands as an Observation (my solver agrees for J = 4..9) |
| stored cores `certs_hook.jsonl` (12) and `certs_u0.jsonl` (15) | all valid; trees M = 2..60 all pass |

## Part 1: unequal4b

### Theorem B, line by line

- **Lemma A.** With c on the middle hub and the pair p_a on ±a, the value ±a occurs f_a = Σ_{b≥a} Δ_b times, so the multiset is X(O, z).
- **(α) and (β) match the README.** The case z = 0, |O| = 1 is exactly (α). The case z = 0, O = {1^odd} is exactly (β). The vector (3,3,2,2,2) is in both.
- **Pair pieces.** Interleaving two copies of the shuffle gives jumps 2P_b ⊎ 2P_b.
- **Window piece.** The reversal of [1, 2b+1] has jumps {2b, 2b−2, …, −2b}.
- **The L case.** A pair {c,c} with (b,c) ≠ (1,1) is missing exactly in cases (α) and (β).
- **Entries.** Every b is in [1,k], so all gadget entries are ≤ k.
- **Wording.** The proof never states the case O′ = ∅. That case is only pair pieces and fixed points, which the proof's last two bullets already cover.

### Why (α) and (β) are never reached, for every J

**(β).** Two hubs carry v−2 extra leaves each.
- Their shifts sum to zero, so they sit at ±a.
- By 22.18(a), {±a, each v−2 times} must split into two jump multisets of size v−2.
- A jump multiset sums to 0, so each part holds as many a as −a, and its size is even. But v−2 is odd.

**(α).** The 2b hubs of size 3 have distinct half-shifts H.
- The two parts Y_1, Y_2 have b elements each, all distinct.
- A jump multiset of size b lies in [−(b−1), b−1].
- So H would be 2b distinct values inside a set of only 2b−1 values, which is impossible.

### Theorem C repaired

**Theorem C (corrected).** Keep hypotheses (1) and (2) as written. In (3), if (e_0, O) is of type (α) or (β), add the sizes 2b for b ∈ O to the signed pieces and use base 0 instead of the parity term.

This is what `goal2.py:is_C` implements. The proof in the report already says "use the whole shuffles P_b"; only the written statement leaves it out.

I compared both versions with the exact jump-multiset decision, over all arrangements with sum 0 (J = 5 with e_h ≤ 6, and J = 7 with e_h ≤ 3):
- The written version claims 10 + 4 arrangements that are not reached.
- The corrected version is never wrong and covers 278 + 84 arrangements.
- Six cases at J = 5 and six at J = 7 are covered only by the corrected version.

### Computations (Part 1)

- **Certificates (`ee_gadgets.py`).** All 935 lines are permutations whose jumps equal 2Q(O) exactly. There are no duplicates. The set is exactly {T: 120, W: 560, L: 255} with entries ≤ 16.
- **Core.** Built from the README formulas (Family 1 and table R). (T), (B), (S), (K), (P), (O) were checked for each J, and the deal follows Lemma 22.17.
- **Tree checks.** Each tree is checked for:
  - labels 0..m once and lengths 1..m once;
  - the exact shape S(J,4,(M_i)), with the multiset of hub sizes;
  - the centre at 0;
  - growth: longest edge first, each edge bringing exactly one new vertex.
- **Theorem B builds (`ee_thmB.py`, `ee_thmB_more.py`):**

  | Run | J and sizes | Built and checked | Excluded |
  |---|---|---|---|
  | `ee_thmB.py` | J = 5 (≤ 10), 7 (≤ 7), 9 (≤ 5), 11 (≤ 5), 13–15 (≤ 4), 17–23 (≤ 3) | 1,309 | 72 |
  | `ee_thmB_more.py` | J = 5 (≤ 14), 7 (≤ 9), 9 (≤ 6), 11–13 (≤ 5), 17–21 (≤ 4), 25–33 (≤ 3) | 3,573 | 128 |
  | random | odd J ≤ 33, sizes up to about 80, including profiles with a drop at almost every a | 2,981 | 19 |

  The random run used the gadgets T 5,358 times, W 1,168, L 127 and the window R 144. There were no failures.
- **Exact decision (`ee_exact.py`).** All arrangements were tried with my own memoised jump-multiset decider, which I tested against brute force over all permutations for D ≤ 7 (`ee_jmtest.py`). "Not reached" equals (α) ∪ (β) with no disagreement:

  | J | Sizes | Reached / not reached | Vectors |
  |---|---|---|---|
  | 5 | ≤ 8 | 192 / 4 | 196 |
  | 5 | ≤ 10 | 400 / 5 | 405 |
  | 7 | ≤ 5 | 76 / 4 | 80 |
  | 7 | ≤ 6 | 171 / 4 | 175 |
  | 9 | ≤ 4 | 41 / 4 | 45 |
  | 9 | ≤ 5 | 135 / 5 | 140 |
  | 11 | ≤ 3 | 7 / 5 | 12 |

  This reproduces the README counts (4, 4, 4, 5 of 196, 80, 45, 12).

## Part 2: a3bool

### §3.1–§3.3

- **§3.1.** I rederived each hypothesis under the shift h = h′ + J − 1:
  - (T) holds because {u_1} = [0, J−1].
  - (P) holds because h + δ = e + 2J − 1.
  - (O)-top holds because h ≥ J > u_1.
  - (K) holds after shifting by J − 1.
  - (B) and (O)-bottom are the conditions of the bottom puzzle.

  The parity computation is right: ΣH′ = J², Σ t·h′ = J² + Δ, and the leaf lengths sum to J(J+1)/2.
- **§3.2.** Recomputed: Σb = 9J²/2 + 3J/2 − J(2J+1) + J(J−1)/2 − J² − (J² − 1) = J² + 1.
- **§3.3.** Both identities were recomputed, including the term Σ_TT h − Σ_BB h, which comes from Σ h(2 − t) = Σh + Σ_BB h − Σ_TT h.

### §3.4

- **Bullet 1** follows from §3.3. The converse uses only that the u_1 are distinct and nonnegative.
- **Bullet 2.** Σ(h + lb) = Σ[3J, 4J−1] gives Σlb = Σ[J+1, 2J], so lb = [J+1, 2J] and {b_2} = [1, J].
  - *Repair:* delete lb. What remains is a q = 1 core with every leaf on top: T = 3J, B = J, s = J, K = 3J, (P) unchanged, (O) h > u_1.
  - Prop 22.3 then gives J ≡ 0, 1 (mod 8).
- **Bullet 3.** It cites "a max-co-length argument", but none is written, and the sum identity alone gives only g ≥ (J+3)/2.
  - *Repair:* call it an Observation.
  - The report's own solver gives INF for J = 9..21, skipping some g by a congruence.
  - My CP-SAT model (`ee_lbcopy.py`), with every g ∈ [1, J+1] and none skipped, gives INF for all g ≠ J+1 at J = 4..9, and SAT only at g = J+1, for J = 8 and 9.

### Stored cores (`ee_a3.py`)

All 12 + 15 cores (J = 8..40) satisfy (T), (B), (S), (K), (P) and (O) of Lemma 22.1:
- J = 38: T = 114, B = 76, s = 38, K = 152.
- J = 40: T = 120, B = 80, s = 40, K = 160.

The placements of S(J,3,M) for M = 2..60 pass the tree definition: 27 × 59 = 1,593 trees, 0 failures.

The structure claims also check:
- **Every core:** {u_1} = [0, J−1], the shifted top is a valid generalised A = 2 top, and Δ has the parity of §3.1.
- **Hook cores, top:** exactly the README's Family 3 (J ≡ 3 mod 4) or Family 4 (J ≡ 2 mod 4). I re-implemented both from the tables and checked them as Theorem 20.6/20.7 data.
- **Hook cores, Σb_2:** equals J² + 1 for all 12. For J = 38 it is 1,445.

### Negative controls (`ee_negctl.py`)

- 1,062 of 1,062 one-point perturbations of the A = 3 cores were rejected by the hypotheses.
- Of 1,350 random label swaps in A = 3 trees, 1,337 were rejected. The 13 accepted swaps exchange two leaves of the same hub, which gives an identical edge set; I verified this separately.
- A wrong hub-size request was rejected.

### Also checked (`ee_consec.py`)

The solver half of §3.4 bullet 1 was confirmed with my own model: TB cores with {u_1} = [0, J−1] are INF for J = 4..9, with or without forcing lb = b_2 + 1.

## Files

All in `/home/user/graceful/src/attack2/referee_gadget_EE/`:
- `ee_lib.py`: tree checker, Theorem 22.8 core, deal
- `ee_gadgets.py`
- `ee_thmB.py`, `ee_thmB_more.py`
- `ee_exact.py` and `ee_exact_big.log`
- `ee_jmtest.py`
- `ee_thmC.py`
- `ee_a3.py`
- `ee_negctl.py`
- `ee_lbcopy.py`
- `ee_consec.py`

Each runs in seconds, except `ee_exact.py big` (about 1 minute) and `ee_consec.py` at J = 9 (a few minutes).
