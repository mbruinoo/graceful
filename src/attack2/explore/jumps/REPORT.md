<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Jump multisets: what the literature has, a skew-shape picture, and supports with one side ≤ 2

The harness would not let me write `REPORT.md`, so the report is below. All files are in `/home/user/graceful/src/attack2/explore/jumps/`. Nothing outside that directory was edited, and nothing was committed.

## What was found

1. **The literature has this problem under another name, and it is NP-complete in general.**
   - A jump multiset is the *diagonal ("Toeplitz") X-ray* of a permutation matrix, also called its "displacement pattern" or "S-vector".
   - Recognising one is **NP-complete**. Two papers I read state this, citing Brunetti–Del Lungo–Gritzmann–de Vries (2008), which I did not open.
   - Our majorisation test is the known necessary condition ("permutohedral constraints").
   - The open conjecture in that literature is about multisets with **no repeated values**, not about interval supports.
   - I found no result on interval supports, so novelty of the interval-support Conjecture is not established. §1 separates what I opened from what I only saw cited.
2. **Lemma S (skew shapes)** — argument written, not refereed.
   - Take any two nondecreasing sequences `b ≤ c`. The column heights `c_i − b_i` of the skew shape between the two lattice paths, together with minus its row widths, form a jump multiset.
   - These are exactly the realisations whose up-arcs and down-arcs are each order-preserving. For derangements these are the 321-avoiding permutations (checked for n ≤ 8).
   - Ferrers diagrams, rotations `{u^v, (−v)^u}` and unimodal cycles are special cases.
3. **Theorem A (one side of the support ≤ 2)** — argument written, not refereed.
   - Suppose ΣX = 0, every negative element is −1 or −2, and the positive elements include 1, 2, …, max X. Then X is a jump multiset. The same holds with the signs exchanged.
   - So the interval-support Conjecture holds whenever `min(max X, −min X) ≤ 2`.
   - The proof builds the shape column by column, following an Euler trail in a small multigraph whose edge labels are the positive jumps.
   - The construction was run on every such multiset with |X| ≤ 24 (14,582, plus their mirrors) and on 20,000 random ones. Every output was checked by sorting its jumps.
4. **Interval-support Conjecture: the Observation bound moves from D ≤ 12 to nonzero part ≤ 24.**
   - It holds for every X whose nonzero part has at most **24** elements, with any number of zeros: 671,091 zero-free cases, checked exhaustively.
   - The exact decider `jm` agrees with brute force over all permutations on all 10,605 zero-sum candidates with D ≤ 8.
   - Every YES is re-checked.
5. **Where a general proof breaks.**
   - Lemma S is not enough. The smallest interval-support multisets with no order-preserving realisation have 15 elements: `{5,5,5,4,3,2,1,−6,−5,−4,−3,−2,−2,−2,−1}` and its mirror.
   - Every such failure up to 20 elements has `min(M, m) ≥ 5`.
   - Every induction I tried has to leave the interval-support class (§5).
6. **Conjecture G is not settled, but one route is closed.**
   - Q(a,b) never splits into two interval-support halves (argument written, not refereed). So even a proof of the interval-support Conjecture would not decide T this way.

## 1. Literature

**Opened and read (the relevant sections):**
- **G. Nordh, "Perfect Skolem sets"**, arXiv:math/0506155. Published in Discrete Math. 308 (2008) 1653–1664; I took that reference from Nordh 2017. I read §4:
  - Definition 14: the displacement pattern of π is the multiset {π(i) − i}.
  - Theorem 15: α is a displacement pattern iff {a_i + n} is a "perfect extremal multi Skolem set".
  - Corollary 16, necessary conditions: the m largest elements sum to at most m(n − m), plus a parity condition. The parity condition follows from sum 0.
  - Minimal counterexample to sufficiency: (2,2,2,−2,−2,−2).
  - Conjecture 18: for patterns with distinct entries, the necessary conditions are also sufficient.
  - Theorem 19: closure under negation (taking the inverse).
- **C. Bebeacua, T. Mansour, A. Postnikov, S. Severini, "On the X-rays of permutations"**, arXiv:math/0506334; ENDM 20 (2005) 193–203. I read pp. 1–3:
  - the X-ray definitions;
  - "deciding whether a word is the X-ray of a permutation is NP-complete", citing their reference [3].
- **G. Nordh, arXiv:1707.03928 (2017)**, read in full:
  - Toeplitz X-ray is the same as the diagonal X-ray;
  - the non-binary existence question is NP-complete;
  - Problem 14 asks for a polynomial recogniser for binary X-rays.
- **B. Li, Y. Liu, Y. Yao, "Binary X-rays of doubly stochastic matrices"**, arXiv:2608.01442 v2 (Sep 2026). I read §§1–3 and §5:
  - Question 1.1 is exactly our problem.
  - Proposition 1.3 (from [BMPS05], Prop. 4.1) is our majorisation.
  - They state NP-completeness, citing [BDGd08, Thm 2].
  - Theorem 1.7 proves the distinct-values conjecture for doubly stochastic matrices.
  - Their counterexample to a strengthened version, `{−8,−7,(−3)^5,1,7^3,8}`, does not have interval support.
- **Buhler–Eisenbud–Graham–Wright, "Juggling drops and descents"**, Amer. Math. Monthly 101 (1994) 507–519. I read the authors' HTML version:
  - Theorem 2: a sequence is jugglable iff i ↦ i + t_i mod n is a permutation.
  - The converse ("rearrangement") theorem is not in that version.
- **M. Jager, Utrecht bachelor thesis.** Its Theorem 5.4 is the "converse average theorem", attributed to Polster, *The Mathematics of Juggling* (2003), which I did not open. That is the Z_n setting, i.e. Hall's theorem.

**Seen cited only (not opened):**
- Brunetti, Del Lungo, Gritzmann, de Vries, TCS 406 (2008) 63–71: the NP-completeness source.
- Brualdi–Fritscher, "Hankel and Toeplitz X-rays of permutations", LAA 449 (2014) 350–380. ScienceDirect returned 403.
- Nordh, DAM 158 (2010) 964–966.
- M. Hall, Proc. AMS 3 (1952) 584–587.
- Lehmer (1970), enumerative.
- Davis–Schroeder, arXiv:2606.21532 (abstract only).

**Not checked:**
- Diaconis–Graham and Stanley: from memory these concern the footrule Σ|π(i) − i| and enumeration; I did not open them.
- Billey–Jockusch–Stanley (1993), on 321-avoiding permutations and skew shapes: from memory, not opened.

**Conclusion.** For permutations of an interval [1, D], the literature has:
- the necessary majorisation conditions;
- NP-completeness in general;
- the open conjecture for distinct values (Nordh; Bebeacua et al.);
- its fractional version, proved by Li–Liu–Yao (2026).

I found nothing about interval supports. For Z_n, Hall (1952) settles the question completely.

## 2. Lemma S

**Lemma S.** Let `0 ≤ b_1 ≤ … ≤ b_α ≤ β` and `0 ≤ c_1 ≤ … ≤ c_α ≤ β`, with `b_i ≤ c_i`. Put `w_y = #{i : b_i ≤ y < c_i}` for `0 ≤ y < β`. Then `{c_i − b_i} ∪ {−w_y}` is a jump multiset of size α + β.

*Proof.*
1. **Lower path.** Let the lower lattice path from (0,0) to (α, β) take its i-th east step at height `b_i`, and number its steps 1, …, α + β.
   - Just before its i-th east step, the path has made i − 1 east steps and `b_i` north steps. So that step is number `s_i = i + b_i`.
   - Just before the north step from height y to y + 1, it has made y north steps and exactly the east steps at heights ≤ y. So that step is number `x_y = y + 1 + #{b_i ≤ y}`.
   - Every step is one of these, so the `s_i` and `x_y` together are exactly `[1, α+β]`.
2. **Upper path.** In the same way, with east steps at heights `c_i`, the numbers `t_i = i + c_i` and `ℓ_y = y + 1 + #{c_i ≤ y}` together are exactly `[1, α+β]`.
3. **The permutation.** Set ρ(s_i) = t_i and ρ(x_y) = ℓ_y. This is a permutation of [1, α+β]. Its jumps are:
   - `t_i − s_i = c_i − b_i`;
   - `ℓ_y − x_y = #{c_i ≤ y} − #{b_i ≤ y} = −w_y`, using `b_i ≤ c_i`. ∎

Zero-height columns and zero-width rows give fixed points. Special cases:
- **Ferrers lemma:** with b ≡ 0, `λ' ∪ (−λ)` is a jump multiset for every partition λ.
- **Rotations:** a rectangle gives `{u^v, (−v)^u}`.
- **Unimodal cycles:** a ribbon gives a single unimodal cycle. For a zero-free X this happens exactly when ΣX⁺ = D − 1 and `|#{x ≥ 2} − #{x ≤ −2}| ≤ 1`.

Running `jm` with `ORD=1` searches exactly the Lemma S realisations.

## 3. Theorem A

Write P for the positive part, `n_1` and `n_2` for the numbers of −1's and −2's, `σ = ΣP = n_1 + 2n_2`, and `r = σ mod 2`.

*Proof.*
1. **Graph.** Each h ∈ P becomes an edge with label h, on vertices {0, …, K} with K = ⌊(M+1)/2⌋:
   - h = 2k + 1 gives the edge {k, k+1};
   - h = 2k gives a loop at k.

   Every label equals the sum of its endpoints. Since every odd value ≤ M is in P, the path 0–1–…–K is present, so the graph is connected.
2. **Parity.** Let O be the set of odd-degree vertices, T = ∅ (if r = 0) or {0, 1} (if r = 1), and F = O Δ T.
   - Each edge {k, k+1} has exactly one even endpoint, and loops add 2. So the number of even vertices in O is ≡ σ (mod 2).
   - By the handshake lemma, the number of odd vertices in O is also ≡ σ.
   - Hence F has an even number of vertices of each parity.
3. **Toggles.**
   - Within each parity class, pair the vertices of F consecutively.
   - For a pair (u, v) and each k = u+1, u+3, …, v−1, replace one loop at k by the edge {k−1, k+1}. The label 2k is unchanged.
   - The value 2k is in P, since 1 ≤ k ≤ K − 1 gives 2 ≤ 2k ≤ M. Each k is used at most once.
   - The parity changes telescope, so afterwards the odd-degree set is exactly T. The path edges are never touched, so the graph stays connected.
4. **Euler trail.** There is a trail 0 = v_0, v_1, …, v_α = r using every edge once.
   - The labels `h_i = v_{i−1} + v_i` are P in some order.
   - Put `o_i = v_i` for 1 ≤ i ≤ α − 1. Then `h_1 = o_1`, `h_i = o_{i−1} + o_i` for 1 < i < α, and `h_α = o_{α−1} + r`.
5. **Overlaps.** Since `n_1 ≡ r` (mod 2), we have `n_1 ≥ r`, so `n_2 ≤ (σ − r)/2 = Σo_i`. Choose integers `0 ≤ o'_i ≤ o_i` with `Σo'_i = n_2`.
6. **Shape.** Put `b_1 = 0`, `b_{i+1} = b_i + h_i − o'_i`, and `c_i = b_i + h_i`.
   - b and c are nondecreasing, and `b_i ≤ c_i`, so Lemma S applies.
   - Consecutive columns share exactly `o'_i` rows, so the columns cover all rows and every row has width ≥ 1.
   - Columns i and i + 2 are disjoint, since `b_{i+2} − c_i ≥ h_{i+1} − o_i − o_{i+1} = 0`.
   - So every row has width 1 or 2. Exactly `n_2` rows have width 2, and there are `n_1 + n_2` rows in all.
   - Lemma S gives X; zeros are appended as fixed points. ∎

**Sharpness check** (`m2_nonJM.py`, D ≤ 12). There are 47 zero-sum multisets with negatives in {−1, −2} that are not jump multisets. All 47 satisfy majorisation, and every one has a positive part missing some value in [1, M]. So the hypothesis on P is needed.

## 4. Observations

| claim | bound | status |
|---|---|---|
| Interval-support Conjecture | all zero-free multisets with \|X\| ≤ 24 (671,091), so any number of zeros is covered | **Observation** |
| Lemma S suffices | holds for \|X\| ≤ 14. Fails for 2, 6, 12, 24, 44, 78 multisets at sizes 15–20, all with `min(M,m) ≥ 5` | **Fails** at 15 |
| Symmetric multisets ±S with interval support have a Lemma S realisation | \|X\| ≤ 22 | **Observation** |
| For every negative value −s in X, some realisation has ρ(D) = D − s | \|X\| ≤ 14 (3,836 cases) | **Observation** |
| The same with ρ⁻¹(D) also prescribed | e.g. {2,1,−2,−1} | **Fails** |

Counts of zero-free interval-support multisets for sizes 2–24: 1, 0, 2, 2, 4, 6, 14, 22, 42, 78, 144, 270, 510, 952, 1808, 3430, 6512, 12418, 23724, 45386, 87036, 167174, 321556. All are jump multisets.

## 5. Dead ends, kept

- **Induction inside the interval-support class.** I combined:
  - fixed points;
  - unions;
  - unimodal cycles;
  - a unimodal cycle plus an interval-support rest;
  - **Lemma R**: if Y and Y′ are jump multisets of sizes a and b, then `(Y + b) ∪ (Y′ − a)` is one (inflation of the transposition 21).

  This still leaves 138 of the 586 cases of size 13 uncovered; the first is {±1, ±2, ±3}. The two 15-element failures have no such split either. Their realisations split as {1, −1} plus a rest with no ±1, so the induction has to leave the class.
- **Extending at position D.** Extension rules there leave dozens of cases unproved already at D = 9.
- **Greedy placement** fails on most cases, already on {1, 1, −1, −1}.
- **Extending Theorem A.** The Euler-trail argument needs rows of width ≤ 2. I found no analogue for width 3 or 4, although by the Observation above the shapes exist when `min(M,m) ≤ 4` (sizes ≤ 20).

## 6. Conjecture G

By the parity split, `2Q(O)` is a jump multiset iff `Q(O)` splits into two equal-size jump multisets.

**Lemma (argument written, not refereed).** For a < b, Q(a,b) has no split into two interval-support halves of size a + b.

*Proof.*
1. Say b lies in Y_1. Then Y_1 contains all of 1, …, b.
2. If −b were in Y_1 too, it would also contain −1, …, −b, so |Y_1| ≥ 2b > a + b. So −b is in Y_2, which then takes one copy of each of −1, …, −b.
3. That leaves Y_1 at most a negatives, from the single remaining copies of −1, …, −a. Their sum is at least −a(a+1)/2 > −b(b+1)/2.
4. The positives of Y_1 sum to at least b(b+1)/2, so ΣY_1 > 0, a contradiction. ∎

`gsplit.py` confirms that every T with a < b ≤ 9 and entry sum ≤ 12 has no such split. Some W and L have none either, e.g. W(1,2,4), L(3,1,1) and L(1,2,2).

**Splits into two Lemma S halves** (`gskew.py`):
- they exist for T(1,2), T(2,3), T(3,4), T(4,5), T(5,6), and for most W with c ≤ 5 and L with c ≤ 4;
- they do not exist for T(a,b) with b ≥ a + 2 (a < b ≤ 7), nor for W(1,2,5), W(1,2,6), W(1,3,6), L(4,1,1), L(5,1,1);
- where they fail, the existing certificates use reversals, which are nested rather than order-preserving.

G remains a **Conjecture**. The evidence is still the certificates in `unequal4b/` (entries ≤ 16).

## Status

| item | status |
|---|---|
| Lemma S, Ferrers lemma, unimodal-cycle criterion, Lemma R | argument written, not refereed |
| Theorem A: interval support with `min(M,m) ≤ 2` | argument written, not refereed; verified as above |
| No interval-support halves for T(a,b) | argument written, not refereed |
| Interval-support Conjecture | **Conjecture**; Observation for nonzero part of ≤ 24 elements |
| Lemma S suffices | **Fails** at 15 elements |
| Conjecture G | **Conjecture** |

## Files

| file | contents |
|---|---|
| `jm.cpp` | Exact decider with self-check. `ORD=1` restricts to order-preserving realisations; `FORCE_LAST` and `FORCE_IN` prescribe the arcs at D |
| `brute_check.py` | Cross-check of `jm` against all permutations, D ≤ 8 |
| `gen_is.py` | All zero-free interval-support multisets of given sizes |
| `theoremA.py`, `theoremA.txt` | Lemma S and Theorem A constructions with verification |
| `test_last.py`, `test_both.py` | The prescribed-end observations |
| `rotsplit.py`, `grammar.py`, `endrules.py`, `greedy_deadend.py` | Dead-end experiments (§5) |
| `gsplit.py`, `gskew.py` | Gadget splits (§6) |
| `m2_nonJM.py` | Non-jump multisets with negatives in {−1, −2} |
| `allperms.py` | All realisations of a small multiset |
| `is_23_24.txt` | Log of the size-23 and size-24 runs |

The compiled binary was removed. To reproduce:

```sh
g++ -O2 -o jm jm.cpp
python3 brute_check.py 8
for L in $(seq 2 24); do python3 gen_is.py $L $L | ./jm | cut -c1-3 | sort | uniq -c; done   # sizes 23 and 24 take about 2 and 9 minutes
python3 theoremA.py 24 20000 2000
```

The 15-element failures come from `python3 gen_is.py 15 15 | ORD=1 ./jm`.
