<!-- Helper hand-back, saved verbatim by the coordinator. -->

Where the one gap goes: clean cuts and parity cuts

**Result.** The one-gap move works at two kinds of cut. Each comes with an explicit leg pattern and a short proof. Up to 12 vertices, these two cuts cover every (tree, vertex) pair, for all k ≥ 3, and for all k ≥ 1 except 6 rooted classes.

Notation: w = 2k. d is the distance from u (new position) to the nearest gap cell, so d = p − g(u) if g(u) < p and d = g(u) − p + 1 otherwise.

## Main results

* **Theorem P (parity cut; Proved here, needs two referees).**
  - Call p a *parity cut* when (i) every odd-length bracket crosses p, and (ii) the even brackets crossing p are exactly the even lengths ≥ 2e. If no even bracket crosses, 2e is whichever of m+1, m+2 is even.
  - If d ∈ {2e−1, 2e}, the move works for **every k ≥ 1**: gap cells are paired as nested pairs (p+i, p+w−1−i), and the near end of each pair is the cell at even distance from u.
  - Conversely, for k ∈ {1, 2} the move works at (g, u, p) only in this situation. So at a given cut, k = 1 works ⇔ k = 2 works ⇔ every k works.
* **Theorem C (clean cut; Proved, resting on README Theorem 15.1).**
  - Call p *clean with threshold t* when the brackets crossing it are exactly the m−t longest (the README §9 notion).
  - If d = t+1, the move works for every k ≥ 2t+1. The gap is a top block at offset t, carried over by the reflection c ↦ |c − u|.
  - At a clean cut, k ≤ 2t never works, for any u.
  - **u can carry any label**, not just 0. The bound 2t+1 is usually much smaller than the 2m+1 of the stacking theorem.
* **Coverage (Observation, all trees on n ≤ 12 vertices, every vertex).**
  - Every rooted (tree, vertex) class has a graceful labelling with a parity cut at distance 2e−1 or 2e from u. Hence T + k legs of length 2 at u is graceful for **every k ≥ 1**.
  - Exceptions: 6 classes (1 each at n = 9, 10, 11; 3 at n = 12). Each has a clean cut with t = 1 at distance 2, which gives every k ≥ 3.
  - For those 6 classes, k = 1 and k = 2 are impossible by one gap in every labelling.
  - Every instance rests on Theorem P or C, so it holds for all k, not only k ≤ 6.
  - Literature: not searched (no web access).
* **No universal threshold (Fails).** "Every g and every u, for k ≥ k0" is false.
  - Smallest case: m = 4, brackets 0–1, 0–3, 0–4, 2–4, u = the vertex labelled 2. No p works for any k. Proof by hand in §3.
  - With w > m, middle labels fail for every large k (m = 6: 196 pairs (g, x) at k = 9, 10, all at x = 2, 3, 4).
* **u at label 0, every labelling (Observation).** Least k0 such that every graceful g admits a gap for every k ≥ k0:

  | m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|
  | k0 | 1 | 1 | 3 | 3 | 3 | 5 | 6 | 7 | 7 |

  Checked range: k ≤ 12 for m ≤ 6, k ≤ 7 for m = 7, k ≤ 11 for m = 8, k ≤ 7 for m = 9. Conjecture R (§4) would give k ≥ m+1 for any g, against 2m+1 proved.

## 1. Algebra (Proved; your formulas check out)

Write C for the old lengths of brackets crossing p and NC for the rest.

* **Validity.** The stretch is valid ⇔ C is closed under +w inside [1, m]. A crossing length c becomes c+w and can only collide with a non-crossing c+w ≤ m.
* **R is a complete residue system mod w.** Within each residue class C is an up-set. R holds the class minimum of C, or, if the class misses C, the class element in (m, m+w].
* **Sum bound.** The second lengths are k distinct elements of R below w. For a perfect matching of 2k consecutive cells, Σ|a−b| = Σmax − Σmin ≤ k². So the k second lengths must sum to at most k².
* **When w > m.** Then R = C ∪ (m, w] ∪ (w + NC). Elements ≥ w can only be first lengths, and first lengths lie in [d, d+w−1]. So **every non-crossing length must be < d**. This is what kills the middle labels.

## 2. Proofs

**Theorem P.**
1. C = (all odd lengths) ∪ (evens ≥ 2e) is closed under +w, so the stretch is valid.
2. After the stretch, an odd ℓ is taken exactly when ℓ ≥ w+1. An even ℓ is taken exactly when ℓ ≤ 2e−2 (non-crossing) or ℓ ≥ 2e+w (stretched). So R = {1, 3, …, w−1} ∪ {2e, …, 2e+w−2}, using 2e ≤ m+2.
3. Pair i sits at distances d+i and d+w−1−i from u (the gap lies on one side of u). The two distances sum to an odd number, so exactly one is even; that cell is the near end.
4. The second lengths are w−1−2i, which is all odd numbers below w.
5. The pairs partition [d, d+w−1], so the first lengths are the k even numbers in that interval. These equal {2e, …, 2e+w−2} exactly when d ∈ {2e−1, 2e}. ∎

**Converse for k ≤ 2.**
1. The sum bound forces the second lengths to be {1} (k = 1) or {1, 3} (k = 2). For k = 2, the only matching of 4 cells with distinct differences is (0,3)(1,2).
2. So 1 ∈ R, which means the unit bracket crosses p, i.e. p is the top label of the unit bracket.
3. Closure under +2 (k = 1), or under +4 together with 3 ∈ R (k = 2), forces every odd length to cross p. The crossing evens form an up-set starting at 2e.
4. The first lengths are the even distances, one from each nested pair, which forces d ∈ {2e−1, 2e}. ∎

Checks:
- `verify_parity.py 8 12` works from the definition on all 339,942 triples (g, p, u) with m ≤ 8. It confirms "k = 1 works ⇔ the condition holds", and builds and checks the nested legs for k = 1..12.
- `both12.cpp` confirms k = 1 ⇔ k = 2 at the same (g, u, p) for m ≤ 9.

**Theorem C.**
1. C = [t+1, m] is an up-set, so the stretch is valid for every w, and R = [t+1, t+w].
2. φ(c) = |c − u| maps the gap isometrically onto [t+1, t+w].
3. A top block at offset t (k legs 0–a–b using exactly the labels and lengths t+1..t+2k) exists for k ≥ 2t+1 by README Theorem 15.1. For t = 0 it is the nested zigzag of Theorem P.
4. Pulling the block back by φ⁻¹ gives legs u–φ⁻¹(a)–φ⁻¹(b) with lengths a and |a−b|. ∎
5. Necessity: at a clean cut the k smallest free lengths sum to kt + k(k+1)/2, which is ≤ k² only when k ≥ 2t+1.

Checks:
- `verify_clean.py 7 2 3` builds and checks from the definition 11,730 pulled-back labellings, for m ≤ 7, t ≤ 3 and k = 2t+1..2t+3.
- It confirms 74,242 cases (g, p, u, k ≤ min(2t, 3)) are impossible.

**Observation (`qwin.cpp`, t ≤ 6, k ≤ 11).** At a clean cut the working distances form a window d ∈ [t+1, D(t,k)]. For t = 0, D = 3, 4, 4, 5, 6, 7, 7, 8, 9 for k = 3..11. Only d = t+1 is proved.

**Where working moves sit** (`kinds.cpp`, all labellings). "Working" means a working triple (g, u, p).

| m | k | working | at a clean cut | at a parity cut (not clean) | at neither |
|---|---|---|---|---|---|
| 8 | 1, 2 | 4,926 | 1,670 | 3,256 | 0 |
| 8 | 3 | 18,038 | 14,190 | 3,256 | 592 (3%) |
| 8 | 5 | 38,080 | 29,638 | 4,314 | 4,128 |

So the rule for p is: **put the gap at a clean or parity cut.**

## 3. Coverage and the failures

`cleancut2.cpp m K` enumerates every graceful labelling by length, grouped by rooted class. Outputs: `cc2_10.out`, `cc2_11.out`.

- n ≤ 8: every class is in the parity case.
- n = 9, 10, 11 (286, 719, 1,842 classes): all but 1.
- n = 12 (4,766 classes): all but 3.

The exceptions, rooted at u:
- **n = 9..12.** u–v–w is a pendant path, and w also carries a pendant path of length 2 and a star with j = 3..6 leaves. This is the family in `fewhairs/gap_10_12.out`.
- **n = 12.** The same shape, but w carries two stars (4 and 3 leaves).
- **n = 12.** u has 2 leaves and is joined to v; v carries a star with 5 leaves and a pendant path of length 2.

Why k = 1, 2 fail there: by Theorem P, failure means no graceful labelling puts the unit bracket and all odd brackets across one cut at distance 2e−1 or 2e from u. I found no simpler reason. For the n = 10 tree (`k12.py`): 768 of 1,152 labellings cannot stretch at the unit bracket at all, and the rest leave free length 4 or 8 at the wrong distance.

**The Fails example by hand.** m = 4, brackets 0–1, 0–3, 0–4, 2–4 (spider with legs 2, 1, 1), u = the vertex labelled 2.

For k ≥ 3 (w > m), every cut has a non-crossing length ≥ d:

| cut | non-crossing lengths | d |
|---|---|---|
| p = 1 | {2} | 2 |
| p = 2 | {1, 2} | 1 |
| p = 3 | {1} | 1 |
| p = 4 | {1, 3} | 2 |

For k ≤ 2: p = 1 is the only cut where the unit bracket crosses. It is a parity cut with 2e = 4, but d = 2 ∉ {3, 4}.

The same labelling takes every k at the vertex labelled 4 (Picture 1).

## 4. u at label 0, any labelling

**Reduction (Proved, from §1).** Take w > m and a cut p with all non-crossing lengths < p; p = ⌈(m+1)/2⌉ always qualifies. Let A = C ∩ [1, p−1]. Then:
- the upper gap cells w+j (0 ≤ j < p) are forced: near if j ∉ A, far if j ∈ A;
- the cells p..w−1 are free;
- **a far cell f must be matched by the difference f mod w**;
- m drops out of the problem.

A = ∅ is exactly a top block at offset p−1, which needs k ≥ 2p−1 (`reduced.cpp`).

**Conjecture R.** Every A is solvable once k ≥ 2p−1. Evidence: all A for p ≤ 6, 2p−1 ≤ k ≤ 12; the worst A is ∅. It would give u at label 0, any g, all k ≥ m+1 (m even) or k ≥ m (m odd).

## 5. Explicit families

* **Caterpillars, standard labelling** (two counters, alternate sides).
  - The brackets form an inclusion chain, so **every cut is clean** (Proved: if bracket L crosses p, every longer bracket contains it).
  - The α-cut (t = 0) takes any k at the vertices at distance 1 or 2 from it (Theorem P with 2e = 2).
  - Any other vertex at distance t(p)+1 from a cut p takes k ≥ 2t(p)+1.
  - `families.py` lists the best (k0, p, t) for each vertex.
* **Paths, zigzag labelling 0, m, 1, m−1, …** This is the chain case, with t(p) = max(m−2p+1, 2p−m−2). For m = 8:
  - labels 4 and 5: any k, at p = 5;
  - label 2: k ≥ 3, at p = 4;
  - label 3: k ≥ 5, at p = 6.
* **Stars, centre labelled 0.** Cut p is clean with t = p−1.
  - The centre and the leaf labelled 1 take every k at p = 1.
  - The leaf labelled j (j odd) takes k ≥ j at p = (j+1)/2.
* **Spiders.** Every spider class on ≤ 12 vertices, centre included, is in the parity case (none is an exception), so it takes any k.

## Pictures (rail before → after)

**1. Parity cut, k = 3.**
- Before: rail 0 | 1 2 3 4, brackets 0–1 (1), 0–3 (3), 0–4 (4), 2–4 (2).
- The cut p = 1 is crossed by 1 and 3 (all odd lengths) and by 4 (evens ≥ 4), so 2e = 4.
- u is the vertex labelled 4, at distance d = 4.
```
after    0 [1 2 3 4 5 6] 7 8 9 10        old 1..4 -> 7..10, u = 10
old      0-7 (7)  0-9 (9)  0-10 (10)  8-10 (2)
legs     10-6-1 (4,5)  10-2-5 (8,3)  10-4-3 (6,1)    nested pairs (1,6)(2,5)(3,4)
```

**2. Clean cut t = 1, k = 3.**
- Before: star with centre 0 and leaves 1..4.
- p = 2 is crossed by exactly the lengths 2, 3, 4, so t = 1. u is the centre, at distance 2.
- The gap is a top block at offset 1.
```
after    0 1 [2 3 4 5 6 7] 8 9 10
old      0-1 (1)  0-8 (8)  0-9 (9)  0-10 (10)
legs     0-5-2 (5,3)  0-7-3 (7,4)  0-6-4 (6,2)
```

**3. Failure.** Same labelling as Picture 1, with u = the vertex labelled 2. Every cut leaves a non-crossing bracket at least as long as u's distance to the gap (table in §3), so the long first lengths w and w+NC cannot be reached.

## Dead ends

* **Fixing p = m.** It fails for C = {m}, which needs k ≈ 2m (`topcut.cpp`).
* **R an interval.** In every working move found, R was an interval only at clean cuts.
* **"Lowest p" and "most crossings".** As you found, neither predicts p. The clean/parity structure of C does.
* **The ~3% "neither" moves at k = 3** are not classified. Example: C = {1,3,4,5,6} at m = 6.
* **Conjecture R by construction.** Not proved: changing the top block to handle A ≠ ∅ is not a local swap.
* **Runs cut short.** `univ` at m = 7 with k ≤ 12 and at m = 9 with k ≤ 11 timed out, hence the shorter ranges in the table. Uncapped `verify_clean` and `reduced` runs ran out of memory, hence the t ≤ 3 cap above.

## Files

In `/home/user/graceful/src/attack2/explore/cutrule/`. The C++ programs share the leg solver `legs.h`; `qwin.cpp`, `cleancut2.cpp` and `kinds.cpp` include it.

| file | what it does |
|---|---|
| `univ.cpp` | every labelling × u × k; `XS=0` restricts to label 0 |
| `cleancut.cpp`, `cleancut2.cpp` | coverage by rooted class (outputs `cc2_10.out`, `cc2_11.out`) |
| `kinds.cpp`, `cleanshare.cpp`, `both12.cpp` | where working moves sit; k = 1 ⇔ k = 2 |
| `qwin.cpp` | clean-cut windows |
| `reduced.cpp` | Conjecture R |
| `topcut.cpp` | p = m |
| `verify_parity.py`, `verify_clean.py` | from-definition checks |
| `dump.py`, `redpic.py`, `nonclean.py`, `families.py`, `k12.py`, `qtable.py` | inspection |

Build with `g++ -O2 -o X X.cpp`. `./cleancut2 11 3` takes about 5 minutes.

## Corrections after first referee (AV, 7 Dec): no gap in Theorems P, C, the converse or the Fails example

1. **Reduction §4, wrong as written.** "A far cell f must be matched by the difference f mod w" is false pair by pair (m=1, k=2, p=1: legs 0–4–1 and 0–2–3). True as a statement about sets: {second lengths} = {f mod w : f a far cell}. Nothing else used the per-pair form.
2. **Converse, k=2: reorder.** The sum bound alone does not force second lengths {1,3}; distinctness over the three matchings of 4 cells does. "Crossing evens form an up-set from 2e" follows only after showing the two even representatives are consecutive (2f, 2f+2); closure under +4 alone does not give it.
3. Theorem C at t=0 rests on Theorem P, not Theorem 15.1 (which needs offset ≥ 1).
4. Status of Theorems P and C: awaiting second referee, not Proved.
5. Scope of the Fails example: it is about the one-gap move from that labelling, not about whether the tree plus k legs at u is graceful.

## After second referee (AZ, 7 Dec): no gap found by either referee

6. Fails table (§3): add rows p = 0 and p = 5 = m+1 (nothing crosses, non-crossing {1,2,3,4}, d = 3; both fail).

**Status: validity criterion, residue lemma, Theorem P with its converse for k = 1, 2, Theorem C with its necessity bound, and the Fails example are Proved and entered in README §15. Coverage and k0 tables stay Observations; Conjecture R stays a conjecture.**
