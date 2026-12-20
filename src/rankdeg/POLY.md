# Conjecture G by polyhedra and flows (worker run, 20 Dec 2026)

**Result.** The fractional form of Conjecture G is **Proved**: every nonincreasing graphical sequence is the degree
vector of a *fractional* shift-closed graph (weights in [0,1], nonincreasing along each diagonal). The proof is
three lines. It combines the classical vertex theorem for the polytope of degree partitions with §2a of
[`GRAPHICAL.md`](GRAPHICAL.md). So on nonincreasing integer sequences with even sum, the LP relaxation is feasible
exactly on the Erdős–Gallai sequences, and a nonincreasing b is LP-infeasible exactly when some Erdős–Gallai
inequality fails. *(corrected after referee report, 20 Dec 2026)* The earlier wording dropped "with even sum" (without it the claim is false: b = (1,1,1),
M = 3, has odd sum but the triangle with weights ½ realises it fractionally) and said "every Farkas obstruction is
an Erdős–Gallai inequality", which is more than is shown: not every certificate vector w is an EG normal. What is left of Conjecture G is integrality alone, and two
simple integrality routes are dead:
* the fibre polytope of a fixed b has fractional vertices (smallest: b = 2,2,2,2);
* the rod polytope fails the integer decomposition property off the chamber (smallest: (2,1,2,1)).

So any rounding argument has to use sortedness. **Proved**: explicit realisations of every k-regular and every
near-regular sequence k^a (k−1)^{M−a}. Counterexample hunt with an exact CP-SAT solver: 0 infeasible instances
(tally in §4). Theorem F, its corollaries and Lemma R were refereed on 20 Dec 2026 by graph_A and graph_B; see [`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md), G5a–G5c. The rest has not been refereed. *(corrected after referee report, 20 Dec 2026)* Notation as in [`GRAPHICAL.md`](GRAPHICAL.md) §1.

## 1. The rod polytope

Write x[d][i] ∈ {0,1} for "i < t_d" (d = 1..M−1, i = 0..M−d−1). Shift-closed graphs are exactly the 0/1 points
with x[d][i] ≥ x[d][i+1], and deg(j) = Σ_d x[d][j] + Σ_{d≤j} x[d][j−d].

Relax to x ∈ [0,1]. For fixed d, the monotone vectors x[d][·] form a simplex. Its vertices are the prefix
indicators, i.e. the rods of length 0..M−d. Its image under the degree map is

  Δ_d = conv{ g_{d,ℓ} : ℓ = 0..M−d },  g_{d,ℓ} = 1_{[0,ℓ)} + 1_{[d,d+ℓ)}   (the rod laid twice).

So the set of fractional degree vectors is the Minkowski sum **Q_M = Δ_1 + … + Δ_{M−1}**, the *rod polytope*.
Conjecture G says: every lattice point of Q_M ∩ C with even sum is a sum of vertices, one from each Δ_d. Here C is
the cone b_0 ≥ … ≥ b_{M−1}.

Each x is a fractional graph with edge weights in [0,1], so Q_M ⊆ D_M. D_M is the degree-sequence polytope, the
convex hull of all degree sequences, with facets Σ_A b − Σ_C b ≤ |A|(|A|−1) + |A||B| (Koren 1973,
https://doi.org/10.1016/0095-8956(73)90042-9).

**Variables y (the change of variables suggested in the brief).** Set y[d][ℓ] = x[d][ℓ−1] − x[d][ℓ], the weight on
"t_d = ℓ". Then y ≥ 0 and Σ_ℓ y[d][ℓ] ≤ 1, and the column of y[d][ℓ] is g_{d,ℓ}: two intervals of ones. A column with
two intervals is not an interval matrix, and the matrix is not totally unimodular. The fibre polytope
F_b = {y : degree = b} has fractional vertices. Smallest example: b = (2,2,2,2) with y = ½ on (d=1, ℓ=3), 1 on
(d=2, ℓ=2), ½ on (d=3, ℓ=1). Counts of sorted graphical b whose F_b had a fractional vertex (3 random objectives
each), M = 4..9: 2, 7, 42, 174, 769, 3064 (`lp.py scan M`). **Fails**: "F_b is integral".

## 2. The fractional theorem

**Theorem F (Proved).** *Let b be nonincreasing and graphical. Then b ∈ Q_M: some x ∈ [0,1], nonincreasing along
each diagonal, has degree vector b.*

*Proof.*
1. A degree partition is a nonincreasing degree sequence. The convex hull of the degree partitions of length M has
   as its extreme points exactly the 2^{M−1} threshold partitions (Bhattacharya–Sivasubramanian–Srinivasan, *The
   polytope of degree partitions*, Electron. J. Combin. 13 (2006) R46, https://doi.org/10.37236/1072;
   arXiv:math/0512402, https://arxiv.org/abs/math/0512402). **Classical.** So b = Σ_k λ_k c_k, a convex
   combination of nonincreasing threshold sequences c_k.
2. Each c_k has a shift-closed realisation x^(k), its own threshold graph labelled by degree
   ([`GRAPHICAL.md`](GRAPHICAL.md) §2a, **Proved**).
3. x = Σ λ_k x^(k) lies in [0,1], is nonincreasing along each diagonal (each summand is), and has degree vector
   Σ λ_k c_k = b, because the degree map is linear. ∎

In the picture: every graphical b is a *weighted stack of staircases*. Each threshold graph is a shifted Ferrers
shape, so each diagonal is a prefix. Averaging prefixes gives a monotone profile on each rail.

**Corollaries (Proved).**
* For nonincreasing integer b with even sum, the LP {x ∈ [0,1], monotone, degree = b} is feasible ⇔ b passes
  Erdős–Gallai. ⇐ is Theorem F. ⇒ is Q_M ⊆ D_M together with Koren's theorem (the lattice points of D_M with even sum
  are the degree sequences). Machine check, independent of the proof: every nonincreasing b with entries in [0,M−1]
  and even sum, M ≤ 9 (4,361 graphical out of 12,190 at M = 9; `lp.py scan M`). LP-feasible and Erdős–Gallai
  agree on every one.
* Farkas: the LP is infeasible exactly when some w satisfies w·b > Σ_d max(0, max_ℓ w·g_{d,ℓ}). On nonincreasing
  integer b with even sum, such a certificate exists exactly when an Erdős–Gallai inequality fails. So **on the
  chamber, a Farkas certificate exists exactly when some EG inequality fails** *(corrected after referee report, 20 Dec 2026)*; this does not say
  that each certificate w is itself an EG inequality (the earlier wording "every Hall/Farkas cut of the rod LP on
  the chamber is an EG inequality" claimed that). This is the first half of the brief's proof plan.
  Both referees note that ⇒ needs only *validity* of the EG inequalities on D_M, not Koren's facet theorem: with
  A = the first k vertices, B = {i > k : b_i ≥ k}, C = the rest, Σ_A b − Σ_C b ≤ k(k−1) + k|B| holds for every
  degree sequence (count edges at A), hence on D_M ⊇ Q_M, and at b it is the k-th EG inequality. The second
  half, integrality, is false for F_b (§1). It is the whole content of Conjecture G.

**Real points of the chamber.** The vertices of D_M ∩ C, a polytope cut out by the prefix-minus-suffix Koren
inequalities, are exactly the 2^{M−1} nonincreasing threshold sequences. Status: Observation, M ≤ 11. The check is
`vert.py M`: cddlib vertex enumeration in floating point, with each vertex rationalised and re-checked exactly,
giving 4, 8, …, 1024 vertices for M = 3..11. Hence Q_M ∩ C = D_M ∩ C for M ≤ 11. (This also follows from BSS if
their polytope equals D_M ∩ C, which we did not check in their paper.) The constraint matrix of D_M ∩ C is *not*
totally unimodular (`tu.py 3`: rows (−1,−1,−1) and (−1,1,0) give determinant −2), so integrality of these vertices
is not a TU effect.

## 3. Why integrality must use sortedness

**IDP fails off the chamber.** Some lattice points of Q_M with even sum are not degree vectors of any shift-closed
graph (`idp.py M`, exhaustive):

| M | lattice points of Q_M, even sum | realised | not realised | of which nonincreasing |
|---|---|---|---|---|
| 3 | 6 | 6 | 0 | 0 |
| 4 | 24 | 23 | 1 | 0 |
| 5 | 111 | 107 | 4 | 0 |
| 6 | 568 | 536 | 32 | 0 |

The smallest is (2,1,2,1): it is fractionally realisable but has no shift-closed graph. **Fails**: "Q_M has the
integer decomposition property". Every failure is off the chamber, so Conjecture G is a chamber phenomenon. A proof
cannot be a generic Minkowski-sum rounding (for example a discrete-convexity or M-convex argument on the Δ_d alone).
It must use b_0 ≥ … ≥ b_{M−1}.

**Where the rounding would have to happen.** Theorem F produces the specific fractional point x̄ = Σ λ_k x^(k), a
convex combination of staircases. The remaining gap, stated exactly: *for nonincreasing graphical b, the face of
Q_M ∩ C through b contains a lattice decomposition (one rod per rail).* Equivalently, some 0/1 point of F_b exists.
Not attempted: dependent rounding of the λ_k along a chain of thresholds in the majorisation order. A chain is
natural, because the threshold partitions adjacent on the BSS polytope differ by a single edge flip (their edge
count 2^{M−2}(2M−3)). That is the Robin Hood Lemma of [`GRAPHICAL.md`](GRAPHICAL.md) §2b in polyhedral clothing,
left to the other worker.

## 4. Counterexample hunt at size

Solver: `gsat.py`, CP-SAT (OR-Tools 9.15) on x[d][i] with x[d][i] ≥ x[d][i+1] and the degree equations, 4 workers.
Every solution is re-checked by recomputing degrees. Graphicality of every instance is checked twice: Erdős–Gallai
and Havel–Hakimi.

Families:
* `gnp`: degree sequences of G(M,p), p ∈ {.03, .1, .3, .5, .7, .9, .97};
* `tree`: random Prüfer trees;
* `regular`: k^M with 0–3 random sorted unit transfers;
* `nearthr`: a random threshold sequence, then 1–5 random sorted unit transfers;
* `egtight1`: a threshold sequence (all EG tight), then exactly one unit moved;
* `runs`: 1–4 constant runs of random lengths and values, kept if graphical;
* `k,k-1`: k^a (k−1)^{M−a}.

| M | gnp | tree | regular | nearthr | egtight1 | runs | k,k-1 |
|---|---|---|---|---|---|---|---|
| 30 (40 each, 60 s) | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 |
| 60 (40 each, 60 s) | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 | 40/40 |
| 100 (8 each, 60 s) | 6 + 2 via retry | 8/8 | 6 + 2 via retry | 8/8 | 8/8 | 4 + 3 via retry, 1 timeout | not run (Lemma R2) |
| 150 (3 each, 40 s) | 0/3, 3 timeouts | 2/3, 1 timeout | 1/3, 2 timeouts | 3/3 | 3/3 | 0/3, 3 timeouts | not run (Lemma R2) |

Total: 626 instances, 0 infeasible, 616 solved, 10 unresolved (1 at M = 100, 9 at M = 150; the two densest
G(150, p) instances also timed out on a 30 s retry). "Via retry" means `retry.py` with a 120 s limit solved the
complement-reversal (§2c of GRAPHICAL.md) and mapped the solution back; dense instances are much easier that way.
At M = 150 the solver, not the conjecture, is the wall: no time was spent on longer runs.

An infeasible verdict would have been a counterexample. There were none. Timeouts are not evidence either way.
Status of Conjecture G unchanged: **Conjecture**.

## 5. Regular and near-regular sequences (explicit)

**Lemma R1 (Proved).** If kM is even and 0 ≤ k ≤ M−1, then k^M is realised by the circulant C_M(S), where
S = {1, …, ⌊k/2⌋} together with M/2 when k is odd. Concretely:
* t_d = M−d and t_{M−d} = d for d ≤ ⌊k/2⌋;
* t_{M/2} = M/2 when k is odd;
* every other t_d = 0.

*Proof.* A full diagonal pair d, M−d gives each vertex j exactly two neighbours, j ± d mod M. These are distinct
when 2d ≠ M, and d ≤ ⌊k/2⌋ ≤ (M−1)/2 makes d ≠ M−d. The diagonal M/2 at full length M/2 is a perfect matching.
The diagonals used are distinct. ∎

In brackets: ⌊k/2⌋ pairs of complementary full rails, plus the nested matching of
[`GRAPHICAL.md`](GRAPHICAL.md) §3 when k is odd.

**Lemma R2 (construction; Proved in the case split below, as corrected; machine-checked M ≤ 60, 36,049 sequences, `nearreg.py 60`).**
Let b = k^a (k−1)^{M−a} with 0 < a < M be graphical. The sum (k−1)M + a is even.

* If (k−1)M is even, then a is even. Take a (k−1)-regular circulant avoiding the difference a/2 (and M − a/2), and
  add the rod t_{a/2} = a/2. That rod is a perfect matching on vertices 0..a−1, edges (i, i+a/2), so it raises
  exactly the first a degrees by one. The circulant needs ⌊(k−1)/2⌋ half-differences from [1, (M−1)/2] other than
  a/2. These exist unless k = M−1 with M even (then ⌊(k−1)/2⌋ = ⌊(M−1)/2⌋ and the only half-differences are
  used up; when M is odd the matching is not needed and a/2 can always be avoided).
* Otherwise, that is if (k−1)M is odd, or k = M−1 with M even, apply complement-reversal
  ([`GRAPHICAL.md`](GRAPHICAL.md) §2c), t_d ↦ M−d−t_d, once. It sends b to b' = (k')^{a'} (k'−1)^{M−a'} with
  k' = M−k, a' = M−a, which falls in the first case:
  * (k−1)M odd means M odd and k even, so k' = M−k is odd, (k'−1)M is even, and k' ≤ M−2 (k ≥ 2), so case 1
    applies to b';
  * k = M−1 with M even gives k' = 1, and a is even by parity, so a' is even; case 1 applies with the empty
    0-regular circulant plus the rod t_{a'/2} = a'/2 (M = 2 has no instance). ∎

*(Corrected after referee report, 20 Dec 2026.)* The earlier split sent "(k−1)M odd, or k ≥ M−2" to
complement-reversal and claimed the image falls in the first case. That routing is circular when M is odd and
k = M−2: the image has k' = 2 and (k'−1)M = M odd, so it is sent back. Smallest instance M = 3, b = (1,1,0); next
M = 5, b = (3,3,2,2,2), which case 1 realises directly (the pentagram, diagonals 2 and 3 full, plus the edge (0,1)).
Both referees found this (graph_A, graph_B). `nearreg.py` never followed the written routing: it tries case 1
first and applies complement-reversal once, to case 1, only when the circulant does not exist; that is the split
written above. Re-run 20 Dec 2026: `python3 nearreg.py 40` gives 10,699 sequences, 0 failures; `python3 nearreg.py 60`
gives 36,049 sequences, 0 failures.

The script builds every case M ≤ 40 and recomputes degrees: 0 failures. These were the families hardest for greedy
rules (GRAPHICAL.md §5.1). They are now explicit, and in each one every rail is either empty, full, or a single
nested matching.

## 6. Killed ideas (smallest counterexamples)

| idea | status | smallest witness |
|---|---|---|
| fibre polytope F_b integral (y-variables TU) | **Fails** | b = 2,2,2,2 (§1) |
| constraint matrix of D_M ∩ C totally unimodular | **Fails** (vertices are still integral, M ≤ 11) | M = 3 (§2) |
| rod polytope Q_M has the integer decomposition property | **Fails** | (2,1,2,1), M = 4 (§3) |
| LP feasibility differs from EG on sorted b | **Fails**, and now Proved impossible (Theorem F) | none |

## Files
```sh
python3 gsat.py one 2,2,2,2            # solve one b
python3 gsat.py hunt M count tl seed   # §4 hunt (all families)
python3 retry.py hunt.log 300          # §4 timeouts, via complement-reversal
python3 lp.py scan 9                   # §1, §2 LP vs EG, fractional vertices
python3 vert.py 11                     # §2 vertices of D cap chamber (needs pycddlib-standalone)
python3 tu.py 3                        # §2 not TU
python3 idp.py 6                       # §3 IDP failures (≈ 1 min at 6)
python3 frac.py 10 3000                # sampled vertices of D cap chamber, fractional realisability
python3 nearreg.py 40                  # §5
```
