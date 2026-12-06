<!-- Helper hand-back, saved verbatim by the coordinator. -->

# A = 3 cores (a3bool): the top half is the A = 2 hub-set rule; what is left is a bottom puzzle; first cores at J = 38 and 40

I did not find a formula for A = 3 cores on any infinite class of J. What I found is a reduction: the top half of a core is exactly the A = 2 hub-set data of Theorems 20.6–20.8, so all that is left open is a bottom puzzle, BP_J. The computer solved that puzzle at J = 38 and J = 40, the first A = 3 cores beyond the README's J = 4..37 (Corollary 22.2). J = 38 is one of its two timeouts.

My arguments are **argument written, not refereed**. Computer results are Observations. "INF" means the SAT solver proved the instance unsatisfiable; "TO" means it timed out and nothing is known.

**I could not write `REPORT.md`.** The harness refused the file ("subagents should return findings as text"), so this message is the report. You can save it to `src/attack2/explore/a3bool/REPORT.md` verbatim. Everything else is only in `src/attack2/explore/a3bool/`; nothing outside it was edited and nothing was committed.

## 1. Findings

1. **Top-layer lemma (§3.1, argument written).** Take an A = 3, q = 2, s = J core with first co-lengths {u_1} = [0, J−1]. Shift its hubs and top leaves down by J−1, and you get an A = 2 hub-set top in which each hub has 0, 1 or 2 first leaves. The converse holds. So the top of such a core is exactly Theorem 20.6/20.7-type data, and only the bottom is open.

2. **Hook skeleton (§3.2, argument written).** This covers J ≡ 3 (mod 4) with J ≥ 7 and J ≡ 2 (mod 4) with J ≥ 10. Put Theorem 20.8's explicit hooked Family 3 or 4 on top. Then (T), (S), (P) and the top half of (O) hold automatically. A core exists if and only if the bottom puzzle BP_J (§4) has a solution, and BP_J has no free top data left.

3. **Computer solutions of BP_J (Observation).**
   - SAT at J = 10, 14, 15, 18, 19, 22, 23, 26, 27, 30, 35, 38.
   - INF at J = 7, and at J = 11 under the extra pin x_2 ∈ [J, 2J−2] ∪ {2J}.
   - TO at J = 11 without the pin (300 s), J = 31, 34 (900 s), J = 39, 42 (1800 s).
   - J = 43 was not run; I killed the job.
   - **J = 38 is new** (found in 1601 s); Corollary 22.2 lists it as a timeout.
   - Every core was checked by two programs for M = 2..8: `treecheck.py`, written here from the tree definition, and `stems3/coord_core.ok`. `verify.py` also confirms that each core's top is exactly the shifted Theorem 20.8 family.
   - Certificates: `certs_hook.jsonl` (12 cores).

4. **The same split works for J ≡ 0, 1 (mod 4), but needs several hooks (Observation).** With {u_1} = [0, J−1] and leaf sides free, cores exist for:
   - SAT: J = 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 29, 32, 33, 36, 40.
   - TO at 900 s: J = 28, 37, 41.
   - **J = 40 is new** (785 s), and was verified the same way. Certificates: `certs_u0.jsonl` (15 cores).
   - The top of each one is a *multi-hooked* A = 2 rule: several hubs carry two top leaves and the same number carry none. For example, at J = 8 the hubs with two top leaves are {8, 11} and the hubs with none are {7, 12} (A = 2 coordinates).
   - The plain Theorem 20.6 top, with no hooks, cannot be used here: it forces every bottom pair to be consecutive (§3.4), and that is INF at J = 8, 9.

5. **Pure SAT on the Boolean model is roughly 10× faster than CP-SAT on the same model.**
   - Unstructured TB cores with kissat: J = 16 in 1.4 s, J = 24 in 3.9 s. CP-SAT takes 13 s at J = 16 and times out at 120 s at J = 24.
   - With the hook skeleton, kissat reaches J = 27 in 208 s, J = 35 in 260 s and J = 38 in 27 min.

**Largest J solved: 40** (u_1 = [0, J−1], sides free) and **38** (hook skeleton). Both are beyond 37.

**Suggested README consequence (not made — your decision).** By Lemma 22.1, S(J,3,M) has a growth placement with the centre at 0 for every M ≥ 2 at J = 38 and J = 40. That is "Proved, given computer-found cores" in the style of Corollary 22.2. Before stating it, the cores need the usual referee re-check, and the coordinator's checks for M up to 100. I checked M = 2..8 with two programs.

**Why it matters.** The A = 3 search now has a fixed, explicit, proved top half, and the open part is the single puzzle BP_J, stated in A = 2 coordinates like P(k). A formula for BP_J on one residue class would give A = 3 cores for every J in that class, via Lemma 22.1 and Theorem 20.8.

## 2. Setting (README Lemma 22.1, A = 3, q = 2, s = J)

Each stem has path coordinates c_1 = u_1 (top), c_2 = b_2 (bottom), c_3 = h (top hub), and two core leaves: top lt and bottom lb. T = 3J, B = 2J, K = 4J. The hypotheses are:

- (T) the top coordinates are [0, 3J−1].
- (B) the bottom coordinates are [1, 2J].
- (S) the same-side lengths |h − lt| are [1, J].
- (K) the co-lengths u_1, u_1+b_2, b_2+h, h+lb are [0, 4J−1]. Call these x_1..x_4.
- (P) δ = [J+1, 2J], and h + δ = [3J, 4J−1].
- (O) h > u_1 and lb > b_2.

A stem is TB if it has one top and one bottom leaf, TT if both leaves are on top, and BB if both are at the bottom.

## 3. Arguments (argument written, not refereed)

### 3.1 Top-layer lemma

**Claim.** The following two kinds of data correspond one to one:

- (a) an A = 3, q = 2, s = J core with {u_1} = [0, J−1];
- (b) a *generalised A = 2 top* together with a solution of its bottom puzzle.

A generalised A = 2 top consists of:

- a hub set H' ⊂ [1, 2J] with |H'| = J;
- a slot bijection e: H' → [J+1, 2J] such that d = e − h' takes each value 1..J once;
- leaf counts t(h') ∈ {0, 1, 2} with Σt = J;
- the cells [1, 2J] \ H' assigned as leaves, t(h') of them to hub h', with lengths |h' − f| equal to 1..J, each once.

The bottom puzzle for that top asks for:

- a bijection u: H' → [0, J−1];
- a value b(h') for each hub;
- bottom-leaf sets L(h') with |L(h')| = 2 − t(h');

such that

- {b} ∪ ⋃L = [1, 2J];
- every ℓ ∈ L(h') satisfies ℓ > b(h');
- {u + b} ∪ {b + h' + J − 1} ∪ {h' + J − 1 + ℓ} = [J, 4J−1], with no value repeated.

The translation between (a) and (b) is: hub h = h' + J − 1, top leaves f + J − 1, δ = J + d(h').

**Proof.**

- (T): since {u_1} = [0, J−1], (T) says exactly that hubs and top leaves fill [J, 3J−1], i.e. [1, 2J] after the shift. Hubs and leaves are disjoint, so the leaves fill [1, 2J] \ H'.
- (S) is unchanged by the shift.
- (P): δ ∈ [J+1, 2J] is the same as d = δ − J ∈ [1, J]. Also h + δ = h' + J − 1 + J + d = e + 2J − 1. So h + δ = [3J, 4J−1] if and only if e = [J+1, 2J].
- (O)-top holds automatically: h ≥ J > u_1.
- (K): the co-lengths x_1 = u_1 already fill [0, J−1], so (K) is exactly the last condition of the bottom puzzle.
- (B) and (O)-bottom are the first two conditions of the bottom puzzle. ∎

Theorem 20.6 is the case t ≡ 1. Theorem 20.7 is the case t(J) = 0, t(J+1) = 2, t = 1 elsewhere, with its two pinned slots.

**Parity of the top.** Let Δ = Σ_{t=2} h' − Σ_{t=0} h'. Then Δ ≡ J(J−1)/2 (mod 2).

*Proof.*

- ΣH' = Σe − Σd = J².
- The leaves sum to J(2J+1) − J².
- Σ t·h' = J² + Δ.
- The leaf lengths sum to J(J+1)/2. Modulo 2 this equals Σ(h' + f) = J² + Δ + J(2J+1) − J².
- So Δ ≡ J(J+1)/2 − J ≡ J(J−1)/2 (mod 2). ∎

Hence J ≡ 2, 3 (mod 4) needs an odd Δ; the Theorem 20.7 hook has Δ = 1. J ≡ 0, 1 (mod 4) needs an even Δ.

### 3.2 Hook skeleton

Apply §3.1 to Theorem 20.8, Family 3 (J ≡ 3 mod 4, J ≥ 7) or Family 4 (J ≡ 2 mod 4, J ≥ 10):

- A = 2 hub J becomes a BB stem with δ = J + 1.
- A = 2 hub J + 1 becomes a TT stem with δ = 2J − 1.
- Every other hub becomes a TB stem.

So a core exists if and only if BP_J is solvable. The top is fully explicit; `hook.py:top_pins` builds it from `allJ/coord_allj.fam`.

BP_J forces Σb = J² + 1.

*Proof.* Sum the target [1, 3J] of the form in §4, using Σ(b + ℓ) = J(2J+1), Σw = J(J−1)/2, and the fact that the hubs counted with multiplicity 2 − t sum to J² − 1. ∎

### 3.3 Sum identities

Sum (K), and use (P) (Σh = 2J² − J) and (B) (Σb_2 + Σlb = J(2J+1)). For TB stems this gives:

- 2Σu_1 + Σb_2 = 2J² − J;
- Σ(lb − b_2) = 4Σu_1 − 2J² + 3J.

With TT and BB stems allowed, the first becomes 2Σu_1 + Σb_2 = 2J² − J + Σ_TT h − Σ_BB h.

### 3.4 Consequences

- **TB with {u_1} = [0, J−1] forces every bottom pair to be consecutive.** Σu_1 is then minimal, so Σ(lb − b_2) = J, and with each difference ≥ 1 this gives lb = b_2 + 1 on every stem. The converse also holds. So a plain Theorem 20.6 top leaves a bottom puzzle with only consecutive pairs, and that is INF at J = 8 (7.5 s) and J = 9 (112 s).
- **x_4 = [3J, 4J−1] forces {b_2} = [1, J], and then J ≡ 0, 1 (mod 8).** This is the a3family regime; not pursued.
- **Bottom leaves copying the δ order, lb_i = g + i, are possible only for g = J + 1.** The proof is a max-co-length argument. The solver agrees: every other g is INF for J = 9..21; g = J+1 is SAT at J = 9, 16, 17, 24.

## 4. The residual puzzle BP_J (exact statement)

Take J ≡ 2 (mod 4) with J ≥ 10, or J ≡ 3 (mod 4) with J ≥ 7. Take H', d and the first leaves from Theorem 20.8 Family 4 or 3. Write w = J − 1 − u_1.

**Find**

- a bijection w: H' → [0, J−1];
- a value b(h') ∈ [1, 2J] for each hub;
- bottom-leaf sets L(h') with |L(J)| = 2, |L(J+1)| = 0, and |L(h')| = 1 for every other hub;

**such that**

- {b} ∪ ⋃L = [1, 2J];
- every ℓ ∈ L(h') satisfies ℓ > b(h');
- {b − w} ∪ {b + h'} ∪ {ℓ + h'} = [1, 3J]. This is the (K) layer shifted down by J − 1.

### What the solutions look like

To see one: `python3 showbp.py sol/hook2_x2_J26.json`.

- The values b − w lie in [1, J−1] ∪ {J+1}. This is the pin x_2 ∈ [J, 2J−2] ∪ {2J}; it lost no solution at J = 10, 14, 15, 18, 19, 22, 23, 26.
- b ≈ 2w + 1.
- Bottom pairs mostly have gap ℓ − b = 1 to 3, with some larger. At J = 26 the gaps go up to 6, and only 5 of 24 TB stems have gap 1.
- So BP_J is a Skolem/Langford-type sum-tiling problem.

### What does not solve BP_J (all on the hook skeleton)

| Restriction | Result |
|---|---|
| Every TB pair has gap 1 | INF at J = 10, 11, 14; also INF with the x_2 pin at J = 10, 14, 18 |
| Gaps in {1, 2} | INF at J = 10, 11 (with pin); INF at J = 10 (without pin) |
| Gaps in {1, 2, 3} | SAT at J = 10; INF at J = 11 (with pin) |
| Small sums exactly b − w = [1, J] | INF at J = 10; TO at 240 s for J = 11, 14, 15, 18, 19 |
| Many TB stems with gap 1 | At J = 14, at most 10 of the 12 TB stems (11 is INF). At J = 15, at least 7 is SAT; 8 or more was not settled. |
| Affine runs in hub order (blocks 9 and 8), J = 19 | All TO at 15 s; uninformative |

So a formula has to use gaps of at least 3 and some long pairs.

## 5. Other computer results (Observations)

These are TB unless marked otherwise.

| Test | Result |
|---|---|
| Split: x_1, x_2 < 2J ≤ x_3, x_4 | SAT at J = 8..14, 16, 18, 20, 24 (J = 24 in 8.7 s). It makes h > u_1 and x_2 < x_3 automatic and is sum-consistent for every J, but no formula came from it. |
| Split + {u_1} = [0, J] \ {y} | J = 8: SAT for y = 2, 4, 6; INF for y = 0, 8. J = 9: SAT for y = 1, 3, 5, 7. |
| Hubs form the interval [(3J−1)/2, (5J−3)/2] | SAT at J = 9, 11, 13, with and without the split |
| U = [0, a−1] ∪ {a+1, a+3, …} | SAT for every a tested, J = 10..12 |
| U = [0, J−2] ∪ {J} | SAT at J = 14 |
| Hubs in arithmetic progression 3J−2−2i, with lb = g + i | INF for every J tested, 9..21 |
| {u_1} = [1, J], [2, J+1] or [3, J+2] | INF at J = 8 |
| Affine runs of length 6 in δ order, slopes ±1, ±2, J = 12 | Runs starting at the low end: all INF. At the high end: 4 TO, the rest INF. |
| L long stems (gap 3) plus nested pairs, J = 12 | L = 4, 6 INF; L = 2 TO at 60 s |

**Unstructured TB speed with kissat:** J = 10 in 0.4 s, 16 in 1.4 s, 20 in 21 s, 21 in 3.9 s, 24 in 3.9 s. J = 32 had not finished after 5 min and was killed.

## 6. Suggested next steps

1. **A formula for BP_J on one residue class.** Fix the pairing as b = 2w + 1 + ε with a few exceptions; what remains is an A = 2-style tiling of the hub sums.
2. **J ≡ 0, 1 (mod 4).** Build by hand a double-hooked A = 2 family (two TT hubs, two BB hubs, Δ even) in the style of Theorem 20.8, then treat its bottom puzzle as above.

## Files

All in `src/attack2/explore/a3bool/` (about 600 KB in total; every log is under 2 KB):

- `bmodel.py`: Boolean model with CNF and CP-SAT back ends; kissat runs in a child process so it can be killed on timeout.
- `treecheck.py`: independent checker from the tree definition. It passes all 34 stored `certs_A3` cores and rejects a perturbed core.
- `verify.py`: runs both checkers for M = 2..8 and checks the hook top.
- Hook runs: `hook.py`, `hook2.py`, `hook3.py`.
- Free-side runs: `u0free.py`.
- Display: `showbp.py`, `show.py`.
- Experiments: `exp*.py`, `e12.py`, `maxe1.py`, `runs.py`, `hrun.py`, with their logs (`*.log`).
- Solutions: `sol/`.
- Verified cores: `certs_hook.jsonl` (J = 10, 14, 15, 18, 19, 22, 23, 26, 27, 30, 35, 38) and `certs_u0.jsonl` (J = 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 29, 32, 33, 36, 40).

To reproduce J = 38: `python3 hook2.py 38 1800 x2` (about 27 min), then `python3 verify.py certs_hook.jsonl`.

All background jobs have been stopped.
