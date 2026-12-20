# The Robin Hood Lemma: swings, drops and where local surgery dies (worker run, 20 Dec 2026)

**Result.** No proof of the Robin Hood Lemma. Five things are now settled.

1. Every single rod exchange that moves one unit of degree is a **swing**: an edge {i, w} turns about its far end w
   and becomes {j, w}. This is **Proved** (§1).
2. A **drop identity** holds: in any shift-closed graph, deg(v) − deg(v+1) equals the number of diagonals whose top
   edge touches v, minus one if (0, v+1) is an edge. This is **Proved** (§2). It gives the first unconditional Robin
   Hood case: an adjacent transfer i → i+1 with c_i − c_{i+1} ≥ M/2 always works, from *every* realisation of c, by
   one swing. Also **Proved** (§2).
3. The lemma as stated cannot be proved by bounded local surgery, even when it is restricted to majorisation covers
   and the realisation of c is chosen freely. The smallest wall is at M = 9: c = (2,2,2,2,1,1,1,1,0), moving one unit
   from vertex 3 to vertex 8. Every realisation of c is at L1 distance ≥ 8 from the only realisation of b (§3).
   **Fails**. So a proof must choose the *chain*, not just the realisation.
4. The surviving form is non-circular. **Swing Conjecture S**: every sorted graphical b is reached from a threshold
   graph by single swings, each moving a unit of degree from an earlier vertex to a later one and keeping the
   sequence sorted. S implies Conjecture G. Status: **Observation** for all M ≤ 10. Every one of the 16,016 sorted
   graphical b at M = 10 is reached, and so are 387,294 of its 387,360 realisations (§4). The M = 10 count is also a
   new exhaustive confirmation of G at M = 10 by a third method.
5. Nine further routes are killed here, each with its smallest counterexample (§5). They include every
   "fixed canonical realisation" rule with up to three swings, and every connectivity statement for the realisation
   set under bounded moves.

The exact remaining gap is in §6. Setting and notation: [`GRAPHICAL.md`](GRAPHICAL.md). Vertices 0..M−1. Diagonal d
holds the edges (0,d), …, (t_d−1, t_d−1+d). Its **top edge** is (t_d−1, t_d−1+d), present when t_d ≥ 1. Its
**next edge** is (t_d, t_d+d), present when t_d + d ≤ M−1. §1 and §2 (swings, drop identity, big-gap corollary, circulants) were refereed on 20 Dec 2026 by graph_A and graph_B; see [`tools/meet/PROOFS.md`](../../tools/meet/PROOFS.md), G4a–G4d. The rest has not been refereed. *(corrected after referee report, 20 Dec 2026)*

## 1. Swings: the complete list of one-exchange Robin Hood moves (Proved)

A rod exchange raises t_d by 1 and lowers t_e by 1, with d ≠ e. That adds the next edge (t_d, t_d+d) of diagonal d
and removes the top edge (t_e−1, t_e−1+e) of diagonal e. The degree change is +1 at the two ends of the added edge
and −1 at the two ends of the removed edge. For this to equal −e_i + e_j (i < j), one added end must cancel one
removed end. Name the shared vertex w; the other added end is j and the other removed end is i. Four coincidences
are possible:

| coincidence | shared vertex | picture | conditions |
|---|---|---|---|
| left = left | w < i < j | (w,i) → (w,j) | t_{i−w} = w+1, t_{j−w} = w |
| removed right = added left | i < w < j | (i,w) → (w,j) | t_{w−i} = i+1, t_{j−w} = w |
| right = right | i < j < w | (i,w) → (j,w) | t_{w−i} = i+1, t_{w−j} = j |
| removed left = added right | — | would need j < i | impossible |

Two more possibilities are ruled out. First, a single rod change alters the degree sum by ±2. Second, d = e is a
no-op. So the list is complete.

**Swing (i → j about w).** Remove {i, w}, which must be the top edge of its diagonal |i−w|. Add {j, w}, which must
be the next edge of its diagonal |j−w|. Here w ∉ {i, j} and |i−w| ≠ |j−w|.

**Corollary (Proved).** No exchange of two rods keeps every degree fixed. If both cancellations happened, then
either d = e, or the added and removed edges would coincide. This covers unit exchanges; for a change
t_d += s, t_e −= s with s ≥ 2 use generating polynomials: the added block contributes
z^x(1 + z^d)(1 + z + … + z^{s−1}) to the degree polynomial and the removed block z^y(1 + z^e)(1 + z + … + z^{s−1}).
Equality cancels to z^x(1 + z^d) = z^y(1 + z^e), so x = y and d = e. Changes of unequal size on two rods alter the
degree sum. *(corrected after referee report, 20 Dec 2026)* So any degree-preserving move changes at least three
rods (L1 ≥ 4). The simplest such move is two swings p → q and q → p.

`rh.cpp` uses exactly this test. Over covers at M = 9, the usable pivots lie only left of i in 4,234 transfers, only right of j in 4,234, and only
between i and j in 152. The two outer pivots are mirror images under the complement-reverse
symmetry of [`GRAPHICAL.md`](GRAPHICAL.md) §2c.

## 2. The drop identity, and a first unconditional case (Proved)

For a vertex v, let r(v) be the number of diagonals whose top edge contains v, and a(v) the number whose next edge
contains v.

**Drop identity.** For 0 ≤ v ≤ M−2:

  deg(v) − deg(v+1) = r(v) − [(0, v+1) is an edge]  = a(v+1) − [(v, M−1) is not an edge].

*Proof.* Split N(v) into forward differences F(v) = {d : t_d > v} and backward differences
B(v) = {d ≤ v : t_d > v−d}.
* F(v+1) ⊆ F(v), and F(v) ∖ F(v+1) = {d : t_d = v+1}. These are exactly the diagonals whose top edge is
  (v, v+d).
* If d ≤ v and d ∈ B(v+1), then t_d > v+1−d > v−d, so d ∈ B(v). Hence B(v+1) ∖ B(v) ⊆ {v+1}, and it equals {v+1}
  exactly when t_{v+1} ≥ 1.
* B(v) ∖ B(v+1) = {d ≤ v : t_d = v−d+1}. These are the diagonals whose top edge is (v−d, v).

A diagonal's top edge cannot contain v twice, so the two removal sets count r(v) without overlap. This gives the
first form. The second form is the first applied to the complement-reverse graph (t_d ↦ M−d−t_d, v ↦ M−1−v;
[`GRAPHICAL.md`](GRAPHICAL.md) §2c). That map sends top edges to next edges, and the edge (0, ·) to the non-edge
(·, M−1). ∎

`drops.py 8` checks both forms on all 46,233 shift-closed graphs with M ≤ 8.

**Picture.** On the rail, each rod laid at [0, t_d) and at [d, d+t_d) has a right end. The coverage drops from gap v
to gap v+1 by the number of rod copies ending at v, and rises by one if a copy starts at v+1. Only the copy of rod
v+1 can start there. In a sorted realisation, then, every degree drop is paid for by rod ends.

**Adjacent Robin Hood for a big gap (Proved).** Let t realise a sorted c, and let g = c_i − c_{i+1} ≥ M/2. Then t has
a swing i → i+1, so b = c − e_i + e_{i+1} is realised.

*Proof.* By the identity, r(i) ≥ g and a(i+1) ≥ g. Let W_r be the set of far ends w of the top edges at i, and W_a
the set of far ends of the next edges at i+1. Different diagonals give different far ends, so |W_r| = r(i) and
|W_a| = a(i+1). The edge {i, i+1} lies on diagonal 1. It cannot be both the top edge and the next edge of that
diagonal, so removing i+1 from W_r and i from W_a costs at most one element in total. Both trimmed sets lie in the
M−2 vertices other than i and i+1, and their sizes add to at least 2g − 1 ≥ M − 1. So they share some w. Then
{i, w} is a top edge and {i+1, w} is a next edge, and their diagonals differ because |i−w| ≠ |i+1−w|. That is a
swing. ∎

The bound is sharp at M = 6, 8 and 9: g = M/2 − 1 fails at M = 8 (c = (4,4,1,1,1,1,1,1), i = 1), and g = 4 fails at
M = 9 from some realisation (c = (6,6,2,2,2,2,2,2,2), i = 1). At M = 7 no failure occurs for g ≥ 3. `rhgap 6..9`
finds no failure for g ≥ ⌈M/2⌉ at M ≤ 9. For small gaps the identity explains the hard
cases. On a run where b is constant, r(v) ≤ 1 and a(v+1) ≤ 1, so each vertex of the run has at most one movable
edge. The regular and near-regular sequences are frozen, and every failure in §5 sits on long constant runs.

**Regular sequences are realised (Proved; circulant folklore).** For 1 ≤ d < M/2, filling diagonals d and M−d
completely gives a 2-regular graph: vertex v gets [v ≥ d] + [v ≤ d−1] + [v ≤ M−1−d] + [v ≥ M−d] = 2. For even M,
diagonal M/2 filled to t = M/2 gives a perfect matching. Unions over distinct d realise every k-regular sequence
k^M with kM even and 0 ≤ k ≤ M−1 (the bound k ≤ M−1 is needed for ⌊k/2⌋ pairs, plus the matching when k is odd, to
fit on distinct diagonals below M/2; [`POLY.md`](POLY.md) Lemma R1 states it). *(corrected after referee report, 20 Dec 2026)* So the bottom of the majorisation order, like the top ([`GRAPHICAL.md`](GRAPHICAL.md) §2a), is
explicit.

## 3. The wall for local surgery (Fails)

**Single swing, covers only.** By Brylawski (1973), the covers of the dominance order are the unit transfers with
j = i+1 ("adjacent") or c_i = c_j + 2 ("run"). Majorisation chains can always be taken through covers. Even so, one
swing is not enough (`rh M`):

| M | adjacent covers | no realisation of c swings | run covers | none swings | non-covers | none swings |
|---|---|---|---|---|---|---|
| 5 | 10 | 0 | 12 | 1 | 6 | 2 |
| 6 | 56 | 2 | 60 | 6 | 64 | 14 |
| 7 | 258 | 6 | 264 | 20 | 472 | 76 |
| 8 | 1211 | 16 | 1128 | 54 | 2877 | 372 |
| 9 | 5376 | 38 | 4716 | 157 | 15951 | 1731 |

The smallest examples:
* Run cover: c = (3,3,2,1,1), 1 → 3, b = (3,2,2,2,1). The realisations of c are t = (2,1,2,0) and (2,2,0,1); those
  of b are (1,3,1,0) and (3,0,1,1). The nearest pair is at L1 distance 4, so two swings are needed.
* Adjacent cover: c = (3,3,1,1,1,1), 1 → 2.

**Swing walks.** Next, allow walks of swings through intermediate graphs whose degree is b + e_x − e_y, which need
not be sorted (`rhdefect M cap 1`). Over covers, the least walk length from the best realisation of c is at most 2
for every cover with M ≤ 8. At M = 9 two covers are left with no walk of length ≤ 6 from any realisation:
* c = (2,2,2,2,1,1,1,1,0), 3 → 8, b = (2,2,2,1,1,1,1,1,1);
* its complement-reverse c = (8,7,7,7,7,6,6,6,6), 0 → 5.

For the first, the realisations of c are t = (0,2,0,4,0,0,0,0) and (0,4,0,0,0,2,0,0). The only realisation of b is
(0,0,3,0,0,3,0,0). The L1 distances are 12 and 8. The step from c to b is a global re-laying of the rods: two
nested ladders of stride 2 and 6 become ladders of stride 3 and 6. **Fails** for every rule of the form "choose a
realisation of c tailored to (i, j), then do bounded surgery", restricted to covers, from M = 9 on. b itself is
realised, and is reached from a different up-neighbour by one swing (`rhup`).

So the Robin Hood Lemma in its stated form, for a *given* transfer, needs global moves. The reduction in
[`GRAPHICAL.md`](GRAPHICAL.md) §2b does not need every transfer, though: it needs one chain per b. The next section
keeps that freedom.

## 4. What survives: the swing closure of the threshold graphs

`rhreach M`: start from the realisations of the 2^{M−1} threshold sequences. Apply every single swing i → j
(i < j) whose result is still sorted, and close up.

| M | sorted graphical b | b reached | realisations | reached |
|---|---|---|---|---|
| 5 | 31 | 31 | 44 | 44 |
| 6 | 102 | 102 | 206 | 206 |
| 7 | 342 | 342 | 1,122 | 1,122 |
| 8 | 1,213 | 1,213 | 7,008 | 7,006 |
| 9 | 4,361 | 4,361 | 49,376 | 49,366 |
| 10 | 16,016 | 16,016 | 387,360 | 387,294 |

**Swing Conjecture S (Conjecture).** Every sorted graphical sequence is reached from a threshold graph by single
swings, each moving one unit of degree from an earlier vertex to a later one with the sequence kept sorted.
Evidence: exhaustive for M ≤ 10, as in the table. S ⇒ G at once, and every step of S is a one-swing Robin Hood
step. S is the Robin Hood Lemma with the chain chosen freely and the surgery fixed at one swing.

**The unreached realisations are the frozen ones, for M ≤ 9.** Call a realisation of a non-threshold b *frozen* if
it has no swing j → i (i < j) to a sorted sequence, that is, no upward step. For M ≤ 9 the unreached realisations
are exactly the frozen ones (2 at M = 8, 10 at M = 9), for example b = (3,3,3,3,2,2,1,1), t = (0,4,2,0,3,0,0).
At M = 10 there are 56 frozen and 66 unreached. The extra 10 only have upward swings into other unreached
realisations. Status of "unreached = frozen": **Observation** for M ≤ 9; **Fails** at M = 10.

**Covers alone are not enough for S.** If the closure uses only cover swings, it misses 12 of the 102 sequences at
M = 6, first 1^6 (`rhreach M 1`). In the existence form, which says some realisation of some cover up-neighbour
is within a few swings, one swing fails first at b = (3,2,2,2,1,0) with M = 6 (`ANY=1 rhup M 1 1`). Two swings
succeed for every non-threshold b with 5 ≤ M ≤ 9 (`ANY=1 rhup M 2 1`; 4,105 sequences at M = 9).

## 5. Killed here (each with its smallest counterexample)

These add to the six in [`GRAPHICAL.md`](GRAPHICAL.md) §5.

7. **One swing for every cover, best realisation of c chosen.** Fails at c = (3,3,2,1,1), 1 → 3 (§3).
8. **Bounded swing walks for every cover, best realisation chosen.** Fails at M = 9: c = (2,2,2,2,1,1,1,1,0), 3 → 8.
   No walk of length ≤ 6 exists, and the least L1 distance is 8 (§3).
9. **Realisation-free upward step**: some up-neighbour c of b is such that *every* realisation of c reaches b by a
   swing walk (cap 8). Fails at b = 1^6. Its only up-neighbour is c = (2,1,1,1,1,0), with realisations
   (0,1,2,0,0), one swing from the matching (0,0,3,0,0), and (0,2,0,1,0), from which no walk reaches it.
   2^6, 3^6 and 4^6 fail the same way. 1,020 of 1,085 sequences survive at M = 8 (`rhup M 8`).
10. **Fixed canonical realisation, up to three swings.** The rule picks canon(c), and canon(c) must reach some
   realisation of b within K swings for some up-neighbour c. This is the non-circular form (§4). Eleven rules
   tried (`rhcanon M K`): lexmin, lexmax, revlexmin, revlexmax, min/max Σ d·t_d, min/max Σ t_d², min/max number
   of non-empty rods, and closest to Toeplitz (min Σ min(t_d, M−d−t_d)).
   * With K = 2: all die by M = 7, ten of them at M = 6, the first failures being regular sequences such as 1^6
     and 2^6. "Closest to Toeplitz" lasts to M = 7, failing at (4,4,4,4,4,4,0).
   * With K = 3 at M = 8: none survives (6 to 21 failures each).
11. **Connected realisation sets under bounded moves.** Fibres split into several components under L1 ≤ 4, ≤ 6 and
   ≤ 8 moves, and under unbounded swing walks through one-defect states. The smallest case is b = 2^5, the pentagon
   t = (4,0,0,1) and the pentagram t = (0,3,2,0), at L1 distance 10. These two are the same circulant up to
   multiplication by 2 mod 5. At M = 8: 801, 402 and 143 of 1,043 multi-realisation fibres are disconnected under
   L1 ≤ 4, 6, 8, and 166 under walks (`rhconn M`). Any strengthening of the form "the realisations of c form one
   class under small moves" is dead.
12. **Covers-only swing closure.** Misses 1^6 at M = 6 (§4).
13. **Covers-only upward step with one swing** (existence form). Fails at b = (3,2,2,2,1,0) (§4).
14. **Adjacent transfers with gap ≥ 3 always swing.** Fails at M = 8: c = (4,4,1,1,1,1,1,1), 1 → 2, from some
   realisation. The proved threshold is g ≥ M/2 (§2), sharp at M = 8 and 9.
15. **Unreached realisations = frozen realisations.** Fails at M = 10 (§4).

## 6. The exact gap

What a proof of G now needs, in the smallest form found:

> For every sorted graphical b that is not threshold, *construct* an up-neighbour c and a realisation of c from
> which one swing (Conjecture S) — or two swings through a one-defect state (§4, covers suffice for M ≤ 9) — lands
> on b.

The construction has to depend on b's run structure, not on a fixed ordering of realisations (§5.10). The drop
identity (§2) says where swings can come from: a long constant run of b allows at most one movable edge per vertex
of the run. So the open case is exactly a transfer into or out of a long run. Two leads:

* **Explicit runs.** The two ends of the order are explicit: threshold graphs at the top, circulants for regular
  sequences at the bottom (§2). Conjecture S's chains might be steered so that each run of b is produced by a
  circulant-like block, built once, rather than reached by transfers into the run. The M = 9 wall in §3 is exactly
  such a block (ladders of strides 3 and 6).
* **Big gaps are free.** The big-gap lemma (§2) removes every adjacent transfer with c_i − c_{i+1} ≥ M/2. A
  weighted form is the natural next target: count top edges at i against next edges at j over a whole interval,
  using the drop identity summed from i to j−1.

Literature: the drop identity and the swing classification are elementary. No search was run for them specifically;
treat them as working lemmas, not as claims of novelty. Majorisation covers: **Classical**, T. Brylawski, *The lattice of integer
partitions*, Discrete Math. 6 (1973) 201–219.

## Files and commands
```sh
g++ -O2 -std=c++17 -o rh rh.cpp && ./rh 9                  # §1 pivots, §3 single-swing table (≈5 s at 9)
python3 drops.py 8                                         # §2 drop identity, all graphs M ≤ 8
g++ -O2 -std=c++17 -o rhgap rhgap.cpp && ./rhgap 9         # §2 big-gap lemma, sharpness
g++ -O2 -std=c++17 -o rhchain rhchain.cpp && ./rhchain 8   # token chains i -> p -> ... -> j
g++ -O2 -std=c++17 -o rhdefect rhdefect.cpp && ./rhdefect 8 10 1; HARD=1 ./rhdefect 9 6 1   # §3 walls
g++ -O2 -std=c++17 -o rhup rhup.cpp && ./rhup 8 8; ANY=1 ./rhup 9 2 1                       # §5.9, §4
g++ -O2 -std=c++17 -o rhcanon rhcanon.cpp && ./rhcanon 8 2; ./rhcanon 8 3                   # §5.10
g++ -O2 -std=c++17 -o rhconn rhconn.cpp && ./rhconn 8      # §5.11
g++ -O2 -std=c++17 -o rhreach rhreach.cpp && ./rhreach 10; ./rhreach 9 1                    # §4 (≈1 min at 10)
```
