<!-- Helper hand-back, saved verbatim by the coordinator. -->

Absence of evidence is not proof of novelty. Several key sources could not be opened: Brualdi–Fritscher 2014, Linek 2001, Billey–Jockusch–Stanley 1993, Nordh DAM 2010, Jordon–Mitchell 2022 and BDGdV 2008. ScienceDirect, Springer and CORE all return 403 or an HTML wall. zbMATH withholds Elsevier reviews ("conflicting licenses").

**(1) Lemma 21.11 (skew shapes give jump multisets; the permutation is 321-avoiding). Verdict: special case known; the full statement was not found.**
- **Classical part.** Claesson–Kitaev, "Bijections from Dyck paths to 321-avoiding permutations revisited", arXiv 0711.2684, §2 (opened). For a 321-avoiding π, "the left-to-right-maxima coincide with the weak excedance values and … the permutation is determined just by its (strict) excedance values and locations". This excedance code is "the basis for the Billey–Jockusch–Stanley bijection". Lemma 21.11's map sends the i-th east step to the i-th east step and the i-th north step to the i-th north step. That is exactly this "two increasing subsequences" encoding by a pair of paths.
- **Closest to the displacement reading.** Reifegerste, "The excedances and descents of bi-increasing permutations", arXiv math/0212247, §3 (opened):
  - She proves bi-increasing = 321-avoiding.
  - "for every excedance i of π draw a horizontal line of length π_i − i … every line begins strictly to the right of the beginning of the previous line and ends strictly to the right of the end of the previous line".
  - Theorem 3.1: a bijection to step parallelogram polyominoes in which the i-th excedance length is the overlap of columns i and i+1.
  - So she has the individual positive displacements as interval lengths in a family with no interval strictly inside another. This is the same objects as the README's "intervals on a line" reformulation in Conjecture (gaps of at most 2).
  - She does not state "column heights and minus row widths form the displacement multiset", and she does not track the negative side.
- **Not about multisets.** Petersen–Tenner, "The depth of a permutation", arXiv 1202.4765 (opened). It shows depth = half of the Diaconis–Graham total displacement, and depth = length iff the permutation is 321-avoiding (Thm 4.1). That is about the total, not the multiset.
- BJS 1993 itself was not opened (Springer returned HTML).

**(2) Theorem 21.12 and the interval-support conjecture. Verdict: special cases known (distinct values only); nothing found for multisets with interval support.**
- **Translation through Nordh's Thm 15** (Nordh, arXiv math/0506155, opened). X is a jump multiset on [1,D] iff A = X + D is a perfect extremal multi Skolem set of order D. Interval support then becomes:
  - A is a multiset whose support is an integer interval [D−m, D+M] (with D present or not);
  - |A| = D and ΣA = D².
- **Theorem 21.12 translated:** the elements of A below D are in {D−2, D−1}, and every value D+1..D+M occurs.
- **Known: X = {−k..k}, each value once.**
  - It is the extremal Langford case A = [(n+1)/2, (3n−1)/2], always admissible by Nordh's Thm 2 (Bermond–Brouwer–Germa; Simpson). I checked the arithmetic.
  - The same statement is "every integer interval (−k,…,k) is known to be an A-basis" (additive permutations; Abrham–Kotzig, zbMATH review of Ars Combin. 19A (1985) 61–75, read; papers not opened).
- **Known: X = ±[1,a].** Nordh Thm 28 (opened): {a..b}∖{m} is perfect extremal iff b = 3a, m = 2a, which translates to X = ±[1,a] on 2a points. Brown–Jordon (below) also prove signed Skolem sequences exist for every order.
- **New find, signed Langford sequences.** This is exactly the displacement problem for ±[d, d+t−1]: with a = −i and b = j, a "signed Langford sequence of order t, defect d" is a permutation of [1,2t] with displacement multiset ±[d, d+t−1].
  - Brown–Jordon, Australas. J. Combin. 79 (2021) 234–249 (opened): Lemma 2.2, existence forces t ≥ 2d−1; Lemma 2.3, Langford implies signed Langford; Thm 3.1, signed Skolem sequences exist for every t; complete answer for d ≤ 3.
  - Jordon–Mitchell, Discrete Math. 345 (2022) 112719 (abstract only): "existence of signed Langford sequences of every possible order for each defect". They do not cite Nordh; they relate it to Hall 1952 and partial-sum conjectures.
  - Zhang–Cao, "Generalized signed Langford sequences", J. Combin. Des. 34 (2026) 291–305 (abstract only; the formulas are stripped in Crossref, so the three "types" are unknown).
  - For d ≥ 2 the support is not an interval.
- **Not the same problem:** Abrham–Turgeon "RA-bases" (multisets; review read). There the point set is the multiset itself, not [1,D].
- **Nothing found on multisets** with interval or gap-free support, and nothing matching Theorem 21.12, the gaps-of-2 conjecture or Lemma 21.6. Nordh's Thm 4 (m-fold Skolem) has interval support but is never extremal.

**(3) F(p,q) / Conjecture F. Verdict: special case known, F(2,q) for all q; nothing else found.**
- **F(2,q).** Nordh p.4 (opened) cites Linek: "{1,3,…,2n−1} ∪ {2,2j} is a perfect Skolem set for n ≥ 2 and 2 ≤ j ≤ n".
  - Take j = 2. Nordh Thm 22 (opened; it is the fixed-point-free-involution argument) then gives F(2,q) as a jump multiset for all q ≥ 2. F(2,1) is already in Prop 22.23(c).
  - **The README's "Open: every q ≥ p+2 with p ≥ 1" therefore wrongly includes p = 2.**
  - Caveat: this is Nordh's attribution. The Linek abstract (Semantic Scholar) and zbMATH review state the main theorem as partitions of {1..2N+3}∖{p} into odd differences 1,3,…,2N+1, plus a classification of arithmetic-progression cases; neither quotes the {2,2j} statement.
  - My own backtracking check: {1,3,…,2q−1} ∪ {2,4} is a perfect Skolem set for q = 1..10.
  - The earlier helper's report noted the Linek citation but did not open Linek (`src/attack2/explore/confF/REPORT.md`, l.155). The README text was not updated to match.
- **Is F(p,q) in Nordh's conjectures?** F(p,q) has distinct values, so it falls under Nordh's Conjecture 18 (= the displacement form of Conjectures 8 and 10), as the README says.
- **Signed Langford is not a cover.** Jordon–Mitchell is a solved special case of Conjecture 18 (density gives exactly t ≥ 2d−1). It does not cover F(p,q), whose absolute values are not an interval when q ≥ p+2 or p ≥ q+2.
- **No later work** found on {odd 1..2q−1} ∪ {evens 2..2p} (OpenAlex citers of Linek 2001 and of Nordh 2008, zbMATH title searches).

**(4) Has Nordh's conjecture been resolved? Verdict: no resolution found; it is still described as open in 2026.**
- Li–Liu–Yao, arXiv 2608.01442 (v2 abstract, read): the binary-X-ray constraints "are conjectured to be sufficient"; they prove the doubly stochastic relaxation.
- Davis–Schroeder, arXiv 2606.21532 (abstract): they propose a more general conjecture containing those of Bebeacua et al. and Brualdi–Fritscher.
- Facets of the X-ray polytope, arXiv 2610.30058 (opened; abstract and grep of the text): about the polytope, makes no integrality claim.
- Large-scale Rook Placements, arXiv 2204.00615 (abstract): unrelated.
- The only family where Conjecture 18 is now settled is signed Langford, ±[d, d+t−1] (Jordon–Mitchell).

## Sources and queries
- **Opened and read (relevant parts):**
  - Nordh math/0506155 (§1–5 in full)
  - Brown–Jordon AJC 2021 (§1–3)
  - Reifegerste math/0212247 (§1, §3)
  - Claesson–Kitaev 0711.2684 (§2, §6)
  - Petersen–Tenner 1202.4765 (grep plus §4.1)
  - Bebeacua et al. math/0506334 (grep only)
  - Rubey 1707.06802 (intro)
  - 2610.30058 (abstract and grep)
- **Abstract or review only:**
  - Brualdi–Fritscher LAA 449 (2014) 350–380 (zbMATH summary only: binary, palindromic and equal Hankel/Toeplitz X-rays)
  - Nordh DAM 158 (2010) (summary only: strong NP-completeness of multi-Skolem and generalized Skolem)
  - Linek 2001
  - Jordon–Mitchell 2022
  - Zhang–Cao 2026
  - Abrham–Kotzig and Abrham–Turgeon reviews
  - Saito–Hayasaka 1990
  - Elizalde math/0212221 (first page)
  - 2608.01442, 2606.21532
- **Cited only, never seen:** BJS 1993, BDGdV TCS 406 (2008), Baker 1995, Shalaby 1994, Linek–Jiang, Nickerson.
- **Queries run:**
  - Citation lists: OpenAlex `cites:` for Nordh 2008, Bebeacua 2005, Linek 2001, Brualdi–Fritscher, Nordh 1707, Nordh DAM 2010, Brown–Jordon, Jordon–Mitchell, Zhang–Cao; Semantic Scholar citations of Nordh 2005/2008.
  - zbMATH titles: "Toeplitz X-rays", "Skolem set(s)", "additive permutations", "signed Langford/Skolem", Skolem/Langford 2015–2026, displacement & permutation.
  - arXiv API: displacement ∧ 321-avoiding, skew shape ∧ 321-avoiding, "displacement pattern", Skolem ∧ permutation, "signed Langford", "additive permutations", 321-avoiding ∧ excedance.
- **Failed:** Semantic Scholar rate-limited (429) after a few calls.

No repository edits or commits were made. Scratch files are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/lit/ and the F(2,q) check is /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/sk.py.
