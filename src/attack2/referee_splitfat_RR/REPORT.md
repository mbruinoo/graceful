<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report (RR) on src/attack2/explore/spiderMix/REPORT.md: Theorem A (split fattening), B1–B4 parity, the prime obstruction, TB1–TB3 and the TB implication, C2a and C2b

**Summary.** I found no gap in Theorem A, B1, B2, B3, the B4 parity statement, TB1–TB3, C2a or C2b. Each proof was read line by line and each construction was rebuilt from its statement in my own code. Two claims are stated more broadly than their proofs support:

* **TB implication.** The headline in "What was found" item 3 reads "every spider with at least 2·(shortest leg)+3 legs". It is proved only for leaf-free spiders. The extension to spiders with leaves, via "Lemma 6 adds leaves", is not proved. The leaf-free part can be a two-leg spider that has no valid deal at all.
* **Prime obstruction.** The theorem is correct as stated in its own section (S on [0,m], windows of size 2m+1). The summary sentence "anything whose last step is one", and "Windowed rules are exhausted", would also cover the report's own top-block form of Theorem A. That form escapes the "both factors ≥ 5" bound. Example: {2^14} has 2M+1 = 57 = 3·19 and is built by it.

Definition used throughout (README §13): centre at label 0; numbers 1..M each used once; numbers strictly decrease outward along each leg; the first move of each leg is up; all labels distinct and inside [0,M]. A top block at offset m′ uses exactly the labels and numbers m′+1..m′+N.

## Theorem A (split fattening): no gap found
* **Labels.** A vertex of T_t at depth j with label ℓ gets the copies kℓ+ψ_t^{j−1}(I_t) = kℓ+I_t. Each ℓ ∈ 1..n occurs once in each T_t, so the union over t is kℓ+W. These windows tile [m+1, m+kn], and S fills [0,m]. Correct.
* **Is the direction s kept?** Yes. The step is ksc+(ψ(E)−E) with |ψ(E)−E| ≤ 2m < k ≤ kc, so its sign is s and its size is kc+s(ψ(E)−E).
* **Is the first move still up when i < 0?** Yes. The first copy label is kc₁+i ≥ k−m = m+1 > 0. The report only asserts "first moves stay up"; this one-line reason is missing from the text, but the claim is true.
* **Root edge followed by the second edge.** These are kc₁+i and kc₂+u′ with u′ ∈ I_t and c₁ ≥ c₂+1. They differ by at least k−2m = 1, so the decreasing argument covers this pair too.
* **An edge c that is a root edge in some T_t and a non-root edge in others.** In each T_t the c-edge contributes kc+I_t either way: root edges give kc+i, and non-root edges give kc+s·I_t = kc+I_t by symmetry. Number c is used exactly once in each T_t, so the union over t is kc+W. Correct.
* **Symmetry.** It is used exactly once, for s = −1, and correctly.
  * Non-symmetric self-similar sets do exist from m = 4 on, e.g. {−4,−3,0,1,2,4}.
  * But for m ≤ 7, every partition of W into self-similar blocks turned out to have only symmetric blocks. So the hypothesis costs nothing there.
* **Legs of length 1.** These have only a root edge and are covered by the root-edge case. My tests include them on both the S side and the T side.
* **Re-implementation (thmA.py).**
  * Enumerating all symmetric self-similar block partitions reproduces the report's table for m ≤ 8 exactly.
  * Random test, m ≤ 7: 5,400 glued deals over every partition, with up to 20 ψ per block. Each test draws S at random from all deals on m edges, and each T_t independently from all deals of all spiders on n ≤ 7 edges, so the T_t have different leg structures. 0 failures.
  * Exhaustive test, m ≤ 3, n ≤ 4: every partition, every ψ, every S, every assignment of deals to blocks. 2,030 glued deals, 0 failures.

## B1, B2, B3: no gap found
* **B1.** The union of the permutations works, and a union of symmetric sets is symmetric.
* **B2.** For d·δ_h the jumps are −dτ(x), which run over d·[−h,h]. I checked by hand that the 6-cycle's jumps are b, −a, −(a+b), −b, a, a+b.
* **B3.**
  * The size-2 and size-4 case analyses are correct.
  * Brute force finds no symmetric self-similar set of size 2 or 4 with elements up to 40.
  * The copy-count consequence follows from subset sums: the block sizes are one odd size plus even sizes of at least 6, and the 2m−1 and 2m−3 cases follow by taking complements.

## B4 parity: no gap found
* The argument is sound: an odd ψ induces a permutation σ of [1,m]; each |jump| has the parity of σ(x)+x; the total is even; so m(m+1)/2 must be even.
* Brute force agrees for m ≤ 12: odd self-similar permutations exist exactly when m ≡ 0, 3 (mod 4).
* I also confirmed independently, with my own SAT encoding, that P_m is not self-similar for m = 1, 2 and is self-similar for every 3 ≤ m ≤ 30. C2a needs this.

## Prime obstruction: no gap in the statement as written; the scope wording is too broad
* **What holds.** 2M+1 = (2m+1)(2n+1) is correct. For a leaf-free result with m ≥ 1 we get m, n ≥ 2. (m = 0 is the trivial one-copy gluing and should be excluded explicitly.) A number 3·p with p prime has no factorisation into two factors both ≥ 5. The Dirichlet step holds: for large values, ap+bq covers every multiple of gcd(p,q).
* **The gap in scope.** The Remarks give a top-block form of Theorem A: top blocks at offset m′, with S on km′+m edges. Then 2M+1 = (2m+1)(2(m′+N)+1) with m = 1 allowed while S is still leaf-free.
* **Counterexample (built and verified in corollaries.py).**
  * Ingredients: the top block {2^4} at offset 1, [[9,2],[8,4],[6,3],[5,7]]; three copies of it (W = [−1,1]); and S = {4} or S = {2,2} on 4 edges.
  * Results: {4,2^12} and {2^14}, both with M = 28 and 2M+1 = 57 = 3·19.
* **What this means.** Only the claim "2M+1 = 3·prime can only come from other rules" fails, and only if the top-block form counts as a window gluing. Prime 2M+1 is still excluded. "Every window gluing (… anything whose last step is one)" should say plain window gluings only.

## TB1, TB2, TB3: no gap found
* **TB1.** The label and number ranges are disjoint and contiguous. Decreasing order and first-move-up hold leg by leg, since a top block starts at centre 0 with label = number ≥ m+1.
* **TB2.** If the m leaves sit on labels 1..m, they carry numbers 1..m, so the rest uses exactly m+1..M.
* **TB3.** Scaling a deal by k keeps directions, decreasing order and distinct labels. Theorem A's {0} block is indeed such a set: labels kℓ and numbers kc.
* **Top-block definition.** Stacking is valid as defined: X sits on any deal on m edges, and decreasing-outward and first-move-up hold.

## Conjecture TB ⇒ deals: proved for leaf-free spiders; the extension to spiders with leaves is not proved
* **What holds.**
  * S = {L} has a valid deal on labels 0..L: the zigzag 0, L, 1, L−1, 2, … (checked for L ≤ 8; the general argument is immediate).
  * The other ≥ 2L+2 legs all have length ≥ L ≥ 2, so Conjecture TB at m = L applies, and TB1 stacks them on S.
  * Built and verified on four instances in corollaries.py.
* **The gap.** "What was found" item 3 says "every spider with at least 2·(shortest leg)+3 legs". For a spider with leaves, the shortest leg is 1, so this would cover every spider with ≥ 5 legs. Lemma 6 only adds leaves to a leaf-free part F that already has a deal, and F may have far fewer than 2L_F+3 legs.
  * F can even be a two-leg spider with no valid deal. Brute force over all labelings (twoleg.py) shows {3,3} and {4,2} have none, and my enumerator adds {6,6}, {7,5}, {7,7}, {8,7} and {8,8}.
  * Example: {4,2,1,1,1} is not reached by the argument. It does have a deal by the README's exhaustive evidence, so this is a gap in the implication, not a false conclusion.
* **Same issue in the "in particular".** The family {p^a, q^b} needs p ≥ 2.
* **Fix.** Restrict the headline to leaf-free spiders, or to spiders whose leaf-free part has ≥ 2L′+3 legs.
* **Side check (tbcheck.py), m = 1, 2, N ≤ 16.** No failure with ≥ 2m+2 legs. The failures with 2m+1 legs at m = 1 are (10,2,2), (11,2,2), (9,4,2) and (12,2,2), consistent with the report.

## C2a, C2b: no gap found, given their input deals
* **C2a** is Theorem A with W = {0} ⊔ P_m. P_m comes from my own SAT check for m ≤ 30, or from Skolem triples for m = 3t with t ≡ 0, 1 (mod 4); I checked that the triple map {i, a_i+t, b_i+t} gives valid 6-cycles that partition P_m. Built and verified for m = 3, 4, 5, 7, 10, 12, 13, using three (T₀, T₁) pairs that include leaves and different leg structures.
* **C2b.** The subset sums of {1, 6, …, 6} are exactly the α ≡ 0, 1 (mod 6) in [0, 2m+1], and the leg counts follow. I rebuilt every α for S = {2^6} (m = 12) and for S = {3} (m = 3). All are valid, and the leg counts match the report's formulas, e.g. {3^76, 2^42} and {3^28, 2^114}.

## Files
All in /home/user/graceful/src/attack2/referee_splitfat_RR/ (Python only, no binaries):
* core.py: deal and top-block verifier, enumerator, path deal
* blocks.py: self-similar sets and partitions
* thmA.py: the Theorem A construction and stress test
* nonsym.py, nonsym2.py, nonsym3.py: the symmetry question
* b34.py: B3, the P_m SAT check, the parity check
* corollaries.py: C2a, C2b, the TB implication, the top-block-form counterexample to the prime-obstruction scope
* twoleg.py: brute force on two-leg spiders
* tbcheck.py: the TB side check
