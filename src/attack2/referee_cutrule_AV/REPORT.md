<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AV report on src/attack2/explore/cutrule/REPORT.md

**Main finding.** Theorem P, its converse for k = 1, 2, Theorem C with its necessity bound, and the Fails example are all correct. I found no gap that breaks any of them, and my own program from the definition agrees with every one of them on all labellings with m ≤ 8 edges (n ≤ 9). There is one real error, in the Reduction (§4). The sentence "a far cell f must be matched by the difference f mod w" is false if it means each pair. It is true only as a statement about sets. Nothing in the report relies on the per-pair form. The rest are wording and ordering problems, and all can be fixed.

### Verdicts

| Statement | Verdict |
|---|---|
| §1 validity criterion | No gap |
| §1 R is a complete residue system mod w | No gap |
| §1 sum bound Σ second lengths ≤ k² | No gap |
| §1 w > m consequence (every non-crossing length < d) | No gap |
| Theorem P | No gap |
| Converse, k = 1 | No gap |
| Converse, k = 2 | Correct. Two fixable presentation gaps (below) |
| Theorem C (k ≥ 2t+1 at d = t+1) | No gap. README Thm 15.1 is Proved, and its 'if' direction is what is used. For t = 0 the theorem rests on Theorem P, not 15.1, because 15.1 needs offset ≥ 1 |
| Clean cut, k ≤ 2t never works | No gap |
| Fails example, all k | No gap. k ≥ 3 by the w > m table, k = 1, 2 by the converse. Nothing is missing, since w > m here means exactly k ≥ 3 |
| Reduction §4 | One statement wrong as written, fixable (below). Everything else is correct |

### Proofs rewritten

**Setup.** After the stretch, u's new label is u' = g(u) if g(u) < p, and g(u)+w otherwise. Either way u' lies outside the gap [p, p+w−1], so the gap is entirely on one side of u. The map φ(c) = |c − u'| is affine with slope ±1 on the gap and carries it onto [d, d+w−1]. Here d = p − g(u) or g(u) − p + 1, both ≥ 1. The edge cases g(u) = p−1 and g(u) = p both give d = 1. Because φ is an isometry, the distances in any pair of cells are kept: |a−b| = |φ(a)−φ(b)|.

**§1 Validity.** A bracket [x, y] crosses p when x < p ≤ y. Crossing lengths go up by w and the others are unchanged, so the only possible clash is c + w = c' with c crossing and c' not crossing. The stretch is therefore valid exactly when C is closed under +w inside [1, m].

**§1 Residues.** Fix a residue class mod w and list its members in [1, m+w]: x₁ < … < x_{j+1}, where x_{j+1} is the one member in (m, m+w]. By closure, the crossing members form a top segment x_i … x_j. The used lengths are then x₁ … x_{i−1} and x_{i+1} … x_{j+1}, so the class loses exactly x_i. If no member crosses, it loses x_{j+1}.

**§1 Sum bound.** Any perfect matching of 2k consecutive cells has Σ(max − min) ≤ (sum of the top k cells) − (sum of the bottom k cells) = k².

**§1 w > m.** Each class r ≤ m has only r in [1, m]. So R = C ∪ (m, w] ∪ (w + NC). Lengths ≥ w cannot be second lengths, which are ≤ w−1. They must be first lengths, which lie in [d, d+w−1]. So every c in NC has w + c ≤ d + w − 1, that is, c < d.

**Theorem P.**
- C = (all odd lengths) ∪ (even lengths ≥ 2e) is closed under +w, because w is even.
- The free lengths are: the odd numbers ℓ ≤ w−1, and the even numbers in [2e, 2e+w−2].
- This needs 2e−2 ≤ m and 2e+w−2 ≤ m+w, that is, 2e ≤ m+2. This holds both when 2e is the least crossing even and under the convention 2e ∈ {m+1, m+2}.
- The nested pair (p+i, p+w−1−i) has distances {d+i, d+w−1−i}. Their sum is odd, so exactly one is even. Take that cell as the one joined to u.
- The second lengths are w−1−2i for i = 0 … k−1, which are all the odd numbers below w.
- The first lengths are all the even numbers in [d, d+w−1]. These equal {2e, …, 2e+w−2} exactly when d ∈ {2e−1, 2e}.

**Converse, k = 1.**
- The single second length is 1, so 1 ∈ R.
- The odd class is represented in R by 1. Its element in (m, m+2] is at least 2, so 1 must be the least crossing odd length. Closure under +2 then makes every odd length cross.
- The even crossing lengths form an up-set starting at 2e. The free even length is 2e, including under the m+1/m+2 convention.
- The first length is the even member of {d, d+1}, so it equals 2e exactly when d ∈ {2e−1, 2e}.

**Converse, k = 2 (gaps flagged).**
- (a) The report's step 1 says the sum bound forces the second lengths {1, 3}. It does not: {1, 2} also has sum ≤ 4. What forces {1, 3} is the next sentence. The second lengths come from one matching and must be distinct. The matchings of 4 cells give differences {1,1}, {2,2} and {3,1}. So the matching is (0,3)(1,2), with second lengths {1, 3}.
- From there: classes 1 and 3 mod 4 are represented by 1 and 3. If m ≤ 2, the class of 3 is empty in [1, m]. Either way every odd length crosses.
- The other two elements of R are the representatives of classes 0 and 2 mod 4. They are the first lengths, one from each of the distance pairs {d, d+3} and {d+1, d+2}. Since R has to cover classes 0 and 2, both must be even. So they are the two even numbers in [d, d+3]: 2f and 2f+2, with 2f ∈ {d, d+1}.
- (b) The report's step 3 asserts "the crossing evens form an up-set starting at 2e" before this point. Closure under +4 alone only makes each even class mod 4 separately an up-set. For example, crossing evens {4, 8, 10, …} without 6 satisfy closure. The claim follows only from the fact that the two even representatives are consecutive. With representatives 2f and 2f+2, an even x crosses exactly when x ≥ 2f. That gives a parity cut with 2e = 2f, and it also matches the convention when 2f > m. So step 3 needs step 4 first.
- Fix: reorder the steps. With that, the converse is complete.

**Theorem C.**
- C = [t+1, m] is an up-set, so the stretch is valid and R = [t+1, t+w].
- With d = t+1, φ maps the gap onto R.
- Take a top block at offset t: legs 0–a–b whose labels and lengths are both exactly t+1 … t+2k. This is the README definition, line 1260. Pulled back by φ⁻¹, it gives legs u–φ⁻¹(a)–φ⁻¹(b) with lengths a and |a−b|. Every gap cell is used and every length in R is hit.
- Existence for k ≥ 2t+1 is README Theorem 15.1 (line 1498), which is Proved with referees.

**k ≤ 2t never works.** The k second lengths are distinct elements of R = [t+1, t+w]. Their sum is at least kt + k(k+1)/2, and the sum bound requires at most k². That holds exactly when k ≥ 2t+1. This holds for every u, not only at d = t+1. This is the same counting as Lemma N.

**Fails example** (m = 4, brackets 0–1, 0–3, 0–4, 2–4, u = the vertex labelled 2). Crossing sets and d:

| p | crossing | non-crossing | d |
|---|---|---|---|
| 1 | {1,3,4} | {2} | 2 |
| 2 | {3,4} | {1,2} | 1 |
| 3 | {2,3,4} | {1} | 1 |
| 4 | {2,4} | {1,3} | 2 |

- k ≥ 3 (w ≥ 6 > 4): every cut has a non-crossing length ≥ d, so no cut works.
- k = 1, 2: the converse needs the unit bracket to cross, which happens only at p = 1. That cut is a parity cut with 2e = 4, but d = 2 ∉ {3, 4}.
- This covers every k.
- Scope: the claim is about the one-gap move from this particular g. It does not say that T + k legs at u fails to be graceful.

**Reduction §4** (u labelled 0, w > m, every non-crossing length < p).
- p = ⌈(m+1)/2⌉ always qualifies. A bracket that does not cross p has length ≤ max(p−1, m−p), and m−p < p.
- Here d = p. Since [p, m] ⊆ C, R = A ∪ [p, w] ∪ {w+j : j ∈ [1, p−1] \ A}, so m drops out.
- **Forced cells: correct.** For j ∉ A, the length w+j (and w itself, for j = 0) is in R and is ≥ w. It must be a first length, so cell w+j is the cell joined to u. For j ∈ A, the length w+j is not in R, so cell w+j cannot be joined to u.
- **Wrong as written:** "a far cell f must be matched by the difference f mod w." Read per pair, this fails. Smallest case: m = 1, k = 2, p = 1, legs 0–4–1 and 0–2–3. The far cell 1 has difference 3, and the far cell 3 has difference 1.
- **What is true is the set version:** {second lengths} = {f mod w : f a far cell}.
  - Proof: the cells joined to u form a set N ⊆ R, because u' = 0 makes each first length equal to its cell.
  - The gap and R are both complete residue systems mod w, so the residues of the far cells and of R \ N agree.
  - R \ N lies in [1, w−1], and cell w is forced to be joined to u, so residue 0 does not occur among the far cells.
- reduced.cpp solves the full R-problem and does not use the per-pair form, so Conjecture R's evidence is unaffected.
- A = ∅ gives a clean cut with t = p−1 and d = t+1, which is a top block at offset p−1. It is possible exactly when k ≥ 2p−1, by Lemma N and Thm 15.1.
- The Conjecture R consequence (k ≥ m+1 for m even, k ≥ m for m odd) is correct arithmetic, and these k also satisfy w > m.

### Smaller points
- Theorem C is headed "Proved" before any refereeing. Under CLAUDE.md, a multi-agent result is Proved only after two referees. Theorem P is correctly marked "needs two referees".
- Converse step 2 says "p is the top label of the unit bracket". That is correct: [x, x+1] crosses p exactly when p = x+1.
- Pictures 1 and 2: I checked both by hand. Labels 0..10 and lengths 1..10 each appear once, and d, 2e and t are as stated.
- §5 remark "inclusion chain ⇒ every cut is clean": correct. A longer bracket contains the crossing one, so it crosses too.

### What my program checked
Source files: /home/user/graceful/src/attack2/referee_cutrule_AV/ref.cpp and /home/user/graceful/src/attack2/referee_cutrule_AV/fails.cpp. They are written from the definitions only, with no reuse of the helper's code. Binaries are deleted and nothing is committed.

**ref.cpp** enumerates every graceful labelling with m ≤ 8: one bracket {x, x+ℓ} per length, kept if acyclic. That gives 1, 2, 4, 12, 40, 164, 752, 4020 labellings, which is all trees on n ≤ 9. For every (g, p, u) and k ≤ 6 (1,736,640 quadruples at m = 8 alone) it decides by exhaustive backtracking whether the move works, using the definition directly. It found zero counterexamples to each of these:
- validity ⇔ C closed under +w;
- R has w elements, all in distinct residues mod w;
- Theorem P: its legs were built and checked from scratch in 39,672 predicted cases (m ≤ 8, k ≤ 6);
- the converse for k = 1 and k = 2, both directions, every (g, p, u);
- k = 1 works ⇔ k = 2 works at the same (g, u, p);
- Theorem C: 40,676 predicted cases, all working;
- clean cut with k ≤ 2t: 767,092 cases, none working;
- w > m and the move works ⇒ every non-crossing length < d;
- Reduction (m ≤ 7, k ≤ 4, all solutions): the forced-cell rule and the set version hold in all 2,620 solutions. The per-pair version fails in 2,619 of them.

**fails.cpp** uses brute force with memoisation:
- For the Fails labelling, u = the vertex labelled 2 has no working p for any k ≤ 10. The vertex labelled 4 works for every k ≤ 10.
- For u at label 0, k0 = 1, 1, 3, 3, 3 for m = 1..5 (checked to k ≤ 9), which agrees with the report's table.

The sum-bound lemma was checked by hand only.
