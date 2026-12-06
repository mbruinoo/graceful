# Referee report: confF REPORT.md (Folding/Block lemmas, Theorems 1-2, two dead-end arguments)

## Verdicts
| Claim | Verdict |
|---|---|
| Folding Lemma (and "every centrally symmetric rho arises this way") | no gap found |
| Block Lemma | no gap found (wording: it gives signed values; tables list absolute values) |
| Theorem 1 (Families A, B; every odd p >= 2q-1, q >= 1) | no gap found |
| Theorem 2 (Families C, D, E; even p >= 6q-2; even 2q <= p <= (8q-8)/3) | no gap found |
| "Inserting any block at one cut cannot raise q at fixed p" | GAP (argument does not reach the conclusion; claim false as worded) |
| "The identity is the only all-A design" | no gap found for p = 0 (the only case the argument treats); one-line repair for p > 0 |

## What was checked (all code in this directory, written from the tables; helper code not used)
* tables.py: own transcription of tables A-E. check.py builds tau from source/target/mode/mark only, folds, compares jump multiset with F(p,q) exactly.
  Every (p,q) with 1<=p,q<=200 in each family range: A 2600, B 2550, C 1300, D 384, E 1225 instances, 0 failures
  (at <=150 the counts 1481/1444/741/210/684 equal the helper's own Fproved.py output, 0 failures there too).
  For each instance: sources partition [1,n]; targets partition [1,n]; each block's source and target lengths agree; values recomputed from the Block Lemma agree with the values read off tau; the absolute values of each block are exactly the claimed progression; together they are the odds 1..2q-1 and evens 2..2p once each.
* symb.py (sympy, symbolic in k or h and q): source chain, target chain, equal lengths, block-value endpoints (up to sign) and the value tilings are identities for all parameters (28-40 identities per family, 0 failed). Nonnegativity/sign conditions are linear inequalities; they were checked numerically across the whole box.
* ranges.py (iv): A, B: stated range = exactly {all lengths >= 0}. C: same. D and E: stated range = exactly {all lengths >= 1}. The blanket sentence "lengths >= 1 exactly ... (>= 0 for C's boundary blocks)" is imprecise: A and B also need >= 0 (empty blocks at both ends of the range, e.g. A1 at p=4q-1, A3 at p=2q-1, B1,B4 at p=4q-3, B3,B5 at q=1; C3,C5 at q=1). Empty blocks cause no trouble: the Block Lemma is vacuous for l=0, claimed progressions are empty, tilings still close. Not a gap; suggested wording: "lengths >= 0 in A, B, C; >= 1 in D, E, exactly in the stated ranges".
  Nonnegative-length region is slightly larger than stated for D (also p = 6q-4 and 8q-6, plus a few sporadic points) and E (p = (8q-6)/3-type points such as (6,3), (14,6)); these are valid designs but not claimed; not an error.
* (v) coverage: Theorem 1 box points p<=200: 5050, none uncovered; Theorem 2: 2908, none uncovered. By hand: q=1: A for p=1,3, B for all odd p>=1, C for even p>=2 (needed p>=4). q=2: odd p>=3: A (3,5,7), B (p>=5); even p>=10: C (p>=10). q=3: odd p>=5: A (5..11), B (p>=9); even p>=16: D (p=16), C (p>=18). E is empty for q<=3 (needs q>=4; q=4, p=8 works). Even p between 8q-8 and 8q-6 contains no even number, so D and C meet. Only extra point covered outside the stated theorems: (2,1) by C.
* brute_fold.py: for n<=6, all 50,362 marked tau: rho is a permutation and its jumps equal {+-v(x)}. The set of rho obtained equals, for each n<=6, the set of ALL centrally symmetric permutations enumerated independently (2^n n!: 2, 8, 48, 384, 3840, 46080). General proof also fine: for each pair {y,2n+1-y} exactly one pair {x,2n+1-x} maps onto it, and D/A is read off from whether rho(x)<=n.
* allA.py: all permutations of n<=9, all-A marking: the |v| multiset equals the one of some F(p,q), p+q=n, only for p=0, and then for exactly one tau (identity).
* insert.py, insert_rho.py: insertion tests (below).

## Dead-end 1: "Inserting any block at one cut cannot raise q at fixed p"
Gap. Exact step: the sentence "So the cut would have to separate exactly the odd arcs."
* The written argument (new block odd; E_n u (E_c+2t) = E_n u E_c; cancel E_n; sum comparison) is valid in the unfolded model of cut.py (rho on [1,2n]; insert a block of L=2t points; arcs crossing the cut gain L in absolute value). It proves only the necessary condition E_c = empty (no even arc crosses the cut) and that the new block has odd jumps only. It does not prove impossibility, and E_c = empty does not mean "separates exactly the odd arcs" (odd arcs may stay uncrossed). cut.py tests the stronger condition crosses == odd, so its "no cut for p=2, q<=8" is not what the argument needs.
* The necessary condition is satisfiable: all designs of F(1,q) (q=2,3,4) have a cut crossed by no even arc (6/6, 42/42, 214/214 designs; F(2,2): 28/44; F(3,2): 80/344).
* Direct exhaustive test in that model (insert_rho.py: every design of F(p,q) with 2(p+q)<=12, every cut, L=2 and 4, every permutation of the new block): zero successes for p>=1 (F(1,1..5), F(2,1..4), F(3,1..3)), so the claim is not refuted there, but it is not proved by the written text.
* p = 0 is a counterexample to the claim as worded: F(0,q) -> F(0,q+1), q<=6 (reverse block). So "at fixed p" needs p >= 1.
* In the folded model (tau, marks; insert t cells at position cut c and value cut c) the claim is false: F(2,2) -> F(2,3): tau=(3,4,2,1), marks DADA becomes tau=(3,5,2,4,1), marks DADAA (jumps 2,3,1,4 become 2,4,1,3,5). Crossing arcs change by t, not 2t, so the E_c+2t bookkeeping does not apply there (insert.py: successes for F(2,q)->F(2,q+1) for q=2,3,4 and more).
Repair needed: state the model (unfolded rho, block of even length L, new block a permutation of the new points); weaken the conclusion to "necessary: no even arc crosses the cut and the block has only odd jumps"; replace "separate exactly the odd arcs" by "no even arc crosses"; restrict to p >= 1; say the impossibility for p=2, q<=8 is computational and covers only the stronger condition; note it fails in the folded model.

## Dead-end 2: "The identity is the only all-A design"
No gap found for what the argument treats: all-A with A cells carrying exactly the odds (F(0,n)): v = 2n+1-tau(x)-x >= 1, odd, so x+tau(x) runs over 2,4,...,2n; induction: if tau(j)=j for j<k, the cell with sum 2k has x,tau(x)>=k, so x=tau(x)=k. Correct; brute force n<=9 agrees. Repair (wording): say "all-A design of F(0,n)". For completeness, p>0 is impossible by one line: all-A gives sum v = n^2, while sum F = q^2+p(p+1); equality forces p(2q-1)=0. The "heuristic consequence" is explicitly a heuristic.

## Other notes
* Block Lemma values are signed; A1, A2, C3, D1, D4, E2, E4 are negative and the tables give absolute values (fine since jumps come in +- pairs). The lemma covers only (D, reversed) and (A, translated), which are the only block kinds used.
* "gadget2's Lemma 4 is a special case" was not checked.
