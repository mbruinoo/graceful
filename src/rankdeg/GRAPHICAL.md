# Graphical sequences and shift-closed graphs (worker run, 20 Dec 2026)

**Result.** No proof yet. The statement is now pinned down exactly, and it reduces to one lemma about moving a
single unit of degree. Its side conditions are exact: the statement holds only for positive profiles. The
smallest failure once a zero slot is allowed has 4 dots: the profile (3,0,1,2) and its mirror (2,1,0,3).
**Proved** (given classical majorisation facts): every threshold sequence has a shift-closed realisation.
**Proved**: the conjecture is equivalent to a "Robin Hood" lemma, which says realisability survives moving one unit
of degree from a larger-degree vertex to a smaller-degree vertex while keeping the order. The lemma is the exact gap.
New evidence for the conjecture: exhaustive for every nonincreasing graphical sequence on M ≤ 12 vertices, checked by
a second, independent search (a vertex-by-vertex search, not the bracket enumeration of `orders.cpp`). Random graphical
sequences at M = 20, 30 and 50 vertices: every one realised (annealing search; numbers in §4). Literature: the
statement was not found in the searches run (§6). Four proof routes were killed (§5).
§1 side conditions, §2a, §2b and §3's matching uniqueness were refereed on 20 Dec 2026 by graph_A and graph_B; see [`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md), G3a–G3d. The rest has not been refereed. *(corrected after referee report, 20 Dec 2026)* Setting as in [`NOTES.md`](NOTES.md) §1a and §3, and the paper's T1:
A. Younso, hexagon:2612.01473v1 (https://hexagonmath.org/2612.01473v1).

## 1. The statement

Vertices 0..M−1. A graph is **shift-closed** if (i, j) an edge with 1 ≤ i < j implies (i−1, j−1) an edge.
Equivalently there are numbers t_d (d = 1..M−1, 0 ≤ t_d ≤ M−d) and the edges of difference d are exactly
(0, d), (1, 1+d), …, (t_d−1, t_d−1+d): each diagonal of the adjacency matrix is filled from its top-left end.
There are M! such graphs, one for each vector t, and they are the bracket vectors on M+1 dots (a_d = t_d).

**Rod picture.** Write rod d for an interval of length t_d. It is laid twice, once at [0, t_d) and once at
[d, d+t_d). The degree of vertex j is the number of the 2(M−1) laid rods covering j:

  deg(j) = #{d : t_d > j} + #{d : d ≤ j < d + t_d}.

In the bracket picture, vertex j is gap j and b_j is the T1 tail sum; the rod is the auxiliary-graph view of bracket d.
The number of non-empty rods is deg(0) = b_0. So Conjecture G asks for b_0 intervals [d, d+ℓ) inside [1, M),
with pairwise distinct left ends d. Each interval is also laid at [0, ℓ), and together they must cover every j
exactly b_j times.

**Conjecture G.** *Let b_0 ≥ b_1 ≥ … ≥ b_{M−1} ≥ 0 be graphical (Erdős–Gallai). Then some shift-closed graph on
0..M−1 has deg(j) = b_j for every j.* The vertices are labelled in nonincreasing order of degree, and the labelling
matters.
Equivalently, in the home picture: *a slot-degree profile with every slot degree ≥ 1 is the profile of some bracket
vector (one bracket of each length, any starts) exactly when its tail sums pass Erdős–Gallai.*

**Side conditions (Proved, a few lines).** Let δ_0..δ_m be a profile on m+1 dots (δ_i ≥ 0, Σδ = 2m), M = m and
b_j = Σ_{i>j}(δ_i − 1). Then:
* b_{j−1} − b_j = δ_j − 1 for 1 ≤ j ≤ m−1.
* b_{m−1} = δ_m − 1.
* b_0 = m − δ_0.

So *b is nonincreasing with 0 ≤ b_j ≤ M−1 exactly when every δ_i ≥ 1*. Positive profiles are in bijection with
nonincreasing sequences with entries in [0, M−1]. Nothing else is needed: parity and the rest of graphicality are
the Erdős–Gallai test itself. The EG-passing positive profiles are then exactly the graphical partitions, with
counts 1, 2, 4, 11, 31, 102, 342, … ([NOTES.md](NOTES.md) §3).

**Positivity is needed (Fails without it).** If some interior slot has degree 0, b has an ascent. The smallest
failure has 4 dots: profile **(3,0,1,2)**, b = (0,1,1). That b is graphical (one edge, 1–2), but a shift-closed
graph containing (1,2) also contains (0,1). Its mirror is (2,1,0,3), b = (1,1,2). In bracket terms: slot 0 has
degree 3, so it carries the brackets of lengths 1, 2 and 3; the length-1 bracket then lands on slot 1, which was
meant to have degree 0.

Profiles with a zero slot that pass EG but have no bracket vector (`python3 sides.py 7`):

| dots | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| pass EG | 4 | 31 | 207 | 1320 | 8434 |
| no bracket vector | 2 | 19 | 131 | 886 | 5700 |

Status: Observation (exhaustive, all profiles on ≤ 8 dots). The script also asserts the positive-profile
equivalence on every profile it sees.

## 2. What is proved

**(2a) Threshold sequences are realised.** Let b be a threshold sequence: the degree sequence of a threshold graph,
equivalently one where the Erdős–Gallai inequality is tight for every k ≤ m(b) = max{k : b_k ≥ k−1}
(Hammer–Ibaraki–Simeone 1978; the inequalities with k > m(b) need not be tight). *(corrected after referee report, 20 Dec 2026)* The earlier wording
"every Erdős–Gallai inequality is tight" claimed more than the classical characterisation; the proof below uses only
"degree sequence of a threshold graph". Its only realisation
is the threshold graph. Label it by nonincreasing degree. In a threshold graph, deg u ≥ deg v implies
N(v)∖{u} ⊆ N[u] (the vicinal preorder is total; Chvátal–Hammer 1977, Mahadev–Peled 1995). Take an edge (i, j)
with i < j and any i' ≤ i, j' ≤ j, i' ≠ j':
* deg i' ≥ deg i and j ≠ i', so j ∈ N(i').
* Then deg j' ≥ deg j, so i' ∈ N(j') (when i' ≠ j').

So the graph is shifted in the usual sense, and with i' = i−1, j' = j−1 it is shift-closed. **Proved** (from the
classical fact). There are 2^{M−1} such sequences, and `upstep.py` counts exactly 2^{M−1} maximal sequences for
M = 3..9. Each has a unique realisation, hence fibre 1 in §4's table.

**(2b) Reduction to one lemma.** Three classical facts:
1. Majorisation is taken among nonincreasing integer vectors with the same sum. The graphical ones form a down-set:
   b ⪯ c with c graphical implies b graphical (Ruch–Gutman 1979; also Merris 2003).
2. The maximal graphical sequences are exactly the threshold sequences (Hammer–Ibaraki–Simeone 1978;
   Peled–Srinivasan 1989; Merris–Roby 2005).
3. If b ⪯ c (nonincreasing integer vectors), b is reached from c by unit transfers c → c − e_i + e_j (i < j). Every
   intermediate vector is nonincreasing and lies between b and c (Muirhead 1903; Marshall–Olkin–Arnold, *Inequalities*,
   5.D). The sharpest source for "every intermediate is nonincreasing" is T. Brylawski, *The lattice of integer
   partitions*, Discrete Math. 6 (1973) 201–219: every interval of the dominance order has a maximal chain of covers,
   and the covers are exactly such unit transfers; the chain stays within vectors of length M because b ⪯ c bounds
   the number of nonzero parts. *(corrected after referee report, 20 Dec 2026)*
   Fact 2 is classically stated for partitions without fixed length; that is harmless here because a threshold c
   above b has no more nonzero parts than b, so it fits in M entries padded with zeros. *(corrected after referee report, 20 Dec 2026)*

**Robin Hood Lemma (Conjecture).** *Let c be nonincreasing, with a shift-closed realisation. Let i < j, and let
b = c − e_i + e_j be nonincreasing. Then b has a shift-closed realisation.* (b is then automatically graphical.)

**Proved**: Robin Hood Lemma ⇒ Conjecture G. Take b graphical. By fact 2 it lies below a threshold c, which is
realised (2a). Walk down the chain of fact 3; every step keeps realisability. The converse also holds, trivially,
because every b in the lemma is graphical. **So the lemma is the whole gap.** In the picture, it says: one unit of
coverage can always be moved from an earlier gap to a later one, keeping the gaps sorted, by re-laying the rods.

**(2c) Two structural facts used to kill routes.**
* **Front deletion.** N(0) = {d : t_d ≥ 1} is the set of differences the graph uses. Deleting vertex 0 and shifting
  gives the shift-closed graph with t''_d = max(t_d − 1, 0), using only differences in N(0). Conversely, a new
  front vertex must be joined to every difference the smaller graph uses. **Proved** (definition-chasing).
* **Symmetry.** Complement, then reverse (i ↦ M−1−i), maps shift-closed graphs to shift-closed graphs
  (t_d ↦ M−d−t_d), and maps nonincreasing graphical b to nonincreasing graphical (M−1−b_{M−1−j}). **Proved.**

## 3. The perfect matching: why vertex-by-vertex methods fail

The sequence 1^{2k} has exactly one shift-closed realisation: the edges (i, i+k), i < k (t_k = k, every other rod
empty). Vertex 0 has one neighbour, so exactly one rod is non-empty. All edges then share one difference d, and
covering 2k vertices with pairwise disjoint edges (i, i+d) for i < t_d forces t_d = d = k. **Proved.**
In brackets: k nested brackets of length k, one starting at each of the first k slots.
So vertex 0 must be joined to the *middle* vertex k, not to vertex 1. The residual after deleting vertex 0 is not
sorted. Every Havel–Hakimi-type step that joins the top vertex to the next-largest degrees is therefore wrong
already here.

## 4. Computation

| check | range | result |
|---|---|---|
| `explore.py 8` (all M! rod vectors) | M ≤ 8 | every nonincreasing graphical b realised. Distinct sequences realised (any order): 2, 6, 23, 107, 536, 3076, 18143 for M = 2..8. Largest fibre over sorted b: 1, 1, 2, 3, 5, 10, 24 for M = 2..8. Fibre 1: 2, 4, 10, 20, 42, 84, 170. |
| `chain exh M 1` (vertex-by-vertex search, independent of `orders.cpp`) | M ≤ 12 | 0 sequences without a realisation (222,117 at M = 12) |
| `anneal 20 20 2`, `anneal 30 200 3` | 220 random | all realised |
| `anneal 50 100 4`, then the 12 misses rerun with 2·10^8 steps | 100 random | all realised |
| `anneal 100 20 7 200000000` | 20 random | 3 found; 17 unresolved with residual f between 4 and 10. Three were rerun as their complement-reversals (§2c) with 3·10^8 steps, still unresolved. This is the annealer's limit, not evidence against G: it has no exact certificate either way at 100. |

The random sequences are degree sequences of G(M, p) with p uniform in [0.05, 0.95], sorted. That is a biased
sample (it favours "middle" sequences) and says nothing about threshold-like extremes. Status of Conjecture G:
**Conjecture**, with the evidence above (Observation: exhaustive M ≤ 12, i.e. all positive profiles ≤ 13 dots).

The count route (task iii): the map t ↦ deg is far from injective onto sorted sequences, and at M = 8 only 1,213 of
the 18,143 distinct realised sequences are sorted. Fibres over sorted b are small (≤ 24 at M = 8), so there is no
slack to argue by counting. The unsorted realised sequences dominate, and they are what an induction lands on (§3).

## 5. Killed routes

1. **Greedy, vertex by vertex** (`chain.cpp`): choose R_j ⊆ R_{j−1}, joining j to the targets of largest residual
   need, with ties to the smaller or the larger difference. **Fails**: already 2 of 11 at M = 4, namely 2,2,2,2 (the
   4-cycle needs N(0) = {1, 3}) and 1,1,1,1 (§3). At M = 12, 149,166 of 222,117 fail with ties to the larger difference. Backtracking
   always succeeds (≤ 12).
2. **Front vertex joined to a set that leaves a sorted residual** (`front.py`): **Fails**, smallest case 1,1,1,1
   (needs N(0) = {2}; §3). 77 of 1,213 sorted b at M = 8 have no realisation whose N(0) leaves a sorted residual.
   Also killed: "N(0) is an interval of differences" (2,2,2,2), and "some realisation has t nonincreasing in d"
   (1,1,1,1).
3. **Toeplitz realisations** (each rod empty or full): **Fails**, e.g. 4,3,3,2,2,1,1 has no Toeplitz realisation
   (arXiv:2112.14371). It has 7 shift-closed realisations, e.g. t = (1,3,1,3,0,0) (`sides.py`).
4. **Local search in rod space** (`localmin.py`): f = Σ|deg − b|, with moves changing one or two rods by ±1. **Fails**:
   local minima exist, the smallest being b = (1,1,0) at t = (0,1) with single moves. With two moves, 24 stuck
   (b, t) pairs at M = 4, e.g. b = (1,1,0,0), t = (0,2,0). Annealing gets out of them in practice.
5. **Robin Hood Lemma from every realisation** (`transfer2.py`): from an arbitrary realisation of c, the nearest
   realisation of b can be far. The L1 distance reaches 12 at M = 8. **Fails** as a local surgery from an arbitrary
   realisation.

6. **A fixed canonical realisation for the Robin Hood step** (`canon.py`). Rules tried: lexicographic
   max or min of t; the same read from d = M−1; min or max of Σ d·t_d; min or max of Σ t_d². Each one asks that
   the chosen realisation of some up-neighbour c be one rod exchange from a realisation of b. **Fails**: all eight
   survive M ≤ 5 and break at M = 6, e.g. lexmax at 1^6 (the matching of §3) and lexmin at 2^6.

**What survives** (`transfer.py`, `upstep.py`): for every sorted unit transfer c → b, *some* pair of realisations
is close. The least L1 distance is 2 or 4 for all transfers with M ≤ 8, with largest value 8 at M = 9. Every
non-threshold sorted graphical b has *some* upward neighbour c, with realisations of b and c differing in exactly
two rods, one 1 longer and one 1 shorter. Status: Observation, M ≤ 9.
This is the form an induction down the majorisation lattice would need. The exact gap is to name *which*
realisation of c to start from, a canonical realisation stable under one rod exchange.

## 6. Literature

Not found in the searches run. Searches (web, 20 Dec 2026), on:
* degree sequence realisation with "shift" / closed diagonal / Toeplitz;
* Younso with graceful / Erdős–Gallai;
* Toeplitz graph degree sequences;
* constructive Erdős–Gallai proofs;
* realisation with each difference class an initial segment;
* shifted graphs / threshold / majorisation (Klivans–Reiner);
* adjacency-matrix diagonals and initial segments;
* Toeplitz degree characterisation (Euler, Zamfirescu);
* Choudum's canonical realisation;
* graphs closed under downward translation;
* graceful labelling with degree sequence.

How the usual notions differ:
* **Shifted** (= threshold, degree-ordered) graphs: closed under lowering *either* endpoint, (i, j) ↦ (i', j') with
  i' ≤ i, j' ≤ j. The adjacency matrix is a Ferrers shape, there is exactly one realisation, and only threshold
  sequences arise. Shifted ⊂ shift-closed (§2a). Here only the *diagonal* move (i−1, j−1) is required, and each
  diagonal is filled independently.
  Sources: Klivans–Reiner, arXiv:math/0610787 (https://arxiv.org/abs/math/0610787); Klivans, arXiv:math/0703114.
* **Toeplitz graphs**: every diagonal empty or full; a strict subclass, and not every graphical sequence is
  Toeplitz (arXiv:2112.14371, https://arxiv.org/abs/2112.14371).
* **Constructive EG proofs**, which never constrain edge differences:
  * Choudum 1986, https://doi.org/10.1017/S0004972700002872;
  * Tripathi–Vijay 2003, https://doi.org/10.1016/S0012-365X(02)00886-5;
  * Tripathi–Venugopalan–West 2010, https://doi.org/10.1016/j.disc.2009.09.023;
  * Aigner–Triesch 1994, https://doi.org/10.1016/0012-365X(94)00104-Q.
* **Kruskal–Katona / compression shifting** acts on set families, not on graphs with a fixed degree sequence. The
  "(i, j)-shifts" of arXiv:1212.5443 move a 1 within a row; that is a different operation.

Conjecture G would sit strictly between "graphical ⇔ majorised by a threshold sequence" (classical) and a
canonical-realisation theorem.

## Files and commands
```sh
python3 explore.py 8        # §4 first row: all rod vectors, fibres, non-monotone failures (≈5 s)
python3 sides.py 7          # §1 side conditions, zero-slot failures, the Toeplitz example
g++ -O2 -std=c++17 -o chain chain.cpp && ./chain exh 12 1    # §4, §5.1 (≈1 min at 12)
g++ -O2 -o anneal anneal.cpp && ./anneal 30 200 3           # §4 random (≈15 s)
python3 front.py 8; python3 localmin.py 7                    # §5.2, §5.4
python3 transfer.py 9; python3 transfer2.py 8; python3 upstep.py 9   # §5.5 and what survives
python3 canon.py 8          # §5.6
```
