<!-- Helper hand-back, saved verbatim by the coordinator. -->

CP-SAT finds core data quickly up to about J = 37. Each certificate is a short list that can be checked by hand against the Lemma's hypotheses. Each one was also checked against the tree definition by an independent checker for M = q..100.
   - **A = 3** (core with q = 2): J = 4..37, so S(J,3,M) for every M ≥ 2.
   - **A = 4** (core with q = 1): J = 3..24 and J = 26, so S(J,4,M) for every M ≥ 1.
   - **A = 3, q = 1** (this would add M = 1): it needs J ≡ 0,1 (mod 8) (Prop. 2, argument written). Found for J = 8, 9, 16, 17.
   - **A = 5 and A = 6** (small J only): core data found and verified for A = 5 (q = 3, τ = 4) at J = 4, 5, and (q = 2, τ = 4) at J = 4. For A = 6: (q = 2, τ = 4) at J = 3, 4, and (q = 1, τ = 3) at J = 4.
3. **Status of these results.**
   - **For each listed J:** argument written (the Lemma plus a finite certificate), not refereed.
   - **"For all J":** not reached. Taken as a pattern, existence is an **Observation** for J ≤ 37 (A = 3) and J ≤ 24 (A = 4).
   - **What I could not do:** read off explicit families in J, the analogue of allJ §2. The layered ansätze that would give clean families are blocked by sum identities, and the block-template searches timed out (dead ends below).
4. **Consequence through existing reductions.** These are the longstems "opening ⟺ S(K−1,A,M) centre-0" reduction and Lemma 20.4 in its general form for stems of any length (`stems/LOG.md`). They give growth placements of S(K,3,M) for K = 5..38, M ≥ 2, and of S(K,4,M) for K = 4..25 and 27, M ≥ 1. I did not re-run the lift code on these; it is a direct application.

Not found in this repo; not checked against the literature. As graceful trees, S(J,A,M) are symmetrical trees, so their gracefulness is **Classical** (Bermond–Sotteau, as cited in README §20). The growth property is what is at stake here.

### 1. Core Lemma (argument written)

**Coordinates.** Each vertex other than the centre is either on top or at the bottom.
- A top vertex has co-label u = m − label ≥ 0. A bottom vertex has its label b ≥ 1. The centre is the bottom coordinate 0.
- Stem path c = w₀, w₁, …, w_A: w_k is on top iff k is odd. The hub w_A is on top iff A is odd.
- An edge with one end on top and one at the bottom has length m − (u + b). Call u + b its co-length.

**Data (J, A, q, τ, β with τ + β = A + q).** For each stem:
- path coordinates c₁..c_A;
- q core leaves, each on the hub's side ("same") or the other side ("opposite");
- an offset δ.

Let σJ be the number of same-side leaves and κ = A + q − σ.

**Hypotheses.**
- (T) The top coordinates are exactly [0, τJ−1].
- (B) The bottom coordinates are exactly [1, βJ].
- (S) The same-side leaf lengths |c_A − c_f| are exactly [1, σJ].
- (K) The co-lengths are exactly [0, κJ−1]. These are c_{k−1} + c_k for every path edge (with c₀ = 0) and c_A + c_f for every opposite-side leaf.
- (P) The δ's are exactly [σJ+1, σJ+J], and the values c_A + δ are exactly the first middle row: [τJ, τJ+J−1] if the hub is on top, [βJ+1, βJ+J] if it is at the bottom.
- (O) Same-side path coordinates increase along each stem (c_k > c_{k−2}), and every opposite-side leaf has c_f > c_{A−1}.

**Conclusion.** For every M ≥ q, put m = J(A+M) and R = M − q.
- A top coordinate u becomes label m − u; a bottom coordinate b becomes label b.
- Hub i gets R further leaves at coordinates c_A + δ_i + Jt, t = 0..R−1, on its own side.
- This is a centre-0 growth placement of S(J,A,M).

**Proof.**
- **Labels.**
  - The top core is [m−τJ+1, m] and the bottom core is [1, βJ].
  - By (P), the progressions fill exactly the next R rows of J cells. Since m − τJ − RJ = J(A + q − τ) = βJ, the middle is [βJ+1, m−τJ].
- **Lengths.**
  - Same-side core edges give [1, σJ].
  - The progressions give δ + Jt, which is [σJ+1, (σ+R)J].
  - The co-lengths give m − [0, κJ−1] = [(σ+R)J+1, m], because m − κJ = (σ+R)J.
  - So the lengths are 1..m once each.
- **Decrease.**
  - Along the path, co-lengths increase exactly when c_{k−1} < c_{k+1}, which is (O).
  - The hub's parent edge has length ≥ (σ+R)J + 1. That exceeds every same-side and progression leaf length.
  - Opposite-side leaves have co-length c_A + c_f > c_A + c_{A−1} by (O).
  - So lengths strictly decrease away from 0, which is a growth placement by README Theorem 7. ∎

**The core forms used.**
- **A = 3, q = 2, τ = 3, β = 2.** Each hub has one top core leaf u_f and one bottom core leaf b_f. The conditions read:
  - {u₁, u_h, u_f} = [0, 3J−1] and {b₂, b_f} = [1, 2J];
  - |u_h − u_f| = 1..J once;
  - u_h + δ = [3J, 4J−1] once, with δ = [J+1, 2J];
  - {u₁, u₁+b₂, u_h+b₂, u_h+b_f} = [0, 4J−1];
  - u_h > u₁ and b_f > b₂.
- **A = 4, q = 1, τ = 2, β = 3.** Top {u₁, u₃}; bottom {b₂, b_h, b_f}; |b_h − b_f| = [1, J]; co-lengths {u₁, u₁+b₂, u₃+b₂, u₃+b_h} = [0, 4J−1].

**Worked certificate: A = 3, J = 4.** Each stem is written (u₁, b₂, u_h; u_f, b_f; δ): (1,5,8; 11,7; 5), (4,1,9; 10,3; 6), (3,4,5; 7,6; 7), (0,2,6; 2,8; 8).
- Top cells are 0..11. Bottom cells are 1..8.
- Small lengths are 3, 1, 2, 4. The slots u_h + δ are 13, 15, 12, 14.
- The co-lengths are {1,6,13,15}, {4,5,10,12}, {3,7,9,11}, {0,2,8,14}, which together are 0..15.
- At M = 2 this gives stems (19,5,12; 7,9), (16,1,11; 3,10), (17,4,15; 6,13), (20,2,14; 8,18).

**Prop. 2 (argument written).** A = 3 cores with q = 1 (τ = 3, β = 1) exist only if J ≡ 0,1 (mod 8).
- (P) gives Σu_h = 2J² − J.
- (K) with b a permutation of [1,J] gives Σu₁ = 3J(J−1)/4.
- (T) then gives Σu_f = (7J² + J)/4.
- The total over the leaves lying below their hub is D = (J(J+1)/2 − Σ(u_f − u_h))/2 = 3J(J−1)/8, which must be an integer.
- CP-SAT agrees: J = 3..7 are infeasible, and J = 8, 9, 16, 17 are found.

### 2. Checks
- `check3.py` is new and independent. It tests the definition directly: shape, labels 0..m, lengths 1..m, the longest-first growth order, and strict decrease from 0. It rejected 1411 of 1411 random label swaps of the S(3,3,M) closed form, and accepts that closed form for M = 3..39.
- `verify_core.py` tests the Lemma's hypotheses directly. It shares no code with the searches.
- `runall.py` checks every stored certificate with both checkers, for M = q..100. There were no failures: A = 3, J = 4..37; A = 4, J = 3..24, 26; A = 3 with q = 1, J = 8, 9, 16, 17 (that last set to M = 50).
- A certificate with two δ's swapped is rejected by both checkers.
- I did **not** reach J ≥ 100. CP-SAT did not find a core within 300 s for A = 3, J = 38, 39, or within 240 s for A = 4, J = 25, 27..30. These are timeouts, not infeasibility proofs. Other processes were sharing the CPU during these runs.

### 3. Dead ends (kept)
- **Exact layering of the zigzag.** Put v₁ in the top block, v₂ in the bottom block [1,J], and a mirrored A=2 hub layer in between. The v₁–v₂ lengths would then have to be exactly [m−2J+1, m−J], which forces a ≤ b for every pair of a permutation, so it is impossible for J ≥ 2.
- **Lifting A → A+2** by adding one top block and one bottom block of new path vertices (w₁ on top, w₂ at the bottom, the old tree shifted by J). The sums are off by J(J−1), so it works only at J = 1. Doubling or tripling the coordinates also fails, by a parity mismatch.
- **Reusing allJ's hub sets as the A = 3 top.** The bottom pairing is infeasible (CP-SAT proof) at J = 4, 5, 8, 9, 12, 13.
- **U₁ = [0, J−1] with one top and one bottom leaf per hub:** infeasible for J = 3..12. With U₁ = [0, J−1] alone (side counts free), solutions exist for J = 5..10, but some hubs then carry 0 and others 2 top leaves.
- **Skolem-layered A = 3 ansatz.** Take B₂ = [1,J] and b_f = b₂ + J, with (u₁, u₁+b₂) a Skolem sequence on [0, 2J−1]. The sums force J ≡ 0,1 (mod 8); it was found only at J = 8, 9. Fixing the hubs at u_h = 3J − 2p is impossible by parity.
- **A = 4 layered ansätze.** Fully layered co-lengths with u₁ = i: feasible at J = 3, 4, 5, 7 and infeasible at J = 6 and 8..12. Fixed odd v₂ labels (with or without the fixed u's): infeasible for J = 4..13.
- **Cores with no top leaves for A = 3** (τ = 2, q = 3, 4): infeasible for J = 3..9.
- **Template search.** I asked CP-SAT for affine blocks in (s, j) valid at several J = 4s + r at once: A = 3 at s = 3, 4, 5 (300 s) and A = 4 at s = 3, 4 (600 s). Both timed out with nothing.
- **Regularity maximisation.** A = 4 at J = 12 (u₁ order) has a proven upper bound of 7 regular stems out of 10, and the best found was 2. A = 3 at J = 16 (δ order) reached 4 out of 14. So no clean affine family shows up in these orderings.

### 4. Open
1. An explicit all-J solution of the A = 3 (q = 2) and A = 4 (q = 1) core conditions. The likely route is through Skolem/Langford-type objects with "hooks", as in the hooked hub-set rule. That probably needs the per-residue-class version of the Lemma (initial segments per class instead of whole blocks), which I did not write up.
2. A = 3 with M = 1 for J ≢ 0,1 (mod 8), and J = 3 with M = 2. S(2,3,2) has no centre-0 placement (longstems), and the uniform A = 3, q = 2 core is infeasible at J = 3.
3. A general-A rule. The data so far: A = 2 and A = 4 work with q = 1 and τ = A/2. A = 6 with q = 1, τ = 3 works at J = 4 but is infeasible at J = 3 and 6. Odd A seems to need q ≥ 2.

### Files
All in `/home/user/graceful/src/attack2/explore/stems3/`. Nothing is committed and no binaries are left there.
- Checkers: `check3.py` (definition), `verify_core.py` (Lemma hypotheses), `runall.py` (re-check all certificates).
- Search and construction: `coresat.py` (general core search and the `realise` construction), `certs.py` (certificate generator), `q1A3.py`, `uniform.py`.
- Certificates: `certs_A3.jsonl`, `certs_A4.jsonl`, `certs_A3q1.jsonl`. The first two contain repeated early entries for some J, and `runall.py` uses the last one for each J. Logs: `certs_A3.log`, `certs_A4.log`, `more.log`.
- Dead-end searches: `a3sat.py`, `a3reg.py`, `a4reg.py`, `a4lay.py`, `a4lay2.py`, `bottom.py`, `skolem3.py`, `tmpl3.py`, `tmpl.py`, `sat3.py`.
- Some docstrings refer to "REPORT.md"; they mean this report, if it is saved there.
