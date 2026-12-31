# Referee A: src/blurred/TWO_STARS.md (commit 968f0a59)

**Verdict: the theorem stands after repairs. No fatal gap found. Five repairs, all to section 5 (its list of tests and
its wording); each is written out below and none changes the method, the hypotheses or the conclusion.**
Sections 1, 2, 3, 4, 6 and the small lemma of section 8 are right as written, up to the small remarks at the end.
No status is set here.

## Repairs (reader B should write these into the clean proof)

**R1. A special node numbered 0 or M: number and length are not independent. (A false sentence; harmless.)**
Page: terms whose elements lie in the same fold pair "are left out; there are O(1) of them in each case". For a further
length |y−g| with g = 0 (or M) the length is y (or M−y), so *every* term has its number and its length in one fold pair.
The true mean of 1[y]1[length y]/(A·B) is not 1. With t = min(y, M−y): it is 1/ξ, except for g = 0, y > M−w (or g = M,
y < w), where it is 2/(ξ(1+b)). By program ([`special.out`](work_two_stars/special.out), ξ = 0.45): 2.22, 2.22, 3.04
against the claimed 1.
*Repair.* For tests with a special g define Φ° as the mean at the start. It is at least the product value, also when one
node touches both u and v (lengths y and M−y), so the normalisers stay at least ¼. Then:
(a) such tests are used only as lower bounds for normalisers, and for the choice of S;
(b) the laws in (ii), (iii) are then known near special nodes only up to a factor n^(Kc), not (1 ± KE). This is paid for
already: such pieces hold at most Kn^(1/5)·L = Kn^(1/2) nodes, the page's own term "4n^(1/5)L/n".
Tests F_x with x ∈ {0, M} have the same defect and are not needed (0 and M are never held by a piece node): drop them.
H with g special: drop likewise.

**R2. Tests that are used but not on the list.**
* The first node of a piece is drawn with weight h(y)/A(y)·1[|y−g|]/B(|y−g|). Its normaliser is R *with one or two
  further lengths*. R is listed only without. Add R with |y−g|, |y−g′|, and the same for y even and y odd (needed when the
  last node of even degree is the first node of its piece).
* Placing S needs, at time 0, the number of y in [M/4, 3M/4] with y and up to 5 lengths |y−g_j| available, also by parity.
  Add it (weight 1/n; 6 elements; an element may lie in up to 10 terms, so replace "at most 6" by "at most K").

Both have weights at most n^(−1+Kc), at most n^6 members, and mean at least ¼ (the second: at least n^(−Kc)). The proof
of the Lemma covers them unchanged.

**R3. Two elements used by one node.** Step (i) says two given elements are both used with probability at most
|C|²n^(−2+Kc). False for a number y and the length |y−g| when the node touches g, and for |y−g|, |y−g′|: one choice uses
both, probability n^(−1+Kc). Those are exactly the pairs in the tests "with further lengths".
*Repair.* Add n^(−1+Kc) per touching node. There are at most 2 per piece and 3n^(9/10) pieces, so the total is at most
n^(−1/10+Kc), already in the error of (iv). For all other pairs the claimed bound is right: two elements then fix the
numbers of two different nodes (number y and length |x−y| of its own edge fix x and y).

**R4. The factor V does not have a relative drift.** The three contributions cancel exactly (checked). But the error left is
KE·|C|h/(A n′)·(1 + ρ_i h/(n′A)) times 1[a available], not a multiple of V(a). After multiplying by the other factors
one gets a sum that is not a test on the list, so "E grows by K·E·|C|/(s_i n′)" does not follow for the repair tests.
*Repair.* Let E be the largest error of the F, R, H, D tests only. Steps (i)–(iii) use only F, R and H, so the growth bound
closes on these, with an absolute constant K₁. For a repair test bound the leftover crudely: every factor is at most n^(Kc),
so its drift is at most n^(Kc)·E·|C|/(s_i n′) per piece, total n^(Kc)·max E. It feeds back into nothing.

**R5. Order of the constants.** "K" covers two kinds. K₁ (growth of E) is absolute: it comes from at most 6 factors,
κ-sums at most 4, normalisers at least ⅛. K₂ (powers n^(K₂c) from 1/A, 1/B, 1/w, 1/z₀, q/(βn)) is absolute as well, since
ε, β, η are fixed powers of n^(−c). The growth factor is at most (e/β)^(K₁) ≤ n^(13K₁c). So: fix K₁, K₂; choose c with
(13K₁ + K₂)c < 1/20 and also n^(19/20+Kc) < z₀ε^11; then n₀. No circle.

## The attack, in the order of the brief

1. **Section 5.** *(ii)* W is symmetric, so π* ∝ 1[x]F_x/A(x) is kept exactly and the density f is only averaged: errors do
   not grow with depth. Right. Followed the law through a first node touching one or two cut nodes, along the path to the
   second touching node (the factor 1/B(|y−g′|) enters the child's step and changes no earlier node), and beyond it: each
   time the sum is an F with further lengths. Conditioning on G changes a law by L²n^(−1+Kc), total L²/n = n^(−2/5).
   *(iii)* right; k/b ≤ 1/z₀. *(iv)* right with R3, R4. *Corners:* h ≥ ½(1−z₀/w) everywhere, so A ≥ h·s/2 (uses
   ξη/2 ≤ β/32); b ≥ η where it is not 0, so k/(AB) ≤ K/(w·s²·η) ≤ n^(−1+Kc). A length is lost at relative rate
   b/B = 1/s even where b is small. *(v)* at most |C|n^(−1+Kc) per piece, squares at most Ln^(−1+Kc) = n^(−7/10+Kc). Right.
   A piece uses |C| or |C|+1 lengths where B counts |C|: another O(1) per piece, inside the n^(−1/10) term.
2. **Sections 2, 3.** Strip counts, corner, match: right, and sum of h = sum of b exactly (by program, three sizes; errors
   exactly 1/w; largest |a/ξ−h| below z₀/(2w)). Number and length of the same pair: only R1.
3. **Section 6.** At most Kβz + n^(19/20+Kc) values spoiled against zε^10/K choices: β/ε^10 = ε² → 0, and z > z₀. Right.
   At the end ρ = 0, so V counts only real cherries. Odd repairs: going through all pairs among t, t′, y₁, y₁′, y₃, y₄ and
   the cherry numbers, an identity in t′ occurs only for finitely many first b, at most 8. Right. q − 2r > 0 and ε²n
   candidates against Kε³n spoiled. Right.
4. **Special cases, parity.** x and x′ exist: otherwise every non-leaf neighbour of u or v has all its neighbours in {u, v},
   so it is one node of degree 2, and nothing is left for property 2. All lengths ≥ M, and M−2, are used once in every
   case. Every other length with M−ℓ ≤ z₀ is in Z or in the corner, as section 6 needs. (★) right.
5. **Section 4.** |S| ≤ 2n^(7/10)+8; the closure under branching gives at most two touching edges per piece; at most
   3n^(9/10) pieces. Right. Go through S from the root down, special nodes first: then at most 5 placed neighbours.

**Small remarks.** Section 5 (iv): "errors that add up" also holds the n^(7/10) nodes of S. Section 1: the bijection
avoiding y₀+d₀ = M needs r ≥ 3. "u's corner leaves have the parity of all its leaves" must count the leaves above M and M−2.
Section 8, lemma and the bound D ≥ 6: right (discriminant D²−6D+1).

## By program ([`work_two_stars/`](work_two_stars/))

| what | outcome |
|---|---|
| [`check.py`](work_two_stars/check.py): own checker, given only the tree and the numbers; three runs of `exact.cpp` with a dump added ([`mkdump.sh`](work_two_stars/mkdump.sh)); 1,000,000 nodes (two kinds) and 1,000,001 nodes | all three graceful, leaf counts right; control with two numbers swapped is rejected |
| [`ident.py`](work_two_stars/ident.py): section 1 as equalities of multisets on random values | at least 20,000 of each kind, no failure |
| [`drift.cpp`](work_two_stars/drift.cpp): section 4 with the **exact** weights h/A and k/(AB), which `exact.cpp` does not use; M = 1,000,000, 400,000 nodes, slack 0.45 down to 0.03 | below |

`drift.cpp` measures the mean of 1[available]/A over number bins and 1[available]/B over length bins; the Lemma says 1.

| run | after half | after 7/8 (slack 0.08) |
|---|---|---|
| exact weights, pieces of 200, path | 0.99 to 1.09 | 0.98 to 1.08 |
| exact weights, pieces of 200, random tree | 0.99 to 1.03 | 0.98 to 1.14 |
| exact weights, pieces of 50, path | 0.98 to 1.03 | 0.94 to 1.09 |
| control: no weights | 0.97 to 1.76 | 0.93 to 4.13 |

In the pieces of 50 the lengths outside the corner drift to 0.94; with 200 to 0.98. That is the cost of touching nodes, and
it falls with piece length as (iv) says. The random-tree run stopped after 7/8 on a bound of my sampler, not of the
method. No run tests the exponents: at this size n^(−1/20) is 0.5.

## My own fifth: missing statement B (a finish with no star)

**Lead (Observation on small random cases, no proof).** A cherry on a with leaves y, a−y uses numbers {y, a−y} and lengths
{y, a−y}, for *every* a, not only a ≥ M/2. So no half is left over if the free numbers and the free lengths are the *same*
set Z and Z splits into pairs with sums a₁, …, a_q, the numbers of the q cherries. Needed: Σ a_j = Σ Z.
**This cannot be done with the page's Z:** if Z is closed under y → M−y, then a_j has mean M. Using also the second kind (y₁+y₂ = M+a) does not
help: its numbers P′ would have to be closed under the mirror, with mean M/2, but their mean is above M/2. So Z must lean
to the small numbers, and the plan for the rest must be redone with weights 1 − ρ(x), 1 − ρ(ℓ) in place of the flat ζ.
The exact split itself looks easy: once all but one cherry is served, the equal sums serve the last one for free. A random
walk ([`sums.py`](work_two_stars/sums.py)) found exact splits for 30, 100, 300, 1,000 cherries in 3, 2, 2, 1 of 3 tries (6
seconds each; the others ran out of time), each checked. The a_j there were drawn from the matching law (sums of two
random elements of Z, then moved to the right total); for other laws nothing is known. This is a matching with
prescribed sums; its literature name should be searched before anyone starts.
Statement A (the longest lengths) is untouched by this.
