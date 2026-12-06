<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee LL report: bp3 certificates and the bp3 reduction of BP_J

I found no gap in the certificates or in the arguments. Two wording repairs are needed.

The harness refused to write `REPORT.md`, so this message is the report. My scripts and their logs are in `/home/user/graceful/src/attack2/referee_bp3_LL/`. No other file was edited and nothing was committed.

### Verdicts

1. **Certificates `bp3/certs_dcc.jsonl`: no gap found.** All 28 cores pass: J = 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 55, 58, 59, 62, 63, 67, 71.
   - (i) Each passes the hypotheses (T), (B), (S), (K), (P), (O), checked literally.
   - (ii) Checked separately, each gives the right tree `S(J,3,M)` for every M = 2..60 (28 × 59 = 1,652 trees). Every check passed.
   - Every core has the hooked top of Lemma 22.22.
2. **Lemma A (displacement form): no gap found.** Both directions hold.
3. **Lemma B (zigzag matching): no gap found.** It holds for all 197 hooked J ≤ 400, including the smallest cases J = 7 and J = 10.
4. **Item 3 (B0 forces the start): no gap found.**
5. **R_J under the DCC pairing gives a BP_J solution: no gap found, but the wording needs repair.**
   - The REPORT describes the irregular end pair only by examples. Suggested wording: "When J ≡ 2, 5 (mod 6) the last pair is (2J−3, 2J). This is L_m with 6m+1 = 2J−3, cut short so that it ends at 2J. In every case the regular pairs D_m, L_m, S_m whose two cells lie in {1,2} ∪ [6, 2J−2] ∪ {2J} cover all the remaining cells exactly."
   - The REPORT's sentence "Through Lemma 22.1 and Theorem 20.8" should also cite Lemma 22.22.

### 1. Certificates (`check_certs.py`, log `check_certs.log`)

The program is written from README §22 alone; no bp3 or a3bool code is used.

- **(i) Hypotheses.**
  - Top coordinates are c1, c3 and the same-side leaves; bottom coordinates are c2 and the opposite leaves.
  - From these it computes T, B, s and K, and tests (T), (B), (S), (K), (P) and (O) as exact set equalities.
  - For every core: T = 3J, B = 2J, s = J, K = 4J.
- **(ii) Tree, for each M = 2..60.** R = M − 2. The dealt leaves sit at top coordinates c3 + δ + Jt, and a top coordinate u becomes label m − u. From the labelled edge list alone it checks:
  - the labels are exactly 0..m, with the centre at 0;
  - the edge lengths are exactly 1..m;
  - the shape: m edges, connected, centre of degree J, each stem a path of degree-2 vertices ending in a hub of degree M+1, and the hub's other neighbours all leaves;
  - growth placement: adding edges longest first, each new edge joins exactly one new vertex to the part already built.
- **Hooked top.** Every core has:
  - {c1} = [0, J−1] and s = J;
  - the Theorem 20.7 leaf counts: t(J) = 0, t(J+1) = 2, and t = 1 on every other hub;
  - H′ and e(h′) = δ − J + h′ exactly as in Theorem 20.8 Family 3 or 4. I recoded the families' hubs and slots myself. I did not compare which top leaf goes to which hub against the family tables; (S) already checks their lengths.
- **Bottom.** Every core's bottom parts are exactly the DCC pairs plus P = {3,4,5} and Q = {2J−1}, and every core satisfies the pin {b − w} = [1, J−1] ∪ {J+1}.
- **Negative controls (`negctl.py`).** I made 1,114 perturbed cores by swapping c1, c2, δ, or a bottom leaf with a c2 between two stems. The hypothesis check rejected all 1,114, and so did the tree check at M = 2..6. The two checks never disagreed.

### 2. Arguments in `bp3/REPORT.md`, line by line

**Lemma A.**
- The pin uses up S′, so {b + h′} ∪ {ℓ + h′} = [1, 3J] ∖ S′ = {J} ∪ [J+2, 3J]. Subtracting J gives M = {0} ∪ [2, 2J], with t = h′ − J.
- Part sizes are right: hub J has 3 cells (t = 0), hub J+1 has 1 cell (t = 1), and every other hub has 2. The parts partition [1, 2J], because {b} ∪ ⋃L = [1, 2J] and the sizes add up to 2J.
- "Every leaf > b" is the same as "b is the minimum of its part".
- Converse: the J parts are disjoint, so their minima are J distinct values. (II) gives a perfect matching S′ ↔ W whose sums are exactly B. Define w(h′) as the w-partner of b(h′). Then {b − w} = S′, {b + h′, ℓ + h′} = J + M, and their union is exactly [1, 3J].
- ΣB = J² + 1 is consistent.
- I also evaluated both sides literally on 34 solutions (28 from the certificates, 6 from my own solver); they agreed every time.

**Lemma B.**
- Hand check, J = 2k+1:
  - s-values: {1,2,4} ∪ odd [3, 2k−1] ∪ even [6, 2k+2] = [1, 2k] ∪ {2k+2};
  - w-values: {0,1,2} ∪ even [4, 2k] ∪ odd [3, 2k−1] = [0, 2k].
- Hand check, J = 2k:
  - s-values: {1,2,3} ∪ odd [5, 2k+1] ∪ even [4, 2k−2] = [1, 2k−1] ∪ {2k+1};
  - w-values: {0,1,3} ∪ even [2, 2k−2] ∪ odd [5, 2k−1] = [0, 2k−1].
- Cosmetic: "{3,…,2k−1}" in the REPORT means step 2; saying "odd" or "even" would be clearer.
- Code check for all 197 hooked J ≤ 400: the domain is exactly B0, |B0| = J, ΣB0 = J² + 1, the s-values are exactly S′, the w-values are exactly [0, J−1], and s + w = b throughout.
- The smallest cases, J = 7 (k = 3) and J = 10 (k = 5), lie inside the stated ranges.

**Item 3.**
- 2, 4 and 5 are leaves. 2 must join 1.
- The part of 1 cannot be the 3-cell part, because a 3-cell part has shift 0 and 1 + 0 ∉ M. So it is (1,2).
- That leaves 3 as the only possible minimum for 4 and 5, so {3,4,5} is a part with shift 0.
- A brute-force check over all ways to assign 2, 4 and 5 to minima, for every hooked J ≤ 400, leaves only {(1,2), (3,4,5)}.

**DCC pairing and R_J → BP_J.**
- The REPORT's formulas, plus the leftover pair, match my own reimplementation of the scan rule (DCC, offset 2) for all 197 hooked J ≤ 400.
- For each of those J:
  - the pairs, P and Q cover [1, 2J] exactly;
  - b < ℓ in every pair;
  - the pair minima together with {3, 2J−1} are exactly B0;
  - there are J − 2 pairs, which equals |T ∖ {0,1}|.
- The leftover cells are empty unless J ≡ 2, 5 (mod 6). Then they are exactly (2J−3, 2J), matching the examples (25,28) at J = 14 and (43,46) at J = 23. All six residues mod 6 occur among hooked J.
- The target is right: M ∖ {3, 4, 5, 2J} = {0, 2} ∪ [6, 2J−1].
- There are as many shifts as pairs, so "distinct shifts" means every shift is used once. With P at shift 0 and Q at shift 1, a solution of R_J gives (I); Lemma B gives (II); Lemma A gives BP_J; Lemmas 22.22 and 22.1 then give the tree.
- End to end (`pipeline.py`):
  - From each of the 28 certificates I took only the pair shifts, used Lemma B's w rather than the certificate's c1, and rebuilt the core from scratch. All 28 pass R_J, BP_J (literal), (I)+(II), the core hypotheses, and the tree check for M = 2..12.
  - My own exhaustive backtracking solver for R_J reports no solution at J = 7, 10 and 11. J = 7 is a new data point.
  - The same solver finds solutions at J = 14, 15, 18, 19, 22, 23 and 26, and each passes the whole chain. J = 27 timed out at 30 s.

### Files in `/home/user/graceful/src/attack2/referee_bp3_LL/`

| File | What it checks | Log |
|---|---|---|
| `check_certs.py` | hypotheses, tree, hooked top, DCC bottom | `check_certs.log` |
| `check_args.py` | Lemma B, item 3, DCC tiling up to J = 400 | `check_args.log` |
| `pipeline.py` | R_J → BP_J → core chain, plus the backtracking solver | `pipeline.log`, `solver.log` |
| `negctl.py` | negative controls | `negctl.log` |

`git status` shows nothing for this folder, so `src/attack2` may be gitignored.

Commands, run from that folder:
- `python3 check_certs.py ../explore/bp3/certs_dcc.jsonl 60` (about 5 s)
- `python3 check_args.py 400`
- `python3 pipeline.py ../explore/bp3/certs_dcc.jsonl 12 10,11,14,15,18,19,22,23 120`
- `python3 negctl.py ../explore/bp3/certs_dcc.jsonl`
