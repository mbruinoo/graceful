# Referee report graph_B (rankdeg items G1–G5), 20 Dec 2026

**Verdicts.**
G1: GAP, repaired. The "equivalent form" in NOTES §1a is false, and the T1 argument there rests on it.
G2: NO GAP FOUND. My own proof is below.
G3: (a) NO GAP FOUND; (b) NO GAP FOUND; (c) NO GAP FOUND; (d) NO GAP FOUND.
G4: (a) NO GAP FOUND, with one small unargued step that I repair; (b) NO GAP FOUND; (c) NO GAP FOUND;
(d) NO GAP FOUND (one side condition is missing from the wording).
G5: (a) NO GAP FOUND; (b) NO GAP FOUND (two wording overclaims); (c) R1 NO GAP FOUND, R2 GAP (the routing in
the case split is circular; repaired in a few lines).

All items were reached. Every test below is my own code (Python, written from the definitions). I did not reuse
`check.py`, `orders.cpp`, `nearreg.py`, `drops.py` or any other author script. The source is at the end.
Notation: M brackets of lengths 1..M on slots 0..M (bracket d starts at a_d), or a shift-closed graph on
vertices 0..M−1 with rods t_d.

---

## G1. NOTES.md §1a–1b

**Claims as restated.**
(i) For any bracket vector (one bracket of each length 1..M on slots 0..M) and each gap j = 0..M−1,
b_j := Σ_{i>j}(δ_i − 1) = 2R_j + c(j) − (M − j).
(ii) "Equivalently" b_j = R_j + #{brackets over gap j with length ≤ j}.
(iii) The EG parity clause on the post-insert profile b' is exactly "e is even". Here e = k + d − (m+1),
where k is the number of old brackets over the insertion gap, d is the leaf length, and the new line has m+2 dots.
This matches the excess c(x) + d − (m'−1) of `src/stuckwhy/NOTES.md` §1a with m' = m+2.

**Verdict: GAP (repairable, repaired below).**

* (i) is correct. Σ_{i>j} δ_i counts bracket ends right of gap j: 2 per bracket wholly right, 1 per crossing
  bracket. There are M − j dots right of the gap.
* **(ii) is false.** The smallest counterexample is a graceful line of a tree, the star K_{1,3} on 4 dots:
  brackets 2–3, 1–3, 0–3, so a = (2,1,0) and δ = (1,1,1,3). At j = 1, b_1 = 0 + 2 = 2. But R_1 = 1 (bracket
  2–3), and no bracket over gap 1 has length ≤ 1, so (ii) gives 1. A second example is the path line 0–4–1–3–2
  at j = 1. Over all 40,319 (bracket vector, gap) pairs with M ≤ 7, (ii) is wrong on 15,446.
* The step "Brackets of length > j all end right of gap j, so equally …" drops the brackets of length ≤ j that
  lie wholly right of the gap. The H-degree count makes the matching slip: "a_d > j − d with d ≤ j, i.e. the
  bracket crosses the gap" is wrong, because a_d > j − d only says the *right end* is right of the gap. The two
  errors cancel, so T1 itself survives, but the written argument has a gap.

**Repair.** Replace (ii) by

  b_j = R_j + #{d ≤ j : a_d + d > j}   (brackets of length ≤ j whose right end is right of gap j).

*Proof.* All M − j brackets of length > j have right end ≥ d > j. So
Σ_{i>j} δ_i − (M−j) = #{right ends > j} + #{left ends > j} − #{d > j} = #{d ≤ j : right end > j} + R_j.
This is literally deg_H(j) = #{d : a_d > j} + #{d ≤ j : a_d > j − d} (see G2).

Other claims in §1a:
* "H is simple" is correct (see G2).
* The bijection between bracket vectors and shift-closed graphs is correct. The length-M bracket is forced
  (a_M = 0) and invisible in H, and Π_{d=1}^{M}(M−d+1) = Π_{d=1}^{M−1}(M−d+1) = M!.

**(iii) is correct.** Σ_j b_j = Σ_i i(δ_i − 1) = Σ_i iδ_i − M(M+1)/2. Also Σ_i iδ_i = Σ (left + right) =
Σ(2·left + length) ≡ Σ lengths (mod 2), for any multiset of M brackets. After the insert, M' = m+1 and the
length sum is m(m+1)/2 + k + d. Then (m+1)(m+2)/2 − m(m+1)/2 = m+1, so Σb' ≡ k + d − (m+1) = e (mod 2).
The EG parity clause is Σb' even, so the two coincide. Note that "the parity part of EG" means only the sum
clause; that is the claim, and no more is claimed.

**Test** (`g1.py`): all bracket vectors with M ≤ 7, every gap (40,319 pairs).
* (i): 0 failures.
* T1 and the corrected form: 0 failures.
* (ii): 15,446 failures; the first with all δ ≥ 1 is the star above.

## G2. Theorem 1 of Younso (hexagon:2612.01473v1), as in `check.py` / NOTES §1a

**Claim as restated.** Take M brackets of distinct lengths 1..M on slots 0..M, bracket d starting at a_d
(0 ≤ a_d ≤ M−d). Then (b_0, …, b_{M−1}) with b_j = Σ_{i>j}(δ_i − 1) is the degree sequence of the simple graph
H on {0, …, M−1} with edge set {(i, i+d) : 1 ≤ d ≤ M−1, 0 ≤ i < a_d}.

**Verdict: NO GAP FOUND** (in the statement; my own proof follows).

*Proof.*
1. H is well defined and simple. i < a_d ≤ M−d gives i + d ≤ M−1. d ≥ 1 rules out loops. A pair {u < v}
   determines d = v − u and i = u, so each pair arises at most once.
2. The degree of j counts edges (j, j+d), which need a_d > j, and edges (j−d, j), which need d ≤ j and
   a_d > j − d. So deg_H(j) = #{d : a_d > j} + #{d ≤ j : a_d + d > j}. (d = M never qualifies: a_M = 0 and
   M > j. This matches the H edge set, which stops at d = M−1.)
3. The first term is R_j, the number of brackets wholly right of gap j. The second is the number of brackets of
   length ≤ j with right end > j.
4. By the G1 repair, this is b_j. ∎

The theorem is correct. The paper's own status (AI-generated, unverified) does not matter for this statement.
It is also not new in substance: it is the identity above. T2 was not in my brief and was not refereed.
**Test:** as in G1; deg_H = b on all 40,319 pairs, M ≤ 7.

## G3. GRAPHICAL.md

### (a) Side conditions

**Claims.** For δ_0..δ_m ≥ 0 with Σδ = 2m, M = m:
* b_{j−1} − b_j = δ_j − 1 for 1 ≤ j ≤ m−1;
* b_{m−1} = δ_m − 1;
* b_0 = m − δ_0.

Hence b is nonincreasing with entries in [0, M−1] if and only if every δ_i ≥ 1, and this is a bijection. Without
positivity the equivalence (EG ⇔ bracket vector) fails, and the smallest failure is (3,0,1,2) and its mirror on
4 dots.

**Verdict: NO GAP FOUND.**
* The three identities are immediate from the definition (the last uses Σ_{i≥1} δ_i = 2m − δ_0).
* Nonincreasing ⇔ δ_1..δ_{m−1} ≥ 1. Given that, entries in [0, M−1] ⇔ b_{m−1} ≥ 0 and b_0 ≤ M−1 ⇔ δ_m ≥ 1
  and δ_0 ≥ 1.
* The inverse map δ_0 = m − b_0, δ_j = b_{j−1} − b_j + 1, δ_m = b_{m−1} + 1 sums to 2m. So it is a bijection.
* The (3,0,1,2) argument is correct. Slot 0 of degree 3 forces brackets 1, 2 and 3 to start at 0, which puts
  degree ≥ 1 on slot 1.
* Minimality holds: at 3 dots no zero-slot profile passes EG.

**Test** (`t.py`): all profiles on K = 3..8 dots.
* Zero-slot profiles that pass EG (as a multiset) and have no bracket vector: 0/0, 4/2, 31/19, 207/131,
  1320/886, 8434/5700 for K = 3..8. This matches the table exactly.
* The first failure found is (2,1,0,3), the stated mirror.
* Positive profiles: EG ⇔ bracket vector with 0 mismatches for K ≤ 8 (this is Conjecture G evidence, not part
  of the side-condition claim).

### (b) Threshold sequences have shift-closed realisations

**Claim.** If b is a nonincreasing threshold sequence, the threshold graph labelled by nonincreasing degree is
shift-closed.

**Verdict: NO GAP FOUND.** The classical fact used: in a threshold graph the vicinal preorder (u ≽ v iff
N(v) ⊆ N[u]) is total. Chvátal–Hammer 1977 and Mahadev–Peled 1995 are the right sources.

The text uses the form "deg u ≥ deg v ⇒ N(v)∖{u} ⊆ N[u]". I checked that this follows from totality.
* Vicinal ≽ implies degree ≥.
* If deg u ≥ deg v but v ≽ u, the degrees are equal and the inclusion N(u) ⊆ N[v] becomes an equality
  (separate cases for u ~ v and u ≁ v). So u ≽ v as well.

The two-step argument (j ∈ N(i'), then i' ∈ N(j')) is correct. It uses i' ≤ i < j, so j ≠ i'. Ties in the
degree labelling are harmless, because only degree comparisons are used. Uniqueness of the realisation is not
needed for the claim.

Wording: "every Erdős–Gallai inequality is tight" overstates the classical characterisation. Only the
inequalities for k up to the Durfee size are tight (Hammer–Ibaraki–Simeone). The parenthesis "corrected-Ferrers
sense" half-covers this. It does not affect the proof, which uses only "degree sequence of a threshold graph".

**Test** (`t2.py`): threshold graphs built by isolated/dominating additions, M = 2..8. There are 2^{M−1} sequences
for each M, and each has **exactly one** shift-closed realisation (fibre 1).

### (c) Reduction of G to the Robin Hood Lemma

**Claim.** Robin Hood Lemma ⇔ Conjecture G, using three classical facts:
1. graphical sequences form a down-set under majorisation (fixed sum and length);
2. maximal graphical sequences are exactly the threshold sequences;
3. b ⪯ c is reachable from c by sorted unit transfers.

**Verdict: NO GAP FOUND.** Notes on the facts:

* **Fact 2.** Classically this is stated for partitions of 2e with the length not fixed, while here the length is
  M. That is harmless: b ⪯ c implies that c has no more nonzero parts than b, so the threshold c above b fits in
  M entries, padded with zeros. Every graphical b lies below some maximal graphical c (finite poset), and that c
  is threshold.
* **Citations.** Merris–Roby, "The lattice of threshold graphs", JIPAM 6(1) (2005) art. 2, defines maximal
  graphic partitions in exactly this sense (https://emis.univie.ac.at/journals/JIPAM/article471.html). A 2015
  paper restates "the maximal graphic lists are precisely the threshold sequences" as known
  (arXiv:1508.00045, https://arxiv.org/abs/1508.00045). I could not open Hammer–Ibaraki–Simeone 1978 or
  Peled–Srinivasan 1989. They are the standard sources and plausible, but I did not check them.
* **Fact 1** (Ruch–Gutman 1979; Merris) is the standard statement. Not opened.
* **Fact 3.** Muirhead / Marshall–Olkin–Arnold 5.D give transfers. The sortedness of intermediates is most
  cleanly obtained from Brylawski 1973: in the dominance lattice every interval has a maximal chain of covers, and
  covers are sorted unit transfers. ROBINHOOD.md cites Brylawski; GRAPHICAL.md should too. The chain lies in
  partitions with at most M parts, by the same length remark as above.
* **Chain argument.** Threshold c is realised (b), and each sorted transfer keeps realisability (lemma).
  Converse: b ⪯ c with c graphical gives b graphical by Fact 1, then G applies. Entries ≤ M−1 are automatic from
  graphicality.

### (d) The perfect matching 1^{2k} has a unique realisation

**Verdict: NO GAP FOUND.**
1. deg(0) = #{d : t_d ≥ 1} = 1, so there is one diagonal d with t = t_d ≥ 1.
2. The covered vertices are [0,t) ∪ [d, d+t). Degree ≤ 1 forces disjointness, t ≤ d.
3. Covering all 2k vertices once forces 2t = 2k and [0,k) ∪ [d,d+k) = [0,2k), so d = k.

**Test** (`t2.py`): the realisations of 1^M for M = 2, 4, 6, 8 are exactly t_{M/2} = M/2, with every other rod 0.

## G4. ROBINHOOD.md

### (a) Swings; no two-rod exchange keeps all degrees

**Claim.** Suppose a change t_d += 1, t_e −= 1 (d ≠ e) moves exactly one unit of degree from i to j with i < j.
Then it is a swing: the removed top edge of diagonal e and the added next edge of diagonal d share exactly one
vertex w, and the other ends are i (removed) and j (added). Also, no change of two rods keeps every degree.

**Verdict: NO GAP FOUND, with one small repair.**
* The four-case table is correct. I rechecked the conditions in each row, and that the fourth row needs j < i.
  If the two edges shared both vertices they would have the same difference, so d = e.
* The corollary's "so any degree-preserving move changes at least three rods" does not follow from "L1 ≥ 4" as
  written. L1 = 4 also allows two rods each changed by ±2, and the text only treats ±1.
* **Repair (one line, all amounts):** if t_d += s and t_e −= s keep the degrees, then in generating functions
  z^x(1+z^d)(1−z^s)/(1−z) = z^y(1+z^e)(1−z^s)/(1−z). Cancelling gives z^x(1+z^d) = z^y(1+z^e), so x = y and
  d = e.

**Test** (`t3.py`): every shift-closed graph with M ≤ 8 (46,230 graphs for M = 3..8), every pair of rods and every
amount s. Results:
* 0 two-rod changes preserve degrees;
* every unit move of the form −e_i + e_j with i < j is a swing (0 exceptions).

### (b) Drop identity

**Claim.** For 0 ≤ v ≤ M−2:

  deg v − deg(v+1) = r(v) − [(0,v+1) ∈ E] = a(v+1) − [(v,M−1) ∉ E].

**Verdict: NO GAP FOUND.** Every set identity for F(v), B(v) checks.
* B(v+1)∖B(v) = {v+1} exactly when t_{v+1} ≥ 1.
* Each top edge contains v at most once.
* For the second form, I checked that complement-reversal maps diagonal d's next edge to the image diagonal's
  top edge. It maps "(v, M−1) is a non-edge" to "(0, M−1−v) is an edge", and deg' = M−1−deg on reversed
  vertices.

**Test** (`t3.py`): both forms on every graph with M ≤ 8 and every v. 0 failures.

### (c) Big-gap corollary

**Claim.** If t realises a sorted c and g = c_i − c_{i+1} ≥ M/2, then t has a swing i → i+1.

**Verdict: NO GAP FOUND.**
* r(i) ≥ g and a(i+1) ≥ g, from (b).
* Far ends are distinct across diagonals (i + d1 ≠ i − d2).
* The edge {i, i+1} costs at most one element in total. If it is the top edge of diagonal 1 it is not the next
  edge, and i ∈ W_a needs the next edge of diagonal 1 to be {i, i+1}.
* Pigeonhole: 2g − 1 ≥ M − 1 > M − 2.
* The two diagonals differ, and the moves are legal: the top edge exists, and the next edge lies in range.
* Sortedness of b is not needed.

**Test** (`t3.py`): every sorted realisation with M ≤ 8 and every i with 2g ≥ M (160 cases). A swing i → i+1
exists in every case. Sharpness at M = 8: c = (4,4,1^6), i = 1 has 4 realisations, and **none** has a swing 1 → 2
(`t4.py`), so the text's "from some realisation" is if anything an understatement.

### (d) Circulants realise regular sequences

**Verdict: NO GAP FOUND.**
* The 2-regularity count for a full pair (d, M−d) with d < M/2 is right.
* t_{M/2} = M/2 is a perfect matching.
* Distinct diagonals give a simple union.

Wording: the side condition **k ≤ M−1** is missing in ROBINHOOD.md ("every k-regular sequence k^M with kM even").
It is needed to have ⌊k/2⌋ (+ the matching) distinct diagonals below M/2. POLY.md Lemma R1 states it.

**Test** (`t2.py`): R1's t gives exactly k^M for all k ≤ M−1 with kM even, M ≤ 8.

## G5. POLY.md

### (a) Theorem F (fractional form)

**Claim.** Every nonincreasing graphical b of length M is the degree vector of some x ∈ [0,1], nonincreasing
along each diagonal.

**Verdict: NO GAP FOUND.** Citation check: Bhattacharya–Sivasubramanian–Srinivasan, *The polytope of degree
partitions*, Electron. J. Combin. 13 (2006) R46 (https://doi.org/10.37236/1072, arXiv:math/0512402). It is
about degree partitions, meaning weakly decreasing degree sequences of graphs on n vertices, zeros allowed. Its
main theorem says the extreme points of their convex hull are exactly the threshold partitions, 2^{n−1} of
them; I checked this against the arXiv abstract and the Crossref record. So step 1 is exactly the cited theorem.

Averaging preserves what is needed:
* [0,1] bounds and monotonicity along each diagonal are convex conditions;
* the degree map is linear;
* each x^(k) is a 0/1 monotone point, by G3(b).

The proof is complete for all M.

### (b) LP feasible ⇔ EG on sorted even-sum b

**Verdict: NO GAP FOUND.** Direction ⇐ is Theorem F. For ⇒:
* Q_M ⊆ D_M, because the degree map of the complete graph is linear and [0,1]^E = conv{0,1}^E.
* Every point of D_M satisfies the valid inequalities Σ_A b − Σ_C b ≤ |A|(|A|−1) + |A||B|; validity for each
  degree sequence is elementary.
* With A the first k vertices, B = {i > k : b_i ≥ k} and C = {i > k : b_i < k}, this is exactly the k-th EG
  inequality.

So only *validity* is needed, not Koren's facet theorem. The attribution to Koren of "lattice points of D_M with
even sum are degree sequences" is fine but not required.

**Wording overclaims:**
1. The opening says "the LP relaxation is feasible exactly on the Erdős–Gallai sequences". The even-sum
   hypothesis is missing there. Without it the statement is false: b = (1,1,1) (M = 3) has odd sum, yet the
   triangle with weights ½ is a monotone fractional point realising it.
2. "**every Hall/Farkas cut of the rod LP on the chamber is an EG inequality**" is stronger than what is shown.
   What is shown is that a Farkas certificate *exists* exactly when some EG inequality fails. Nothing says that
   each certificate w is (a multiple of) an EG normal.

### (c) Lemma R1 and Lemma R2

**R1 verdict: NO GAP FOUND.** d ≤ ⌊k/2⌋ ≤ (M−1)/2 makes all d, M−d distinct. For k odd, M is even and
(k−1)/2 < M/2. k = M−1 with M even gives K_M.

**R2 verdict: GAP in the case split (the construction is right; the routing is circular). Repaired.**

The case-1 construction is correct:
* the matching rod t_{a/2} = a/2 lies within range since a < M;
* diagonal a/2 must be empty in the circulant, which "avoid a/2 and M − a/2" ensures;
* a/2 ≠ M/2.

The counting is imprecise, but harmlessly so. Case 1 fails only when ⌊(k−1)/2⌋ ≥ ⌊(M−1)/2⌋, that is
**only when k = M−1 and M is even**, not "k ≥ M−2".

The routing is the real gap. The text routes "(k−1)M odd, or k ≥ M−2" to complement-reversal and claims the image
"falls in the first case". That is false:
* **M = 5, b = (3,3,2,2,2)** (k = 3, a = 2). k ≥ M−2, so it is sent to b' = (2,2,2,1,1) with k' = 2. Then
  (k'−1)M = 5 is odd, so b' is sent back. The argument never terminates.
* Also (M,k,a) = (5,2,1), (3,1,2), (4,2,2), (5,3,4), (7,2,1).
* Over M ≤ 30 the written routing loops on 211 of the 4,165 graphical instances.

b = (3,3,2,2,2) is realised directly by case 1: the pentagram (diagonals 2 and 3 full) plus the edge (0,1).

**Repair.**
* Use case 1 whenever (k−1)M is even, unless k = M−1 and M is even.
* Otherwise apply complement-reversal: k' = M−k, a' = M−a.
  * If (k−1)M is odd, then M is odd and k is even, so (k'−1)M is even and M is odd: case 1 applies.
  * If k = M−1 with M even, then k' = 1: case 1 applies for M ≥ 4. M = 2 has no instance.

`nearreg.py` actually does "try case 1, else complement", which is this repaired routing. That is why its
machine check passed while the prose is wrong.

**Test** (`t4.py`): my own implementation of the repaired routing builds every graphical k^a(k−1)^{M−a},
M ≤ 30 (4,165 sequences), with 0 failures on recomputed degrees.

---

## Flags (beyond the verdicts)

* NOTES §1a "**Proved** (this counting is the whole argument)" sits on the false intermediate form (G1). The
  status of T1 is fine after the repair; the text should be corrected.
* GRAPHICAL §2b fact 3 should cite Brylawski for sorted intermediates.
* POLY §2 opening: add "with even sum". POLY §2 Farkas sentence: weaken to "a certificate exists iff some EG
  inequality fails".
* ROBINHOOD §2 regular sequences: add k ≤ M−1.
* No dependence on an unproved fact was found in any item marked **Proved**. G3(c) is a conditional equivalence
  and is labelled as such.

## My test code (independent; run with python3 from one directory; t2–t4 load helpers from t.py)

### g1.py
```python
# independent: bracket vectors on M+1 dots, check T1 and NOTES 1a alternative form
from itertools import product
bad_alt=bad_t1=bad_first=tot=0; ex=None
for M in range(1,8):
  for a in product(*[range(M-d+1) for d in range(1,M+1)]):
    br=[(a[d-1],a[d-1]+d,d) for d in range(1,M+1)]
    dl=[0]*(M+1)
    for l,r,d in br: dl[l]+=1; dl[r]+=1
    for j in range(M):
      b=sum(dl[i]-1 for i in range(j+1,M+1))
      R=sum(1 for l,r,d in br if l>j); c=sum(1 for l,r,d in br if l<=j<r)
      if b!=2*R+c-(M-j): bad_first+=1
      alt=R+sum(1 for l,r,d in br if l<=j<r and d<=j)
      cor=R+sum(1 for l,r,d in br if r>j and d<=j)
      # H degree
      E=set()
      for d in range(1,M):
        for i in range(a[d-1]): E.add((i,i+d))
      deg=sum(1 for (u,v) in E if j in (u,v))
      tot+=1
      if alt!=b:
        bad_alt+=1
        if ex is None and min(dl)>=1: ex=(M,a,j,b,alt)
      if deg!=b or cor!=b: bad_t1+=1
print(tot,"first form bad",bad_first,"alt bad",bad_alt,"T1/corrected bad",bad_t1,"positive ex",ex)
```

### t.py
```python
from itertools import product
def graphical(seq):
    s=sorted(seq,reverse=True); n=len(s)
    if any(x<0 or x>n-1 for x in s) or sum(s)%2: return False
    for k in range(1,n+1):
        if sum(s[:k])>k*(k-1)+sum(min(x,k) for x in s[k:]): return False
    return True
def degs(M,t):
    d=[0]*M
    for dd in range(1,M):
        for i in range(t[dd-1]): d[i]+=1; d[i+dd]+=1
    return d
def allt(M): return product(*[range(M-d+1) for d in range(1,M)])
# G3a: profiles with zero slot on K dots (K=4..8) passing EG (b as multiset) and bracket-vector realisability
for K in range(3,9):
    m=K-1; M=m
    prof=set()
    for a in product(*[range(m-d+1) for d in range(1,m+1)]):
        dl=[0]*(m+1)
        for d in range(1,m+1): dl[a[d-1]]+=1; dl[a[d-1]+d]+=1
        prof.add(tuple(dl))
    pas=nob=0; posbad=0; smallest=None
    def comps(n,k):
        if k==1: yield (n,); return
        for x in range(n+1):
            for r in comps(n-x,k-1): yield (x,)+r
    for p in comps(2*m,K):
        b=[sum(p[i]-1 for i in range(j+1,m+1)) for j in range(m)]
        g=graphical(b)
        if min(p)>=1:
            if g != (p in prof): posbad+=1
        elif g:
            pas+=1
            if p not in prof:
                nob+=1
                if smallest is None: smallest=p
    print("K",K,"zero-slot passEG",pas,"no bracket vec",nob,"positive mismatches",posbad,"first",smallest)
```

### t2.py
```python
from itertools import product
import sys
exec(open('t.py').read().split('# G3a')[0])
def thresholds(M):
    # build threshold graphs by adding isolated/dominating vertices; return sorted degree seqs
    res=set()
    for ops in product([0,1],repeat=M-1):
        adj=[set()]
        for o in ops:
            v=len(adj); adj.append(set())
            if o:
                for u in range(v): adj[u].add(v); adj[v].add(u)
        res.add(tuple(sorted((len(a) for a in adj),reverse=True)))
    return res
for M in range(2,9):
    fib={}
    for t in allt(M):
        d=tuple(degs(M,t)); fib.setdefault(d,[]).append(t)
    sortedg=[b for b in product(range(M),repeat=M) if all(b[i]>=b[i+1] for i in range(M-1)) and graphical(b)]
    miss=[b for b in sortedg if b not in fib]
    th=thresholds(M)
    thbad=[c for c in th if len(fib.get(c,[]))!=1]
    # G3d matching
    mt=None
    if M%2==0: mt=fib.get(tuple([1]*M))
    # G4d / R1 circulants: k^M
    r1bad=0
    for k in range(M):
        if k*M%2: continue
        t=[0]*(M-1)
        for d in range(1,k//2+1): t[d-1]=M-d; t[M-d-1]=d
        if k%2: t[M//2-1]=M//2
        if degs(M,t)!=[k]*M: r1bad+=1
    print(M,"sorted graphical",len(sortedg),"unrealised",len(miss),"thresholds",len(th),"threshold fibre!=1",len(thbad),"matching realisations",mt,"R1 bad",r1bad)
```

### t3.py
```python
from itertools import product
exec(open('t.py').read().split('# G3a')[0])
for M in range(3,9):
    alltt=[list(t) for t in allt(M)]
    nswing_bad=two_keep=drop_bad=gap_bad=gap_cases=0
    for t in alltt:
        dg=degs(M,t)
        E=set((i,i+d) for d in range(1,M) for i in range(t[d-1]))
        # drop identity
        top={d:(t[d-1]-1,t[d-1]-1+d) for d in range(1,M) if t[d-1]>=1}
        nxt={d:(t[d-1],t[d-1]+d) for d in range(1,M) if t[d-1]+d<=M-1}
        for v in range(M-1):
            r=sum(1 for e in top.values() if v in e); a=sum(1 for e in nxt.values() if v+1 in e)
            if dg[v]-dg[v+1]!=r-((0,v+1) in E) or dg[v]-dg[v+1]!=a-((v,M-1) not in E): drop_bad+=1
        # exchanges: two rods, any amounts
        for d in range(1,M):
            for e in range(1,M):
                if d==e: continue
                for s in range(1,M):
                    if t[d-1]+s>M-d or t[e-1]-s<0: continue
                    u=t[:]; u[d-1]+=s; u[e-1]-=s
                    du=degs(M,u); diff=[du[x]-dg[x] for x in range(M)]
                    if all(x==0 for x in diff): two_keep+=1
                    if s==1 and sorted(diff)==[-1]+[0]*(M-2)+[1]:
                        i=diff.index(-1); j=diff.index(1)
                        if i<j:
                            # must be a swing: removed top edge of e and added next edge of d share a vertex w
                            rem=top[e]; add=nxt[d]
                            w=set(rem)&set(add)
                            if not(len(w)==1 and set(rem)-w=={i} and set(add)-w=={j}): nswing_bad+=1
        # big gap lemma, sorted c
        if all(dg[x]>=dg[x+1] for x in range(M-1)):
            for i in range(M-1):
                if 2*(dg[i]-dg[i+1])>=M:
                    gap_cases+=1
                    ok=any(set(top[e])-{i}==set(nxt[d])-{i+1} and len(set(top[e])-{i})==1 and i in top[e] and i+1 in nxt[d] and d!=e
                           for e in top for d in nxt)
                    if not ok: gap_bad+=1
    print(M,"graphs",len(alltt),"non-swing unit moves",nswing_bad,"2-rod degree-keeping",two_keep,"drop bad",drop_bad,"biggap cases",gap_cases,"fail",gap_bad)
```

### t4.py
```python
exec(open('t.py').read().split('# G3a')[0])
def case1(M,k,a):
    # (k-1)M even, a even; (k-1)-regular circulant avoiding min(a/2, M-a/2), plus rod t_{a/2}=a/2
    h=a//2; forb=min(h,M-h); K=k-1
    S=[d for d in range(1,(M-1)//2+1) if d!=forb][:K//2]
    if len(S)<K//2: return None
    t=[0]*(M-1)
    for d in S: t[d-1]=M-d; t[M-d-1]=d
    if K%2: t[M//2-1]=M//2
    if t[h-1]!=0: return None
    t[h-1]=h
    return t
docloop=[]; bad=0; n=0
for M in range(2,31):
    for k in range(1,M):
        for a in range(1,M):
            b=[k]*a+[k-1]*(M-a)
            if not graphical(b): continue
            n+=1
            # doc routing
            if ((k-1)*M)%2==1 or k>=M-2:
                k2,a2=M-k,M-a
                if ((k2-1)*M)%2==1 or k2>=M-2: docloop.append((M,k,a))
            # corrected: try direct, else complement
            t=case1(M,k,a) if ((k-1)*M)%2==0 else None
            if t is None:
                t2=case1(M,M-k,M-a) if ((M-k-1)*M)%2==0 else None
                if t2 is None: bad+=1; continue
                t=[M-d-t2[d-1] for d in range(1,M)]
            if degs(M,t)!=b: bad+=1
print("instances",n,"corrected construction failures",bad,"doc routing circular:",len(docloop),docloop[:8])
# sharpness example M=8
from itertools import product
c=[4,4,1,1,1,1,1,1]; cnt=0; ns=0
for t in allt(8):
    if degs(8,list(t))==c:
        cnt+=1; t=list(t); ok=False
        for d in range(1,8):
            for e in range(1,8):
                if d!=e and t[d-1]+1<=8-d and t[e-1]>=1:
                    u=t[:];u[d-1]+=1;u[e-1]-=1
                    if degs(8,u)==[4,3,2,1,1,1,1,1]: ok=True
        ns+= not ok
print("c=(4,4,1^6) realisations",cnt,"with no swing 1->2:",ns)
```

