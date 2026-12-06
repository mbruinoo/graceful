<!-- Helper hand-back, saved verbatim by the coordinator. -->

# bp3 report: structured attack on BP_J (a3bool REPORT §4)

The harness refused to write REPORT.md, so this message is the report. No other repo file was touched and nothing was committed. All files are in /home/user/graceful/src/attack2/explore/bp3/.

## Result

**No formula for BP_J was found on any residue class.** That goal is not met.

What I got instead: two thirds of BP_J now have explicit formulas for every hooked J (J ≡ 2, 3 mod 4). What is left is one clean puzzle. The solver handles it well beyond a3bool's range, up to J = 71.

1. **Lemma A, displacement form (argument written, not refereed).** Impose the x2 pin {b − w} = S' := [1,J−1] ∪ {J+1}. Then BP_J is equivalent to (I) + (II):
   * **(I)** The map φ(x) = x + t(x) is a bijection [1,2J] → M = {0} ∪ [2,2J].
     - t(x) = h' − J is the shift of the hub part containing x.
     - Each t ∈ T∖{0,1} occurs twice, t = 0 three times (hub J, BB) and t = 1 once (hub J+1, TT).
     - The fibre of t is the bottom part of hub J+t; its minimum is b and the other cells are the leaves.
   * **(II)** The set B of fibre minima equals {s + w} for bijections s ↔ S' and w ↔ W = [0, J−1].

   Proof: the pin uses up S'. So {b+h'} ∪ {ℓ+h'} must be [1,3J] ∖ S' = {J} ∪ [J+2,3J]. Subtract J. Each step is reversible. As a sum check, ΣB = J² + 1.
   - `bp.check_bp` checks BP_J literally.
   - `bp.to_core` converts a solution to an a3bool A = 3 core.

2. **Lemma B, zigzag matching (argument written, not refereed).** Let B0 = {1, 3, 6} ∪ {odd b : 7 ≤ b ≤ 2J−1}. Then (II) holds for B0 by this explicit map b → (s, w):
   * **J = 2k+1, k ≥ 2:**
     - 1 → (1,0); 3 → (2,1); 6 → (4,2)
     - 4m+3 → (2m+1, 2m+2) for 1 ≤ m ≤ k−1
     - 4m+1 → (2m+2, 2m−1) for 2 ≤ m ≤ k
     - Check: the s-values are {1,2,4} ∪ {3,…,2k−1} ∪ {6,…,2k+2} = S', and the w-values are {0,1,2} ∪ {4,…,2k} ∪ {3,…,2k−1} = [0,2k].
   * **J = 2k, k ≥ 3:**
     - 1 → (1,0); 3 → (2,1); 6 → (3,3)
     - 4m+3 → (2m+3, 2m) for 1 ≤ m ≤ k−1
     - 4m+1 → (2m, 2m+1) for 2 ≤ m ≤ k−1
     - Check: the s-values are {1,2,3} ∪ {5,…,2k+1} ∪ {4,…,2k−2} = S', and the w-values are {0,1,3} ∪ {2,…,2k−2} ∪ {5,…,2k−1} = [0,2k−1].
   * Implemented as `bq.w0`. Checked by program for J = 10..79, and used inside every certificate.

3. **B0 forces the start of the bottom (argument written, not refereed).** If the minima are B0, then 2, 4 and 5 are leaves. 2 can only join 1. The part of 1 cannot be the 3-cell t = 0 part, because 1 + 0 = 1 ∉ M. So the part of 1 is (1,2). Then 4 and 5 join 3, and a 3-cell part has t = 0, so P = {3,4,5} has shift 0.

4. **DCC pairing, the best structured family.** Scan B0 upwards. After P, one pair (6,·) is carried open. Each even cell x ≥ 8 closes either the newest open pair (D) or the carried pair (C). Q, the single cell of shift 1, is put at 2J−1.
   * The periodic string "DCC" with offset 2 (`chain2.mkpairs("DCC",2)`) gives (1,2), P, (6,8), and for m ≥ 1:
     - D_m = (6m+3, 6m+4)
     - L_m = (6m+1, 6m+6)
     - S_m = (6m+5, 6m+8)
   * When J ≡ 2, 5 mod 6 there is one irregular end pair, e.g. (25,28) at J = 14 and (43,46) at J = 23.
   * The bottom pairing and (II) are then fixed by formula. Only this remains:

   > **Residual puzzle R_J (rainbow translation tiling).** Give the J−2 fixed pairs pairwise distinct shifts from T ∖ {0,1}, so that the translated pairs tile {0,2} ∪ [6, 2J−1] exactly.

   Every solution of R_J gives a BP_J solution, and so an A = 3 core.

## Evidence (Observation)

**R_J under DCC:**
* Solvable, with cores verified, for every hooked J from 14 to 63, and for J = 67 and 71. That is 28 values: 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 55, 58, 59, 62, 63, 67, 71.
* Infeasible (CP-SAT) at J = 10 and 11. BP_J itself is infeasible at J = 11, which matches a3bool.
* Timeouts at 600 s (unknown): J = 66, 70, 74, 75.

**Solve times:**
* Under 30 s up to J = 55, except J = 54 at 130 s.
* J = 58: 344 s; 59: 15 s; 62: 83 s; 63: 67 s; 67: 200 s; 71: 346 s.

**Verification.** Every core in `certs_dcc.jsonl` (28 lines, 60 KB, a3bool core format) passes all of these, for M = 2..14:
* `coord_core.ok`
* `treecheck.check`
* the new independent checker `mycheck.check`, which checks labels, lengths, shape and growth order. It accepts all 12 cores in a3bool/certs_hook.jsonl and rejects a perturbed core.

`verify.is_hook` also passes for every core.

**What this adds over a3bool (solved to 38/40, with gaps).**
* New cores: J = 31, 34, 39 and 42, which were timeouts there, and every hooked J from 43 to 63, plus 67 and 71.
* Through Lemma 22.1 and Theorem 20.8, these give S(J,3,M) a centre-0 growth placement *for these individual J*, M ≥ 2. That conclusion inherits the status of those two results. It is not a residue-class result.

**Unstructured displacement model (m2.py, Observation).** Much faster than the a3bool Boolean model.
* Times: J = 27 in 0.8 s; 31 in 2 s; 34 in 23 s; 35 in 4 s; 38 in 55 s; 39 in 10 s; 42 in 20 s; 43 in 39 s; 46 in 35 s; 47 in 74 s.
* J = 50 and 51 timed out at 120 s.
* Those solutions were not saved. `certs.py` regenerates them.

**B0-pinned, unstructured (Observation).** SAT at J = 10, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 35, 39, 43, 47, 51, 55; J = 55 took 105 s.

**Other decision strings** (chain2.py, J = 18..31, 20 s each):

| pattern | result |
|---|---|
| DCC, offset 2 | SAT at every J tested |
| DDC, offset 1 | SAT for J = 19..31; INF at J = 18 |
| DC | INF everywhere |
| full chain (2i+1, 2i+4), chain.py | INF for every hooked J in 10..39 |

**No formula for the shifts.** The DCC shift rows look irregular. For example, at J = 27:
* D: 6 −2 10 −9 11 12 2 −10
* L: 5 −7 3 −5 −3 −8 −13 −11
* S: −4 4 13 8 −12 9 −1

`dccaff.py` maximised affine runs per class at J = 43 and 55 and found only short runs.

## Dead ends

INF means proved infeasible by CP-SAT, for that restricted model and those parameters only. TO means unknown.

| restriction | J | outcome |
|---|---|---|
| Riffle domino skeleton, halving sheets, window w = 6 (riffle.py) | 99, 131 | INF |
| Riffle + (II), windows at all 5 anchors (riffle2.py) | 131, 135, 139 | INF |
| DC/C/D reflected quarters + B0 (qpat.py, bq.py) | 67 | INF for all offsets in [−3,3]⁴ |
| DC riffle + B0 (dcriffle.py) | 131 | INF for all 91 offset triples |
| Sheet and halving→quarter skeletons (sheets.py, qhalf.py) | 131 | every layout fails the parity/flow filter below |
| Chain quarters + (II) (quart.py, qrun.py) | 131 | 2 candidates INF at 600 s; 2 TO at 40 s (unsettled) |
| Affine-periodic shifts (m2.py) | 67, 75, 83 | TO at 200 s |
| Affine runs inside DCC (dccaff.py) | 43, 55 | no structure |

**Obstruction (argument sketch only, not written in full).** Consider a skeleton whose free cells sit in windows at the anchors 0, k, 2k, 3k, 4k, with B = B0.
* **Anchor flow.** The number of cells sent from domain window d to image window i must be even. The exceptions are (0,0), which contains P, and Q's window.
* **Image parity.** An odd-gap pair has one even and one odd image. So the (even − odd) imbalance of the free images must be: −1 at window 0 (from P), +1 at Q's window, and +2 from the (6,8) fibre at window 0 or 1.
* **Conclusion.** Every halving or quarter layout tested instead leaves the pattern (2, −1, 1, −1, 1), which is not allowed. Halving-sheet pictures therefore cannot be repaired by local windows.

## What would finish the job

A shift rule for R_J on one class, for example J ≡ 3 mod 4. Two directions not yet tried:
* each of the D, L and S classes moves by an affine map of slope −2 on two halves, with cuts placed off the anchors;
* the image of each class is pinned to a single parity class.

## Files (all in /home/user/graceful/src/attack2/explore/bp3/)

**Main pipeline**
* `bp.py`: displacement form, `check_bp`, `to_core`, `match_B`.
* `bq.py`: `B0`, `w0` (Lemma B), and the B0-pinned solve.
* `chain.py`: R_J solver for fixed pairs.
* `chain2.py`: pairings from decision strings.
* `dcc.py`: DCC classes and shift rows.
* `dccrun.py`: main runner. Usage: `python3 dccrun.py 58,59 600 certs_dcc.jsonl`.
* `certs.py`: `verify_core`, which runs three checkers plus the hook check.
* `mycheck.py`: the independent checker.
* `certs_dcc.jsonl`: 28 verified cores.
* `dcc_big.log`: the J = 58..75 run.

**Models**
* `m1.py`, `m2.py`, `win.py`, `winB.py`, `b0run.py`. `b0run.py` was written but never run.

**Dead-end scripts**
* `riffle.py`, `riffle2.py`, `g3.py`, `g4.py`, `freeanch.py`, `transport.py`, `quart.py`, `qrun.py`, `qsum.py`, `qpat.py`, `sheets.py`, `qhalf.py`, `flow.py`, `flow2.py`, `dcriffle.py`, `e_odd.py`, `e_odd3.py`, `pairs.py`, `refl.py`, `dccaff.py`.

**Data**
* `dccaff_43.json`, `dccaff_55.json`, `win_67_6_0.json`.

All files are under 100 KB.
