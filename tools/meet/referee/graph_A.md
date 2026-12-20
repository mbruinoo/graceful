# Referee report graph_A: items G1–G5 (src/rankdeg)

Referee graph_A, 20 Dec 2026. Brief: [`tools/meet/refbrief_graph.md`](../refbrief_graph.md). All items reached,
inside the time limit. Independent tests were written from scratch in a scratch directory. None of the authors'
checking code was used. The tests are described under each item, and the core of each is quoted, so they can be
re-run.

| item | verdict |
|---|---|
| G1 identity 2R+c−(M−j) | NO GAP FOUND |
| G1 "equivalent form" b_j = R_j + #{crossing, length ≤ j} | **FALSE** (counterexample M = 3); T1 itself survives with the corrected form |
| G1 parity clause = "e even" | NO GAP FOUND |
| G2 T1 (Younso) | NO GAP FOUND (own proof below); the NOTES §1a write-up of it carries the G1 error |
| G3a side conditions, positivity, smallest failure | NO GAP FOUND |
| G3b threshold ⇒ shift-closed | NO GAP FOUND (wording flag on the definition of threshold) |
| G3c reduction to Robin Hood | NO GAP FOUND, given the three classical facts; citations not checked against source texts (no network) |
| G3d 1^{2k} unique realisation | NO GAP FOUND |
| G4a swings; no two-rod exchange | NO GAP FOUND for the unit-exchange statement; small GAP in "so any degree-preserving move changes ≥ 3 rods" (repaired below) |
| G4b drop identity | NO GAP FOUND |
| G4c big-gap corollary | NO GAP FOUND |
| G4d circulants | NO GAP FOUND |
| G5a Theorem F | NO GAP FOUND in the argument; the BSS citation could not be checked against the paper (network refused); its consequence is machine-checked M ≤ 8 |
| G5b LP ⇔ EG | NO GAP FOUND (a simpler ⇒ proof is given; Koren's facet theorem is not needed); wording flag on "every Farkas cut is an EG inequality" |
| G5c Lemma R1 | NO GAP FOUND |
| G5c Lemma R2 | **GAP**: the written case split loops; repaired below; `nearreg.py` already does the right thing |

Setting throughout: K = M+1 dots on slots 0..M, one bracket of each length d = 1..M with start a_d ∈ [0, M−d];
δ_i = slot degree; b_j = Σ_{i>j}(δ_i − 1) for j = 0..M−1. In the rod language t_d = a_d (d ≤ M−1; a_M = 0 is forced).

---

## G1. NOTES.md §1a, §1b

**Claim (a).** For every bracket vector and every j ∈ [0, M−1]: b_j = 2R_j + c(j) − (M−j). Here R_j = #{d : a_d ≥ j+1}
(brackets wholly right of gap j) and c(j) = #{d : a_d ≤ j < a_d + d}.

*Check.* The dots right of gap j are slots j+1..M, so there are M−j of them. Their degrees sum to the number of bracket
ends right of the gap: 2 for a bracket wholly right, 1 for a crossing bracket. **NO GAP FOUND.**

**Claim (a′), "equally b_j = R_j + #{brackets over gap j with length ≤ j}".** **FALSE.**
Counterexample: M = 3, brackets 2–3 (d = 1), 0–2 (d = 2), 0–3 (d = 3). Then δ = (2,0,2,2) and b_1 = 1+1 = 2.
But R_1 = 1 (only 2–3) and no bracket of length ≤ 1 crosses gap 1, so the formula gives 1.
The derivation's step "brackets of length > j all end right of gap j, so equally …" silently assumes that every
bracket wholly right of gap j has length > j. A bracket of length ≤ j can sit wholly right (2–3 above).

*Correct form (proved here).* b_j = R_j + #{d ≤ j : a_d + d > j}. In words: R_j, plus the brackets of length ≤ j
that **end** right of gap j, whether they cross it or lie wholly right.
Proof: Σ_{i>j} δ_i = #{d : a_d > j} + #{d : a_d + d > j}. Every d > j has a_d + d > j, and there are M−j of them.
Subtract M−j. ∎

The same slip is in the next sentence of NOTES §1a: "(j−d, j) … need a_d > j−d with d ≤ j, i.e. the bracket crosses
the gap". The condition a_d > j−d says the bracket *ends* right of gap j; it need not cross. With the corrected
reading, deg_H(j) = #{d : a_d > j} + #{d ≤ j : a_d + d > j}, which matches the corrected b_j. So T1 is true, but the
§1a text proves it through two matching mis-statements. Repair: replace "crossing" by "ending right of gap j" in
both places. The rod formula in GRAPHICAL.md §1, deg(j) = #{t_d > j} + #{d ≤ j < d + t_d}, is already correct.

Test (exhaustive, every bracket vector M ≤ 7, all j): T1 (H-degree = b) 0 failures; corrected form 0 failures;
identity (a) asserted 0 failures; NOTES form (a′) fails 2, 18, 162, 1440, 13824 times for M = 3..7.

**Claim (b).** For any M brackets on slots 0..M, Σ_j b_j ≡ Σ lengths − M(M+1)/2 (mod 2). For a leaf inserted into a
gap with k old brackets over it and leaf length d, on old m+1 dots, Σ b′ ≡ e := k + d − (m+1). So the EG parity
clause on b′ (Σ b′ even) is exactly "e even".

*Check.* Σ_j b_j = Σ_i i(δ_i − 1) = Σ_i iδ_i − M(M+1)/2. Also Σ_i iδ_i = Σ_brackets (2·left + length) ≡ Σ lengths.
After the insert, the k brackets over the gap grow by 1, the others keep their length, and the leaf adds d. The new
M′ = m+1, so Σ b′ ≡ m(m+1)/2 + k + d − (m+1)(m+2)/2 = k + d − (m+1). This e is the excess of FINDINGS row 44,
evaluated on the new line with m+2 dots. EG's parity clause is order-free, and all other EG clauses need b′
nonincreasing, which holds because every δ ≥ 1 after a leaf insert into a tree line. **NO GAP FOUND.**
Test: every bracket vector (not only trees) on m+1 ≤ 8 dots, every new slot, every parent slot: 409,110 inserts,
0 parity mismatches.

## G2. Theorem 1 of Younso (hexagon:2612.01473v1), as restated in check.py and NOTES

**Claim.** For a bracket vector (a_1..a_M) on slots 0..M, let H be the graph on 0..M−1 with edges (i, i+d) for
0 ≤ i < a_d. Then H is simple and deg_H(j) = b_j for every j.

**Own proof.**
* i < a_d ≤ M−d gives i + d ≤ M−1, so every edge lies in 0..M−1.
* Pairs with distinct d have distinct differences, and pairs with the same d have distinct i. There are no loops.
  So H is simple.
* deg_H(j) = #{d : j < a_d} + #{d ≤ j : j−d < a_d}. The first set counts edges (j, j+d); the second counts edges
  (j−d, j), which need j−d ≥ 0.
* This equals the corrected G1 form, which equals b_j. ∎

The result is valid for all M. **NO GAP FOUND** in the statement. The NOTES §1a proof text needs the G1 repair.
Test: as in G1, every bracket vector M ≤ 7 (5,913 vectors), 0 disagreements. My generator is independent of
check.py.

## G3. GRAPHICAL.md

**(a) Side conditions.**
*Claim.* For δ_0..δ_m ≥ 0 with Σδ = 2m and M = m: b is nonincreasing with 0 ≤ b_j ≤ M−1 ⇔ every δ_i ≥ 1. Positive
profiles are in bijection with such b. Without positivity, an EG-passing b can fail; the smallest case has 4 dots:
(3,0,1,2) and its mirror (2,1,0,3).

*Check.* b_{j−1} − b_j = δ_j − 1, b_{m−1} = δ_m − 1, and b_0 = 2m − δ_0 − m = m − δ_0. So:
* nonincreasing ⇔ δ_j ≥ 1 for 1 ≤ j ≤ m−1;
* b_{m−1} ≥ 0 ⇔ δ_m ≥ 1;
* b_0 ≤ M−1 ⇔ δ_0 ≥ 1;
* the remaining bounds follow from monotonicity.

The inverse map δ_0 = m − b_0, δ_j = b_{j−1} − b_j + 1, δ_m = b_{m−1} + 1 has sum 2m, which gives the bijection.

For (3,0,1,2): b = (0,1,1) is graphical as a multiset. But deg(0) = 0 forces every rod empty, so b is not realised.
For the mirror: b = (1,1,2) needs edges (0,2) and (1,2). Shift-closure turns (1,2) into (0,1), so deg 0 ≥ 2.
At 3 dots, a zero slot forces b = (0,1) (odd sum) or b_0 = 2 > M−1, so nothing passes EG.
**NO GAP FOUND.**

Test (own enumeration of all profiles, 2..6 dots): the positivity ⇔ shape equivalence is asserted, 0 failures.
"EG-passing with a zero slot, no bracket vector": 0, 0, 2, 19, 131 at 2..6 dots, matching the table. The two at
4 dots are exactly (2,1,0,3) and (3,0,1,2). EG-passing positive profiles with no bracket vector: 0.

**(b) Threshold sequences have shift-closed realisations.**
*Claim.* If b is a threshold sequence, its (unique) realisation, labelled by nonincreasing degree, is shift-closed.

*Check.* The two-step argument (j ∈ N(i′) and then i′ ∈ N(j′)) is correct, given the classical fact that in a
threshold graph deg u ≥ deg v ⇒ N(v)∖{u} ⊆ N[u]. Ties are harmless: equal-degree vertices are twins, so any tie
order gives the same labelled graph. The argument proves more, namely full shiftedness. **NO GAP FOUND.**

*Wording flag.* "equivalently one where every Erdős–Gallai inequality is tight in the corrected-Ferrers sense" claims
more than is true. Threshold sequences are those with EG equality for k = 1..m(b), where m(b) = max{k : b_k ≥ k−1}
(Hammer–Ibaraki–Simeone). The inequalities with k > m(b) need not be tight.

Test: every threshold graph from the 2^{M−1} isolated/dominating build words, M ≤ 10, labelled by sorted degree:
all shift-closed.

**(c) Reduction of Conjecture G to the Robin Hood Lemma.**
*Claim.* Robin Hood Lemma ⇔ Conjecture G.

*Check of ⇒.*
* Take b sorted and graphical. The graphical partitions of Σb with at most M parts and parts ≤ M−1 form a finite
  set. Pick one, c, that is maximal in dominance among those ⪰ b. Then c is maximal outright, since anything above
  c is above b.
* By fact 2 (maximal graphical ⇔ threshold), c is threshold. Dominance gives c at most as many nonzero parts as b,
  so c has length M after padding. By (b), c is realised.
* Fact 3 gives a chain of unit transfers c → … → b, each to the right (i < j) and each intermediate nonincreasing.
  Each intermediate x has x_M ≥ c_M ≥ 0 by the partial-sum inequalities, so the entries stay in range.
* Each step is an instance of the lemma, so induction gives b.

*Check of ⇐.* A step c → c − e_i + e_j with i < j and result nonincreasing lowers partial sums k ∈ [i, j−1] by one,
so b ⪯ c. By fact 1, b is graphical; by G, b is realised.

**NO GAP FOUND**, given facts 1–3.

*Classical facts and citations.* These are given from my own knowledge. arXiv and doi.org were unreachable from
this session (DNS refused), so no source text was opened.
* Fact 1: graphical partitions form a down-set in dominance. This is Ruch–Gutman, J. Combin. Inform. System Sci. 4
  (1979) 285–295; Merris's papers restate it. Correct as stated.
* Fact 2: maximal graphical partitions are the threshold ones. Hammer–Ibaraki–Simeone (Congr. Numer. 21 (1978);
  SIAM J. Alg. Disc. Meth. 2 (1981) 39–49); Peled–Srinivasan, Linear Algebra Appl. 114/115 (1989); Merris–Roby,
  JIPAM 6 (2005). Correct.
* Fact 3: dominance-order chains through unit transfers, every intermediate a partition. Muirhead/MOA 5.D is
  acceptable. The sharpest citation is Brylawski, Discrete Math. 6 (1973) 201–219: covers are such transfers. That
  is already cited in ROBINHOOD.md and should be cited here too.

The GRAPHICAL.md citations lack page or DOI data, which is minor.
Test: Conjecture G itself, by my own brute force over all (M−1)!·M rod vectors: every sorted graphical b realised
for M ≤ 9 (2, 4, 11, 31, 102, 342, 1213, 4361 sequences). This is consistent with the reduction, but of course it
does not test the reduction.

**(d) 1^{2k} has a unique shift-closed realisation (t_k = k).**
*Check.* deg 0 = #{d : t_d ≥ 1} = 1, so only one rod d is used. The two laid copies [0, t) and [d, d+t) must
partition [0, 2k). That forces t ≤ d, 2t = 2k and d = t = k. **NO GAP FOUND.**
Test: all rod vectors for M = 2, 4, 6, 8: exactly one realisation each, {k: k}.

## G4. ROBINHOOD.md

**(a) Swings.**
*Claim 1.* Every unit rod exchange (t_d += 1, t_e −= 1, d ≠ e) whose degree change is −e_i + e_j (i < j) is a swing.
That is, the removed top edge is {i, w}, the added next edge is {j, w}, and the table's three cases (w < i, i < w < j,
j < w) are exhaustive.

*Check.* Exactly one endpoint coincidence is needed. Zero coincidences give 4 changes. Two give identical edges,
hence d = e. The four coincidence types are worked through in the table, and the conditions t_{·} = … are right.
The fourth type forces j < i. In the middle case |w−i| = |j−w| would mean d = e, which is excluded.
**NO GAP FOUND.**

*Claim 2.* No exchange of two rods keeps all degrees. As a unit exchange, this is correct: it needs both
coincidences, hence the same edge, hence d = e.

*Gap.* The next sentence, "So any degree-preserving move changes at least three rods (L1 ≥ 4)", also needs the
non-unit two-rod moves t_d += k, t_e −= k for k ≥ 2, which the argument does not cover. Repair (true):
* The degree change of the added block is x^{t_d}(1 + x^d)(1 + x + … + x^{k−1}) as a generating polynomial. The
  removed block gives x^{t_e−k}(1 + x^e)(…).
* Equality forces x^p(1 + x^d) = x^q(1 + x^e), hence d = e.
* Moves on two rods with unequal |Δ| change the degree sum.

So the statement holds as written once these lines are added. Repairable, minor.

Test (exhaustive, every t and every ordered pair d ≠ e and every k, M ≤ 7):
* forward unit transfers by exchange: 2, 26, 242, 2280, 22276 for M = 3..7;
* transfers that are not a swing of the stated form: 0;
* two-rod moves of any size that preserve degrees: 0.

**(b) Drop identity.**
*Claim.* For 0 ≤ v ≤ M−2: deg v − deg(v+1) = r(v) − [(0, v+1) ∈ E] = a(v+1) − [(v, M−1) ∉ E].

*Check.* F(v)∖F(v+1) = {t_d = v+1}. For d ≤ v, B(v+1) ⊆ B(v), with B(v)∖B(v+1) = {d ≤ v : t_d = v−d+1}; the extra
element v+1 ∈ B(v+1) occurs iff t_{v+1} ≥ 1. The two removal sets are the top edges with v as left end and as right
end, and they are disjoint because d ≥ 1. For the second form, complement-reversal sends t_d ↦ M−d−t_d, top edges
to next edges, deg ↦ M−1−deg, and the edge (0, M−1−v) to the non-edge (v, M−1). I re-derived each of these.
**NO GAP FOUND.**
Test: both forms, every rod vector M ≤ 7, every v: 0 failures.

**(c) Big-gap corollary.**
*Claim.* If t realises a sorted c and g = c_i − c_{i+1} ≥ M/2 (0 ≤ i ≤ M−2), then t has a swing i → i+1.

*Check.*
* By (b), r(i) ≥ g and a(i+1) ≥ g.
* Far ends from distinct diagonals are distinct (i + d = i − d′ is impossible).
* The edge {i, i+1} cannot be both the top and the next edge of diagonal 1, so trimming costs at most one element.
* The trimmed sets lie in M−2 vertices and their sizes sum to at least 2g − 1 ≥ M − 1, so they meet.
* The two diagonals differ, and diagonals are independent, so the exchange is legal.

**NO GAP FOUND.** For M ≥ 4, g ≥ 2, so b stays sorted. Small M are vacuous.
Test: every realisation of every sorted c, M ≤ 7, every adjacent i with 2g ≥ M (26 cases): a degree-correct unit
exchange exists in all of them.

**(d) Regular sequences by circulants.**
*Check.* The degree count [v ≥ d] + [v ≤ d−1] + [v ≤ M−1−d] + [v ≥ M−d] = 2 is right. Diagonals d and M−d are
distinct for d < M/2, and t_d = M−d, t_{M−d} = d lie in range. Counting: k even needs k/2 ≤ ⌊(M−1)/2⌋ pairs. k odd
forces M even and needs (k−1)/2 ≤ M/2 − 1 pairs plus the matching. **NO GAP FOUND.**
Test: see G5c, R1.

## G5. POLY.md

**(a) Theorem F.**
*Claim.* Every nonincreasing graphical b is the degree vector of some x ∈ [0,1], nonincreasing along each diagonal.

*Check of the argument.* (1) b lies in conv{sorted degree sequences of length M}, whose vertices are cited to be the
threshold partitions. So b = Σ λ_k c_k with each c_k sorted threshold. (2) Each c_k has a 0/1 monotone x^(k), by
G3b. (3) The degree map is linear and the constraints are convex, so x = Σ λ_k x^(k) works. Each step is correct.
**NO GAP FOUND** in the argument.

*Citation.* I could not open BSS (arXiv/doi.org refused by the network). From memory, Bhattacharya–Sivasubramanian–
Srinivasan, "The polytope of degree partitions", EJC 13 (2006) R46, is about the convex hull of degree partitions
(degree sequences sorted nonincreasingly) of n-vertex graphs, and identifies its vertices as the threshold
partitions. That is what step 1 needs, including "length M" (zeros allowed). This should be confirmed against the
paper by someone with access; I mark it unverified, not wrong.

Independent check of exactly the fact used: by LP (GLOP) for M ≤ 8, every sorted graphical b lies in the convex
hull of the 2^{M−1} sorted threshold sequences. Of 2, 4, 11, 31, 102, 342, 1213 graphical b, 0 are outside.
This is computer evidence for the cited fact at small M, not a proof.

*Averaging preserves everything needed:* [0,1] bounds, monotonicity along each diagonal, and the linear degree map.
Yes. The result is fractional only, and the text says so.

**(b) LP feasible ⇔ EG on sorted integer b with even sum.**
*Check.* ⇐ is Theorem F.
For ⇒, Koren's facet theorem is not needed:
* x is a fractional graph, so b ∈ conv(degree sequences).
* For the fixed sorted b and each k, the sets A = top k, B = {i > k : b_i ≥ k} and C = the rest give a linear
  inequality, Σ_A − Σ_C ≤ k(k−1) + k|B|, that is valid for every degree sequence (count the edges at A).
* That inequality evaluated at b is exactly EG at k.
* With even sum, b is graphical by the EG theorem.

**NO GAP FOUND.**
Test: rod LP solved for every sorted b with entries in [0, M−1] and even sum, M ≤ 8 (3,235 at M = 8): LP-feasible
⇔ EG, 0 disagreements.

*Wording flag.* "every Hall/Farkas cut of the rod LP on the chamber is an EG inequality" overstates the result. What
is shown is that a sorted b has a Farkas certificate iff some EG inequality fails. Not every certificate vector w is
an EG inequality.

**(c) Lemma R1** (k^M, kM even, 0 ≤ k ≤ M−1, via the circulant with S = {1..⌊k/2⌋} ∪ {M/2 if k odd}).
*Check.* The diagonals used are distinct: ⌊k/2⌋ ≤ (M−1)/2 < M/2 < M−d, and for k odd, ⌊k/2⌋ ≤ M/2 − 1. Each
vertex gets 2 per pair and 1 from the matching. **NO GAP FOUND.**
Test: the construction coded from the text, M ≤ 40, all k: 0 failures.

**Lemma R2** (k^a (k−1)^{M−a}, 0 < a < M, graphical). **GAP**, repaired.

*The gap.* The text sends every case with k ≥ M−2 to complement-reversal and says the image "falls in the first
case". That is false when M is odd and k = M−2:
* M odd forces k odd, so (k−1)M is even.
* The image has k′ = 2, and (k′−1)M = M is odd.
* So the image is again routed to complement-reversal, which maps it back: the proof loops.

Smallest instance: M = 3, k = 1, a = 2, b = (1,1,0). Next: M = 5, k = 3, a = 2, b = (3,3,2,2,2). Coded literally,
the written split loops on 381 of the 10,070 graphical sequences with M ≤ 40, including small M where
k − 1 ∈ {0, 1}.

*Repair.*
* The first case fails only when k = M−1 and M is even: ⌊(k−1)/2⌋ = ⌊(M−1)/2⌋ requires k − 1 = M − 2 with M even.
* So route to complement-reversal only when (k−1)M is odd, or when k = M−1 with M even.
* If (k−1)M is odd: M is odd and k is even, k ≥ 2. Then k′ = M−k is odd, so (k′−1)M is even and k′ ≤ M−2.
* If k = M−1 with M even: then k′ = 1 and a is even (parity), so a′ = M−a is even. Case 1 applies with the empty
  0-regular circulant plus the rod t_{a′/2}.

With this split the lemma is **Proved** (by the argument above).
Test: the repaired split coded from scratch, every graphical k^a (k−1)^{M−a} with M ≤ 60: 0 failures.

The authors' `nearreg.py` already implements a correct split: it tries case 1 whenever the circulant exists and
falls back only otherwise. So their machine check (M ≤ 40) is valid. Only the written case analysis is wrong.

## Summary of required edits (for the authors)

1. NOTES §1a: replace "crossing the gap" by "ending right of gap j" in the equivalent form and in the H-degree count
   (G1, G2).
2. ROBINHOOD §1: add the two-line polynomial argument for non-unit two-rod moves before "L1 ≥ 4" (G4a).
3. POLY §5 R2: fix the case split as above (G5c).
4. Wording: GRAPHICAL §2a, "every EG inequality tight" should become "EG tight for k ≤ m(b)"; POLY §2, "every Farkas
   cut is an EG inequality" should become "a sorted b is LP-infeasible iff an EG inequality fails".
5. Have the BSS statement and the facts 1–3 citations checked against source texts by someone with network access.
