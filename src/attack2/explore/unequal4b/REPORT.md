<!-- Helper hand-back, saved verbatim by the coordinator. -->

# unequal4b: one odd multiplicity on the A = 4 core reduces to three gadget families

The harness would not let me write `REPORT.md`, so the report is below. All files are in `/home/user/graceful/src/attack2/explore/unequal4b/`. Nothing outside that directory was edited and nothing was committed.

## What was found

1. **Conjecture U.9 reduces to three families of small "gadget" permutations** (Theorem B). For odd J = 2k+1 ≥ 5, a size vector with exactly one odd multiplicity is reached by the Theorem 22.8 core whenever the gadgets T(a,b), W(a,b,c) and L(b,c) exist with entries ≤ k. Everything outside the gadgets is explicit: shuffles, one reversal, fixed points. Argument written, not refereed.
2. **U.9 holds for every odd J with 5 ≤ J ≤ 33.** `gadgets_16.jsonl.gz` (44 KB) holds a certificate for all 935 gadgets with entries ≤ 16, with 0 failures, each checked by sorting its jumps. With Theorem B this gives U.9 for k ≤ 16. It is computer-assisted: the gadgets were found by search and there is no uniform formula. Every assembled tree was also checked by an independent tree checker (§5). Argument written, not refereed.
3. **For all odd J, U.9 now follows from Conjecture G**, which says the gadgets exist for every parameter. A halving lemma reduces any all-even gadget to one with half the entries. No uniform construction was found.
4. **Several odd multiplicities (Goal 2), Observation.** In the exact ranges J=5 (sizes ≤ 8), J=7 (≤ 5) and J=9 (≤ 4), a vector is reached iff some arrangement has zero moment Σh·e_h = 0, with 5 + 4 + 3 listed exceptions. Theorem C is a proved sufficient rule, but it covers only 33 of the 160 reached vectors at J=5.
5. **Other cores (Goal 3), Observation.** The stored q=1 cores reach every tested (α) and (β) for J=5..13, except α=(3^{J−1},2) at J=5, 9, 13. The consecutive-shift q=2 cores reach all tested (α) and (β) at J=5, 7.

The arguments are "argument written, not refereed". U.9 for all J remains a **Conjecture**.

## 1. Setting and reformulation

The setup is S(J,4,(M_i)) with J=2k+1, the Thm 22.8 core and the deal lemma (Lemma 22.17). Hub j has half-shift h = j−k ∈ [−k,k].

- **Reachability.** An arrangement is reached iff the multiset with h taken e_h = M_h−2 times is in 𝒮.
- **𝒮.** The multisets that split into two jump multisets (JMs) whose sizes differ by at most 1. By the parity split (22.18a), X ∈ 𝒮 ⇔ 2X is a JM.
- **Closure.** JMs, and hence 𝒮, are closed under ⊎: concatenate the permutations on consecutive intervals.

Notation:
- P_b = {±1..±b}. It is a JM via the shuffle x ↦ 2x (x ≤ b), x ↦ 2x−2b−1 on [1,2b].
- R_n is the reversal of [1,n], with jumps n−1, n−3, …, −(n−1).
- Q(O) = ⨄_{b∈O} P_b, and X(O,z) = Q(O) ⊎ z·{0}.

**Lemma A (profile, proved).**
- Let c be the size with odd multiplicity and z = c−2.
- Let the other sizes form pairs p_1 ≥ … ≥ p_k. Set f_a = p_a−2, f_{k+1} = 0, and Δ_b = f_b−f_{b+1} ≥ 0.
- Let O be the multiset with b repeated Δ_b times.

Put c on the middle hub and the pair p_a on hubs ±a. The resulting multiset is exactly X(O,z), because ±a then occurs f_a = Σ_{b≥a} Δ_b times.

U.9 says the vector is reached unless z = 0 and either |O| = 1 (case α) or O = {1^odd} (case β). Impossibility of (α) and (β) over all arrangements is Prop U.8. `verify.py` re-decides it exactly for J = 5, 7, 9.

## 2. Theorem B (reduction)

**Gadgets.** O is a gadget if 2Q(O) is a JM, equivalently Q(O) ∈ 𝒮. The three families:
- T(a,b) = {a,b} with a < b;
- W(a,b,c) = {a,b,c} with a < b < c;
- L(b,c) = {b,c,c} with (b,c) ≠ (1,1), and b = c allowed.

**Theorem B.** Let k ≥ 2. If every T, W and L with entries ≤ k is a gadget, then for J = 2k+1 every vector with sizes ≥ 2 and exactly one odd multiplicity is reached, except (α) and (β).

*Proof.* We show 2X(O,z) is a JM when (z,O) is not excluded. Write O = O_pairs ⊎ O′, where O′ = {b : Δ_b odd} and O_pairs holds ⌊Δ_b/2⌋ copies of {b,b}. Each piece below is a JM, and their ⊎ is 2X(O,z).
- **A pair {b,b}.** 2P_b ⊎ 2P_b: interleave two shuffles, one on odd positions (2i−1 ↦ 2ρ(i)−1) and one on even positions (2i ↦ 2ρ(i)).
- **|O′| ≥ 2.** O′ has distinct elements. Split it into 2-blocks plus at most one 3-block. Each block is a T or a W.
- **|O′| = {b} and z ≥ 1.** Use the window 2(P_b ⊎ {0}) = {2b, 2b−2, …, −2b}, which is the JM of R_{2b+1}. This uses one zero.
- **|O′| = {b} and z = 0.** Take one pair {c,c} from O_pairs with (b,c) ≠ (1,1) and use L(b,c). Such a c is missing only when:
  - O_pairs is empty, so |O| = 1 (α); or
  - b = 1 and every pair is {1,1}, so O = {1^odd} (β).
- **Remaining zeros.** Fixed points.

All entries are ≤ k. ∎

`assemble.py` implements this proof directly. The only search is in the gadget certificates.

**Corollary B′.** U.9 holds for 5 ≤ J ≤ 33, using the 935 certificates (computer-assisted).

**Conjecture G.** All T, W and L are gadgets. Evidence: every one with entries ≤ 16.

## 3. Lemmas

- **Halving lemma (proved).** If every element of O is even, then Q(O/2) ∈ 𝒮 ⇒ Q(O) ∈ 𝒮.
  *Proof.* P_{2c} = {±1, ±3, …, ±(2c−1)} ⊎ 2P_c, and the odd part is the JM of R_{2c}. So Q(O) splits into Y_1 = ⨄R_{2c}, which is a JM, and Y_2 = 2Q(O/2), which is a JM iff Q(O/2) ∈ 𝒮. Both have size Σ2c. ∎
  So T(2a,2b) ⇐ T(a,b), W(2a,2b,2c) ⇐ W(a,b,c), and L(2b,2c) ⇐ L(b,c). Conjecture G reduces to gadgets with at least one odd entry.
- **Odd lemma.** An all-odd X has 2X a JM iff X = (2A+1) ⊎ (2B−1) with A, B JMs. This is the lifting identity. It was used in searches, not in Theorem B.

## 4. Observations on JMs (not used by Theorem B)

- P_n ⊎ R_n ∈ 𝒮 for 1 ≤ n ≤ 10.
- F(p,q) = {±2..±2p} ⊎ {±1, ±3, …, ±(2q−1)} is a JM for 0 ≤ p ≤ 6 and 1 ≤ q ≤ 6 (all 42 cases).
- ±[d, d+n−1] is a JM iff n ≥ 2d−1, for d ≤ 5 and n ≤ 13.
- A multiset with every multiplicity ≤ 2 is a JM iff its sum is 0 and it satisfies majorization (the j largest values sum to at most j(D−j), and the same for the smallest). Exhaustive for D ≤ 10.
- Symmetric sets ±S: the same criterion holds for n ≤ 6.

## 5. Verification (`python3 verify.py gadgets_16.jsonl.gz 400`)

Every vector with exactly one odd multiplicity in each range was built by Theorem B and checked by `check.py`. The checker tests:
- labels 0..m used once each, and lengths 1..m used once each;
- the exact tree: centre of degree J, stems of length 4, hub leaf counts as a multiset;
- growth from the centre, longest edge first, each edge bringing one new vertex.

"Agrees" means the build/exclude verdict matched the exact decision over all arrangements.

| J | sizes | built | excluded | exact comparison |
|---|---|---|---|---|
| 5 | 2..9 | 283 | 5 | agrees |
| 7 | 2..6 | 171 | 4 | agrees |
| 9 | 2..5 | 135 | 5 | agrees |
| 11 | 2..4 | 58 | 5 | not run |
| 13 | 2..4 | 78 | 6 | not run |
| 15 | 2..3 | 9 | 7 | not run |
| random odd J ≤ 33 | 2..30 | 350 | 50 | not run |

**Negative control:** 783 random one-endpoint mutations of built trees (J = 5, 7, 9, 11) were all rejected, and so was every wrong-size request.

## 6. Goals 2 and 3

**Goal 2: several odd multiplicities.** The exact search was run over all arrangements (`cover.py`). Zero moment is necessary, because jumps sum to 0.

| J | sizes | exceptions (zero moment exists, not reached) | vectors with no zero-moment arrangement |
|---|---|---|---|
| 5 | ≤ 8 (160 of 266 reached) | (8,5,3,2,2), (8,5,2,2,2), (7,6,5,2,2), (6,5,3,2,2), (4,3,2,2,2) | 101 |
| 7 | ≤ 5 | (5,4,2^5), (5,3,2^5), (4,3,3,3,2,2,2), (4,3,2^5) | 2 |
| 9 | ≤ 4 | (4,3^5,2^3), (4,3^3,2^5), (4,3,2^7) | 1 |

Observation in these ranges. Every exception is thin and contains a 2, but that the exceptions form a finite list of shapes is not established.

**Theorem C (sufficient, proved; `goal2.py`).** Write g_a = min(e_a, e_{−a}) and s_a = e_a − e_{−a}. The arrangement e is reached if all three hold:
1. g_1 ≥ … ≥ g_k;
2. the surplus {(sign s_a)·a, with multiplicity |s_a|} is a union of rotations Rot(u,v) = {u^v, (−v)^u};
3. ±1 signs can be chosen on the sizes u+v, so that together with the parity of |X_sym| they sum to at most 1 in absolute value.

*Proof.* The symmetric part X(O, e_0) splits by the odd and even positions of the Theorem B permutation; if that part is excluded, use the whole shuffles P_b instead. Rot(u,v) is the JM of x ↦ x+u (x ≤ v), x ↦ x−v on [1, u+v]. Whole pieces go to the two halves by sign, which keeps the sizes within 1. ∎

Coverage: 33 of 160 reached at J=5, 3 of 34 at J=7, 0 of 6 at J=9. All built trees pass the checker.

**Goal 3: other cores** (`g3.py`, `g3b.py`; exact, and every positive answer was built and checked). Observation:
- **q=1 cores (stems3/certs_A4.jsonl), J = 5..13:** all of (α) is reached except (3^{J−1},2) at J = 5, 9, 13. All of (β) is reached for v ≤ 11.
- **Consecutive-shift q=2 cores, J = 5, 7:** all tested (α) and (β) are reached.
- **Vectors with a size-1 hub, q=1 core:**
  - J=5, sizes 1..6: 81 of 126 reached;
  - J=7, sizes 1..4: 78 of 84;
  - J=9, sizes 1..3: 33 of 45.

## 7. Dead ends (kept)

- **Towers / shell invariant.** It needs a 4-way split of P_a ⊎ P_s into JMs of sizes (a−1, a, s, s+1). None exists for a ≤ 6, s ≤ a+5 (exhaustive). **Fails**; smallest case a = s = 1.
- **Symmetric halves (P_c | G(a,c)).** Fails for small a.
- **Flipped interval exchange (pure reversal blocks).** The 4-piece construction works only for F(1,1).
- **Piecewise-affine T certificates.** These need 4–6 pieces with slope ±3. The 5-block pattern is valid only for b ∈ {2a−2, …, 2a}; no uniform family appeared.
- **R-decomposition recursion.** Fails for odd elements, with imbalance 2·#odd.
- **N=20 gadget run.** I started it and stopped it unfinished because of time, so Corollary B′ stays at J ≤ 33. Running `python3 gadgets.py 20` would extend it to J ≤ 41.

## Files

| File | What it does |
|---|---|
| `dm.py` | Exact JM search (DFS, then CP-SAT) |
| `core.py` | Theorem 22.8 core and placement |
| `gencore.py` | Stored cores |
| `check.py` | Independent tree checker |
| `cover.py` | Exact reachability over all arrangements |
| `gadgets.py` | Writes `gadgets_N.jsonl.gz` |
| `gadgets_16.jsonl.gz` | The 935 gadget certificates |
| `assemble.py` | Theorem B construction |
| `verify.py` | §5 counts |
| `goal2.py` | Theorem C and the Goal 2 data |
| `g3.py`, `g3b.py` | Goal 3 |

Exploration scripts and `__pycache__` were deleted.

```sh
python3 gadgets.py 16
python3 verify.py gadgets_16.jsonl.gz 400
python3 goal2.py gadgets_16.jsonl.gz
python3 g3.py; python3 g3b.py
```
