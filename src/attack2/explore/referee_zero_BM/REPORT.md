<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BM: verdict on §2 of src/attack2/explore/zero/REPORT.md

I found no mathematical gap and no counterexample in 2.1 to 2.7. I did find wording and compression problems in 2.3, 2.5 and 2.7, plus a status-word conflict. None of them changes a result. I reconstructed each proof by hand before writing code. The code is my own and is in src/attack2/explore/referee_zero_BM/. I did not read referee_zero_BJ. Nothing was committed or pushed.

PER STATEMENT

2.1 Leaf peel: NO GAP FOUND.
- (⇒) The edge of length m must be 0–m, so f(w)=m. T−v then sits on labels 1..m with lengths 1..m−1. Subtracting 1 and complementing puts w on 0.
- (⇐) Every step reverses. T=K_2 is fine, since T−v is one vertex at label 0.

2.2(a) Leaf carries 0 implies its neighbour does: NO GAP FOUND.
- It follows from 2.1 plus "a leaf added at the vertex labelled 0 takes label m".
- The path example checks: peeled labels 2,0,1, then complemented 0,2,1.

2.2(b) Pendant paths: NO GAP FOUND, with one wording fix.
- It needs L ≥ 1 (L=0 is trivial), and w may itself be a leaf. Then T is a path, T−{p_0..p_{L−1}} is a single vertex, and the claim is still true.
- Iterate 2.1 L times. At each step p_i is a leaf of the remaining tree because deg p_i = 2.
- The K_{1,2} example checks: lengths 1,2,3,4.

2.3 Divisor rule: NO GAP FOUND in the statement, the construction or the converse. The proof is compressed and needs these fixes:
- (i) The step "φ is a bijection from Z onto (Z\{d})∪{y}" is the heart of the proof and is not derived. The derivation is as follows.
  - Putting all leaves of [1,m−1]\{y} on the centre at m would give lengths [1,m−1]\{d}.
  - Moving Z to the centre at y replaces {m−z} by {|y−z|}.
  - The required length set is [1,m−1]\{y}. This forces y ∈ {m−z : z∈Z}, so d ∈ Z, and it gives {|y−z|} = {m−z, z≠d} ∪ {d}.
  - That is exactly φ(Z) = (Z\{d}) ∪ {y}.
  - Injectivity holds because the lengths are distinct. It is a property of φ on Z, not of φ on [1,m−1] (φ(y+t) = φ(y−t)).
- (ii) The case y < m/2 (d > y) is never excluded explicitly. It is excluded as follows.
  - Then d lies in (y,m), where φ is a self-map of (y,m).
  - The chain from d can therefore never reach y.
  - So y ≥ m/2, equivalently d ≤ m/2.
  - Please add this sentence.
- (iii) "d ∈ Z" is false when y = m/2, because d = y is then the centre's own label. In that case the bijection is φ: Z→Z, the staircase is empty, and Z = U ⊂ (m/2, m) is closed under the mirror. The text's "same with an empty staircase" is correct but should say this.
- (iv) The chain argument has two steps that deserve a line each.
  - The chain from d ends at y. d is not in the image, y is not in Z, and φ is injective.
  - It must be the staircase d, 2d, …, y−d. The first step above y would stay above y.
  - The elements of Z not on the chain lie on cycles. A cycle cannot contain an element below y, so it lies in (y,m).
  - The fixed point (m+y)/2 is an integer iff m+y is even iff d is even.
- (v) "Forces d | m and d < m/2" and the rule's "d ≤ m/2" are consistent. The case d = m/2 comes from the y = m/2 case.
- (vi) The leaf count at the centre at m, m−2−|Z|, is automatically the other star's size. Either star may sit at y, which is the source of "a or b". This is not stated.
- Small cases hold: D(1,1) = P_5 (m=4, d=2, j=1), and D(a,b) with m prime fails because d=1 needs j=0 and a or b = m−2, which means the other star is empty.
- D(4,3) and D(2,1) both check.

2.4 Complete answer for D′: NO GAP FOUND.
- It is 2.2(b) with T−path = D(a,b). That holds even when L = 2 and b = 1, where the tree has two decompositions that give the same D(a,b).

2.5 Equivalence of (Z) and (Z°): NO GAP FOUND, with one wording fix.
- Z⇒Z°: a failing non-leaf end of a D′ must have L = 0, so T = D(a,b) and v is its centre.
- Z°⇒Z: peel leaves with 2.1. Failure persists through each peel. The induction stops at a failing non-leaf, because K_2 and K_1 never fail. By Z° the remaining tree is D(a,b) with v at its centre, so T = D′(a,b,L).
- Wording fix: Z° must read "T ≅ D(a,b) and v is its centre". Z° would be false under the weaker reading "v is the centre of some D(a,b) subtree".
- Z°⇒Z is only an outline ("peel leaves"). The induction above is the missing text.

2.6 D(a,1) with legs: NO GAP FOUND.
- Labelling: star centre at 0 with leaves 4..a+3, star centre at 1 with leaf 2, w at 3, and m=a+3 ≥ 4. The lengths are 1..m.
- At p=2 every edge crosses. All even lengths cross, so e=1 and d ∈ {1,2}.
- For u=w at label 3 ≥ p, d = 3−2+1 = 2, so Theorem P applies for all k ≥ 1.
- Wording: say "star centre at label 0 (not w)", and state that the Theorem P hypotheses are 2e=2 and d=2.
- The worked example matches: lengths 1..7.

2.7 One leg plus a path: NO GAP FOUND, with three wording fixes.
- The construction is correct: new lengths m, m−1, m−2, m−3 and R gives 1..m−4.
- Wording fix 1: "m" is the edge count of T plus the leg, which is |E(T)|+2. The statement never says so.
- Wording fix 2: the claim "k ≥ 2m+6" uses m = |E(T)|. That is 1 extra leg plus 2(m+2)+1 = 2m+5 from Corollary 15.5, which is correct. The two uses of m should be distinguished.
- Wording fix 3: R must have at least one edge, so that label 1 exists. R = {p_2} alone fails the hypothesis (T = P_3).
- The D′(4,1,2) example checks: lengths 1..11 and labels 0..11.

Status words
- The header says 2.1–2.7 are "Proved, own arguments, awaiting referees", but 2.3 is later tagged "Classical (Van Bussel's Theorem 3)". Per CLAUDE.md, pick one word per claim: "Classical (cite), own proof" for 2.3, and "Proved" only after two referees.
- 2.5 is an equivalence that is Proved. Its (Z) side is a Conjecture, which the text already says.

CHECKS RUN (all in src/attack2/explore/referee_zero_BM/)

1. `python3 leaf.py 10`. This is a generic backtracking search over all trees on 2..10 vertices, using networkx for the tree list. It tests 2.1, 2.2(a), 2.2(b) and the complement symmetry. Output: "pairs checked 1912 failures 0".
   - Bad-vertex counts: n=6..10 give 1,1,4,3,5. These are vertices, not orbits. The orbit counts 1,1,3,3,4 agree after identifying the symmetric ends of D′(2,1,2) and D′(3,2,2).
   - The complement check (carries 0 iff carries m) held for all trees with n ≤ 8.
2. `g++ -O2 -o dsearch dsearch.cpp && ./dsearch 20`. This is an exhaustive generic search for a labelling of D(a,b) with w = 0, for all a+b ≤ 20 (m ≤ 22), compared with the divisor rule 2.3 as written. Output: "pairs 100, labellable 57, disagreements 0".
   - The failing lists match the report. For example m=9: (5,2); m=11: (8,1),(7,2),(6,3),(5,4); a+b=12: (11,1),(9,3).
   - The a+b=26 run did not finish and was stopped.
3. `python3 divisor.py 120 18`.
   - Every allowed (d, j) from m = 4 to 120, 3679 constructions in all, gives a valid labelling. Output: "constructions checked 3679 bad 0".
   - For every m ≤ 18 I enumerated all Z ⊂ [1,m−1]\{y} for all y. The solution set is exactly the predicted one: y ≥ m/2, staircase plus mirror-closed U, including y = m/2. Output: "structure test m<= 18 labellings 117 mismatching m's 0".
4. `python3 dprime.py 14`, using `pin.cpp` (generic pinned search). It builds D′(a,b,L) for every n from 6 to 14 and compares "end carries 0" with rule 2.3. Output: "D' cases n<= 14 : 124 mismatches 0". The n ≤ 15 run was too slow, so I stopped it.
5. `python3 legs.py`.
   - 2.6: I built the labelling and Theorem P's nested-pair legs for a = 1..40 and k = 1..15, and checked each from the definition. Output: "2.6 cases 600 failures 0". The example a=2, k=1 reproduces the report's edge list.
   - 2.7: I built the construction for all trees R on 2..9 vertices, every p_2, and up to 3 graceful labellings of R with p_2 at 1 (2128 constructions). Output: "2.7 constructions 2128 failures 0".
   - 27 (R, p_2) pairs have no labelling with p_2 at 1 and were skipped.
6. `python3 examples.py`. The worked examples in 2.1, 2.2(b), 2.3 (D(4,3)) and 2.7 (D′(4,1,2)) all check with the report's numbers.

I did not check Theorem P's proof, Corollary 15.5, or Van Bussel's tables independently. I used them as cited. Only 2.6 depends on Theorem P (as a one-line application, verified by construction for a ≤ 40, k ≤ 15). 2.7 and the table around it depend on Corollary 15.5.
