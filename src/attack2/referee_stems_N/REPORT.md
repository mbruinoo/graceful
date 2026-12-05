<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee N verdict on stems3/REPORT.md §1 (Core Lemma, Prop. 2): no gap found in the Lemma proof or in Prop. 2's sum identities. Three wording problems and one bad range in the report text need fixing (below). Code is in /home/user/graceful/src/attack2/referee_stems_N/ (lib.py, runcerts.py, neg.py, enumdata.py), written from the report text only. I read no .py file in stems3/ or referee_stems_M/, only certs_*.jsonl and certs_A4.log/more.log as data. Nothing committed or edited elsewhere.

## Verdict per item

**(i) Labels: no gap found.**
- Top core labels are [m−τJ+1, m] and bottom core labels are [1, βJ].
- The progression coordinates c_A+δ_i+Jt (t=0..R−1) fill R full rows of J cells. By (P) the first row is [τJ, τJ+J−1] (top) or [βJ+1, βJ+J] (bottom), and each later row is the previous one +J.
- Hub on top (A odd): the progression labels are m−(τJ..τJ+RJ−1) = [m−τJ−RJ+1, m−τJ]. Hub at the bottom (A even): they are [βJ+1, βJ+RJ].
- In both cases m−τJ−RJ = J(A+q−τ) = βJ, so the three pieces tile 0..m with label 0 the centre. The two cases differ only in which end of the middle the progressions sit at, and the middle is the same interval.
- Counting: (T),(B) as exact sets force |top|+|bottom| = J(A+q), so per-stem counts are not needed. The centre is bottom coordinate 0 and is excluded from (B).

**(ii) Lengths: no gap found.**
- Same-side core edges give [1, σJ] by (S).
- Progression edges have length δ_i+Jt. The δ's are exactly [σJ+1, σJ+J], so over t=0..R−1 they give [σJ+1, (σ+R)J].
- Mixed-side edges have length m−(co-length), and the co-lengths are exactly [0, κJ−1] by (K).
- m−κJ+1..m = (σ+R)J+1..m, because m = J(A+q+R) = (σ+κ+R)J.
- The three ranges are disjoint and tile 1..m.
- The count of path edges (A per stem, including centre–w₁) plus opposite leaves is κJ, as needed.
- Same-side edges are top–top or bottom–bottom, so label difference equals coordinate difference. This holds for the progression leaves too, on the hub's side.
- Edge case R=0 (M=q): the δ's are unused and the tiling is already complete (σJ + κJ = m).
- σ is not required to be an integer. The proof only uses σJ and κJ as counts, but the text reads as if σ is a per-stem integer. My checker allows a σJ that is not a multiple of J, and the enumeration covers every σJ from 0 to qJ.

**(iii) Decrease away from 0: (O) is sufficient; no gap found.**
- Path edge k has length m−(c_{k−1}+c_k). Edge k+1 is shorter iff c_{k+1} > c_{k−1}, which is (O) for k+1 ≥ 3.
- For k=1 (centre–w₁–w₂) the condition is c₂ > c₀ = 0. This holds automatically, since a bottom coordinate is at least 1. (O) is silent there, which is correct. Say so in the report.
- Hub's parent edge versus same-side and progression leaves: the parent has co-length ≤ κJ−1, so its length is ≥ (σ+R)J+1, while every same-side or progression leaf length is ≤ (σ+R)J. Fine for any A, including A=1 and A=2.
- Hub's parent edge versus an opposite-side leaf: leaf co-length c_A+c_f must exceed c_{A−1}+c_A, i.e. c_f > c_{A−1}. The two coordinates are on the same side, so this is (O)'s second clause.
- For A=1, c₀ = 0 and c_f is a bottom coordinate ≥ 1, so this is automatic.
- Leaves have no children, and the centre's J edges have no parent, so every consecutive pair is covered.
- Empirically (O) is not redundant. With (O) dropped, the enumeration gave 10 data sets for J=3, A=3, q=2, and 32 of the builds failed the direct check. With (O), only 2 data sets remain and all pass.

**(iv) Prop. 2: all sum identities verified; no gap.**
- τ=3 and β=1 force b₂ to run over a permutation of [1,J], and the single core leaf to be a top, same-side leaf. Then σ=1 and κ=3.
- Σu_h = 2J²−J: from (P), Σu_h + Σδ = Σ[3J,4J−1] with Σδ = J(3J+1)/2.
- Σu₁ = 3J(J−1)/4: from (K), 2Σu₁ + 2Σb + Σu_h = 3J(3J−1)/2 with 2Σb = J²+J.
- Σu_f = (7J²+J)/4: from (T).
- Then Σ(u_f−u_h) = (5J−J²)/4. With Σ|u_f−u_h| = J(J+1)/2, D = 3J(J−1)/8.
- Integrality needs 8 | J(J−1), and J and J−1 are coprime, so J ≡ 0,1 (mod 8).
- Wording fix 1: "below their hub" is ambiguous. D is the sum of u_h−u_f over leaves with u_f < u_h, i.e. smaller co-label (larger label). Say "leaves with u_f < u_h".
- Wording fix 2: Prop. 2 says only that this core family, not S(J,3,1) itself, needs J ≡ 0,1 (mod 8). The report's sentence "it needs J ≡ 0,1 (mod 8)" for "A = 3, q = 1" should say "this core form".

## Other findings in the report text
- Range error, A = 4. The report says A=4 certificates cover J = 3..24 and J = 26. certs_A4.jsonl has J = 3..22, 24, 26. J=23 is "not found" in certs_A4.log, and J=25 and 27..30 are not found either.
- The same range error appears in "Consequence" (K = 4..25 and 27 for S(K,4,M)). It should be K = 4..23, 25, 27, with K=24 not covered.
- The report's counts for A=3 (J=4..37) and q=1 (J=8, 9, 16, 17) match the file.
- Hypothesis (O) could say "for k ≥ 3, and the case k=2 is automatic".
- The worked certificate for J=4 matches certs_A3.jsonl (stem 1 is (1,5,8;11,7;5)).

## Machine checks and ranges covered
Methods:
- `lib.py` holds a hypothesis checker (T, B, S, K, P, O), the construction, and a direct tree checker.
- The direct checker tests labels 0..m, lengths 1..m, strict decrease from label 0, and longest-first connectivity of the edges of length ≥ k.
- It also tests shape, by canonical rooted form against an independently generated S(J,A,M) built from the A/M parameters only.

Results:
- **Certificates:** `runcerts.py` over all 60 lines of certs_A3, certs_A4 and certs_A3q1 (every distinct J, repeats included), M = q..q+40.
  - 2460 trees, 0 failures, 0 hypothesis failures.
  - A=3 (q=2): J=4..37. A=4 (q=1): J = 3..22, 24, 26. A=3 (q=1): J = 8, 9, 16, 17.
  - Not run to M=100: the report's own runall did that.
- **Negative control:** `neg.py` swaps two δ's in each of 300 random cases (5 per certificate).
  - The hypothesis checker and the direct checker both reject all 300.
  - No case where the hypotheses hold but the tree fails.
- **Exhaustive enumeration:** `enumdata.py` is a backtracking enumerator over all data satisfying (T), (B), (S), (K), (P), (O), in all σJ, τ splits, with stems ordered by c₁. Each data set was built and directly checked for M = q..q+3.
  - J=1: A=1..4, q=0..3, all data sets pass.
  - J=2: A=1..4, q=0..3, no data sets exist.
  - J=3, with J(A+q) ≤ 20: A=2 q=2 (2 data sets), A=2 q=3 (18), A=3 q=2 (2), A=3 q=3 (16), A=4 q=1 (1). All 0 failures, so no non-growth placement arises from hypothesis-satisfying data.
  - A=4 q=2 and A=3 q=1 at J=3 was not reached before I stopped it. J=4 and A≥5 were not enumerated.
  - A=3 q=1 at J=3 is known infeasible by Prop. 2 (J ≢ 0,1 mod 8).
  - The enumeration is limited to the small cases above and is a sanity check, not a proof.
