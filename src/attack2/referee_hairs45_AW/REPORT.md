<!-- Helper hand-back, saved verbatim by the coordinator. -->

hairs45 (Theorems PW and LB)

**Verdicts.** I found no gap in Theorem PW and no gap in Theorem LB. Both arguments are complete for every m in range. The defects are small, all in wording, and all easy to fix (listed at the end). I rebuilt both constructions from the REPORT statements alone, with my own code:
- PW was proved symbolically for every m ≥ 3, by a method independent of `pwproof.py`. It was also checked numerically for 3 ≤ m ≤ 4000.
- LB blocks were checked from the definition for 3 ≤ m ≤ 400. The gadgets were checked symbolically in m.

My files are in `/home/user/graceful/src/attack2/referee_hairs45_AW/`: `pw_ref.py` and `lb_ref.py`. No binaries or `__pycache__` are left. Nothing was committed.

### (1) Theorem PW: no gap

**What README needs.** `README.md` never says "Conjecture P". The target is the unnamed "**Conjecture:** for every m ≥ 3" after Theorem 13A, just before Conjecture TB. It asks that `[−m,m]∖{0}` be a block: there is a permutation ψ whose jumps ψ(x) − x run over the same set. The report's σ gives this through ψ(x) = σ(x+m+1) − (m+1), because ψ(x) − x = −(r − σ(r)) and the set is symmetric. I checked this form directly for m = 3..1499.

**The argument in my words.**
1. Write σ(r) = 2m+2 − τ(r). The map r ↦ 2m+2−r is an involution of R_m, so σ permutes R_m exactly when τ does. Also r − σ(r) = r + τ(r) − (2m+2).
2. So the claim is: τ permutes R_m, and the sums r + τ(r) are exactly [m+2, 3m+2]∖{2m+2}.
3. τ is a translation r ↦ r + d on each run. The run ends and the shifts are affine in a, where m = 4a + res.

**Are the pieces explicit?** Yes. All four classes are given in REPORT.md, with ranges and shifts as functions of a. My transcription of the tables agrees with `pwfam.py`, and the m = 3 example matches.

**What `pwproof.py` proves symbolically.** It checks three things as identities of affine functions in a:
- the domain runs chain contiguously onto [1,m] and [m+2,2m+1];
- the image runs chain onto the same two intervals;
- in each parity class, the sum runs chain onto the target set, with the even class split around 2m+2.

It also finds the a₀ from which every run is nonempty. These checks are correct and amount to a proof for m ≥ 7, 8, 9, 10 (res = 3, 0, 1, 2). Below that, `pwfam.py` checks numbers.

**My independent proof (`pw_ref.py`).** I used generating functions instead of chains. Put X = x^a.
- A run [lo, hi] contributes (x^lo − x^(hi+1))/(1−x). This is valid whenever hi ≥ lo − 1, so an empty run is allowed.
- With that, "the domain multiset equals R_m" becomes one Laurent-polynomial identity in X and x. The same holds for the image, and for the sums (using 1 − x² for runs of step 2).
- sympy confirms all twelve identities formally.
- Every run satisfies hi ≥ lo − 1 for m ≥ 4, 5, 6, 3 (res = 0, 1, 2, 3).

So the stated formulas are symbolically valid for **every m ≥ 3**, with no small cases left over. Numerically, the formulas give a valid σ for all 3 ≤ m ≤ 4000. They fail at m = 1, 2, as they must, since no block has size 2 or 4.

**Minor errors.**
- The report says the cases left after the chain proof are "m = 3, 4, 5, 6, 8, 9". The correct list is {3, 4, 5, 6}: m = 8 and 9 are a = 2, which the chain proof already covers. This is harmless, because `pwfam.py` checks all of them.
- The proof itself lives in the program. The written report prints the image and sum runs only for res = 3; for res = 0, 1, 2 a reader must run `pwproof.py --table`. I recommend pasting those tables, or the generating-function identity, into the write-up so the argument can be followed without running code.

### (2) Theorem LB: no gap

**Frame, in my words.** Take k = 2m+1+s and bands B_b of k consecutive labels each.
- **K-legs.** A K-leg (B4.r, B1.t, B3.r, B2.t), or for L = 5 (B5.r, B1.t, B4.r, B2.t, B3.r), has lengths: first label, then (L−1)k+e, …, k+e, where e = r − t.
  - The first drop is m + t > 0 and later drops are exactly k, so the lengths strictly decrease.
  - The last length is k + e ≥ k − m = m+1+s, so every length is at least m+1.
- **Labels.** The K-legs cover column r in the upper bands and column σ(r) in bands 1 and 2. Since σ permutes R, every band on the columns of R is filled.
- **Lengths.** Each length lies in one column {c, c+k, …, c+(L−1)k}. The tops of all columns are exactly B_L, and these are the first lengths.
  - A K-leg uses the rest of column c = k + e. As e runs over [−m,m]∖{0}, c runs over [m+1+s, m+k]∖{k}.
  - The columns left over are {m+1, …, m+s} ∪ {k}, and the gadget must fill them.
- **Translations.** a₀ = 1 gives P = {m+1, 2m+2 = k}. a₀ = 3 (L = 4, s = 2) gives P = {1, 2, m+3}. a₀ = 2 (L = 5, s = 2) gives P = {1, m+2, k}. All three are correct.

**Gadgets, checked symbolically in m (sympy) for all four cases.**
- The sign of every step is constant for m ≥ 0.
- The lengths equal the REPORT's lists exactly.
- Every leg strictly decreases for all m ≥ 0. Each first drop is the second label, which is positive because the second label lies in a lower band.
- The gadget labels are exactly bands 1..L on the columns of P.
- The non-first gadget lengths are exactly the leftover columns without their tops.

I also verified the s = 1, L = 4 case by hand.

**Numerical checks.**
- Blocks were built from the stated formulas, with σ from my own transcription of the PW tables, and checked from the definition: labels and lengths both equal m+1..m+Lk, and lengths strictly decrease along every leg. All cases 3 ≤ m ≤ 400, L ∈ {4,5}, s ∈ {1,2} pass.
- The m = 3, L = 4, k = 8 example matches the REPORT.

**m ≤ 2.** All 12 needed blocks are in `scan_L4.out` and `scan_L5.out`: L ∈ {4,5}, m ∈ {0,1,2}, k ∈ {2m+2, 2m+3}. I parsed each one and my own checker accepted it. A finite certificate is a valid proof for these cases.

Side remark: at m = 0 the gadget alone is already a valid block for all four (s, L) cases. These are tiny, and the cases are covered by Theorems 13.2 and 13.3 anyway.

**Corollary.** It follows directly from the definition: T uses labels and lengths 0..m and 1..m, and the block uses m+1..m+N for both.

### Things to correct (none is a mathematical gap)

1. **"Proved here, not yet refereed."** Under CLAUDE.md, Proved needs two referees who found no gap. This report is one of the two; the label should wait for the second.
2. **"Explicit lines at every m are 2m+1, 2m+2, 2m+3" (item 1 of the report).** For m = 1, 2 the k = 2m+2 and 2m+3 blocks are stored search certificates, not formulas; for m = 0 the gadget alone is explicit. The report says this elsewhere, but the summary bullet reads as if every m were explicit.
3. **Small-case list.** Replace "m = 3, 4, 5, 6, 8, 9" with "m = 3, 4, 5, 6". Better still, cite the hi ≥ lo − 1 version, which needs no separate cases.
4. **Naming.** README has no "Conjecture P". Point to the unnamed conjecture after Theorem 13A, which says "a block for every 3 ≤ m ≤ 30 … Conjecture: for every m ≥ 3". When README is updated, change that sentence and its consequence (S + T₀ + 2m·T₁) to cover every m ≥ 3.
5. **Literature.** The report does not search for PW or LB, and says so. I had no web access either. PW is a "permutation with prescribed distinct displacements" statement and may be known, for example in the Skolem/Langford or orthomorphism literature; novelty should not be claimed until that is checked.

The other claims in the report (the threshold table, fattening, the dead ends) were not refereed here.
