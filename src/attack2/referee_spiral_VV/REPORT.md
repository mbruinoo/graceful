<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report (VV): src/attack2/explore/spiderOffset/REPORT.md, items 1–4

**Results**
- **Item 1:** no gap found. (44,2,1), (59,2,1), (89,2,1) and (99,2,2) have no valid deal. (43,2,1) has deals and (45,2,1) has exactly one.
- **Item 2, Spiral Lemma:** no gap found. The proof is complete, though terse. There is one cosmetic edge case (N = 0).
- **Item 3, Theorems A and B:** no gap found. I wrote out complete proofs for all eight families. My program checked every L ≤ 3000, and the coverage arithmetic is correct.
- **Item 4, Pumping Lemma:** the statement is true and the proof idea is right, but as written it is not a complete lemma. It needs a precise definition of the next gap set and the argument that the Lo/Hi split is kept. Both are short, and I give them below. With them added it can be recorded as a lemma.

All my scripts are in `src/attack2/referee_spiral_VV/`. They contain no repo code, and there are no binaries or `__pycache__`.

## (1) Non-existence claims: no gap found

**Two independent programs, both written from the §13 definition.**

**`dealsearch.cpp`** searches in deal order.
- **Method.** For each number d = m, m−1, …, 1, it branches over every leg that still needs numbers and both directions.
- **Pruning.** A branch is rejected only if the new label is outside [0, m] or has already been used. Both conditions are required by the definition, and neither can be undone later on that branch.
- **Completeness.** Every valid deal is therefore a root-to-leaf path of the search. Conversely, every leaf is a valid deal, because m+1 distinct labels in 0..m are all of them.
- **Symmetry.** An untouched leg may be started only if no earlier untouched leg has the same length. This identifies deals that differ by swapping equal legs, and does not affect existence.

**`complement21.py` and `complement22.cpp`** use a different method: fix the short-leg labels, then search the long leg.
- **Short legs.** Fix the leaf a and the 2-leg 0→b→c with |c−b| < b; for (L,2,2), a second 2-leg 0→b2→c2 with b < b2.
- **Long leg.** All m lengths are distinct and lie in 1..m, so the long leg's lengths are forced: they are {1..m} minus the short-leg lengths. Decreasing outward forces their order, so only the signs are searched, by DFS with the same two rejection rules.
- Every deal found is re-checked by a separate verifier against the definition.

**Results.** The two methods agree everywhere.

| spider | deal-order search | complement search |
|---|---|---|
| (43,2,1) | 6 deals | 6 |
| **(44,2,1)** | **0** (13,492 nodes) | **0** |
| (45,2,1) | 1 | 1 |
| (58,2,1), (60,2,1) | 4, 3 | – |
| **(59,2,1)** | **0** | **0** |
| **(89,2,1)** | **0** | **0** |
| (98,2,2), (100,2,2) | 5, 3 | 5, 3 |
| **(99,2,2)** | **0** | **0** |

**Full scan for L ≤ 490 with `dealsearch`.**
- (L,2,1) fails exactly for L = 44, 59, 89, 125, 149, 185, 194, 215, 224, 275, 284, 314, 320, 350, 359, 374, 395, 419, 440, 455.
- (L,2,2) fails exactly for L = 99, 159, 324.

Both lists are identical to `results/fail_L_2_*.txt`.

**Deals that exist, each checked against the definition.** In each, the long leg is the zigzag of the remaining labels.
- **(43,2,1), m = 46:**
  - from the search: leaf 11, 2-leg 0→25→29, long leg 46 1 45 2 … 36 12 35 … 24 22 23;
  - family A: leaf 45, 2-leg 0→46→30;
  - family D: leaf 27, 2-leg 0→46→36.
- **(45,2,1), m = 48:** the unique deal is leaf 48 and 2-leg 0→47→31 (family B), with long leg 46 1 45 2 … 32 15 30 16 … 22 23.

**A hand reason at L = 44: none apparent.** For each of the 70,863 admissible (leaf, 2-leg) label triples I recorded how far the forced-length long leg gets.
- The depths are spread from 0 to 43.
- 20 triples reach step 43 of 44 and fail only at the last edge, for example a=47, b=23, c=24 and a=46, b=47, c=23.
- So the obstruction is not local. Any short case analysis on where the leaf and the 2-leg sit would have to rule out near-complete spirals, which suggests the reason is arithmetic, in line with the report's own mod-15 explanation. I found no invariant (parity or sums) that explains it.
- At this point the non-existence is "the computer checked it", by two methods whose completeness is easy to argue.

## (2) Spiral Lemma: no gap found

**The proof, line by line.**
- Write the path as a_0 = 0, b_1, a_1, b_2, …. Lo, taken in increasing order, is a_0 < a_1 < …. Hi, in decreasing order, is b_1 > b_2 > ….
- The lengths b_1 − a_0 > b_1 − a_1 > b_2 − a_1 > … decrease strictly.
- Between b_j − a_{j−1} and b_j − a_j lie exactly the integers b_j − t with a_{j−1} < t < a_j.
  - Each such t is a hole, because Lo is an initial segment of X.
  - For such a hole, j = #{Lo < h}, and f(h) = b_j is the j-th largest element of Hi. This matches the definition.
- Between b_j − a_j and b_{j+1} − a_j lie the integers t − a_j for holes t in (b_{j+1}, b_j).
  - For such a hole, #{Hi > h} = j and f(h) = x_j = a_j. This matches the definition, and x_j ∈ Lo because j < |Hi| ≤ |Lo|.
- Above b_1 = max X lie h − 0 for the holes above everything.
- Below the last length, min Hi − max Lo = 1, there is nothing.
- These ranges partition {1..m}, and every hole lands in exactly one of them. A hole cannot be both low and high because max Lo < min Hi, and under the hypothesis every hole is one or the other.
- So the shadows are distinct and the conclusion holds.

**Edge cases.**
- **Hole above everything, including h = m:** j = 0, f = x_0 = 0, shadow h. Correct.
- **N even or odd:** the path ends at max Lo or at min Hi respectively. In both cases the last length is min Hi − max Lo, and the proof covers both.
- **Adjacent holes:** they face the same label and their shadows differ by 1. This occurs in family G2, where holes 2p+1 and 2p+2 both face 3p+2.
- **Low holes:** j ≥ 1 always holds, because 0 ∈ Lo.
- **Only cosmetic gap:** for N = 0 (X = {0}), Hi is empty and "min Hi" is undefined. The natural convention is that every hole is above everything with f = 0, and the lemma then holds trivially.

**Is the hypothesis exactly what is needed?** It is exactly what makes f total: core holes satisfy neither "h < max Lo" nor "h > min Hi". It is not needed for the identity itself.
- If there are g core holes, the last length is g + 1 and the missing small values are exactly {1..g}.
- So defining f(h) = max Lo for core holes, with shadow h − max Lo (or equally f(h) = min Hi), gives the same conclusion with no hypothesis.
- The no-core assumption is therefore a convenience of the corollary, not a limit of the lemma.

**Test (`spiral_test.py`).** It covers every X ⊆ {0..m} with 0 ∈ X, for all m ≤ 18 (524,287 sets, of which 262,162 satisfy the hypothesis).
- The lemma held on all of them, with 0 failures.
- The generalised form for core holes also held on all the others.
- The case m ≤ 14 asked for is included: 32,767 sets.

The corollary's word "alternates" is harmless. A leg that alternates up and down with decreasing lengths, starting at 0, is necessarily the zigzag of its label set: it spirals inward.

## (3) Theorems A and B: no gap found

**General argument.**
- Let U be the set of non-zero T-labels and X = {0..m} \ U. The long leg is the zigzag of X and has |X| − 1 = L edges.
- If there is no core hole and the shadows of U equal the T-edge lengths, the Spiral Lemma makes all m lengths distinct and equal to 1..m, so the deal is valid.
- In each family below the T-legs also decrease outward.
- Write |Lo| = ⌈|X|/2⌉.

**Family A:** m = 3q+1, q ≥ 2, holes {m, m−1, 2q}.
- X = [0, 2q−1] ∪ [2q+1, 3q−1] and |Lo| ≤ 2q−1, so Lo and min Hi both lie in the first block and there is no core hole.
- Hole 2q is high. Its j is q−1, it faces q−1, and its shadow is q+1.
- Holes m and m−1 face 0, with shadows m and m−1.
- The T-lengths are m and q+1 (the 2-leg) and m−1 (the leaf). Correct.

**Family B:** m = 3q, q ≥ 2, holes {m, m−1, 2q−1}.
- X = [0, 2q−2] ∪ [2q, 3q−2], and |Lo| ≤ 2q−2 for q ≥ 2 (both parities).
- Hole 2q−1 is high with j = q−1 and faces q−1, shadow q.
- The T-lengths are m−1 and q (the 2-leg) and m (the leaf). Correct.

**Family C:** m = 5p+4, p ≥ 1, holes {p+1, 2p+2, m}.
- X = [0, p] ∪ [p+2, 2p+1] ∪ [2p+3, 5p+3].
- For p ≥ 2, |Lo| ≥ 2p+2, so max Lo and min Hi lie in the top block (no core hole) and both lower holes are low. For p = 1, X = {0,1,3,5,6,7,8} with Lo = {0,1,3,5} and Hi = {6,7,8}; checked directly.
- Hole p+1 has j = p+1 and faces 5p+3 − p = 4p+3, shadow 3p+2.
- Hole 2p+2 has j = 2p+1 and faces 3p+3, shadow p+1. This uses |Hi| = ⌊(5p+2)/2⌋ ≥ 2p+1.
- Hole m has shadow m.
- The T-lengths are m and 3p+2 (the 2-leg) and p+1 (the leaf). Correct.

**Family D:** m = 5p+6, p ≥ 0, holes {3p+3, 4p+4, m}.
- X = [0, 3p+2] ∪ [3p+4, 4p+3] ∪ [4p+5, 5p+5], and |Lo| ≤ 3p+2, so there is no core hole.
- Hole 4p+4 has j = p+1 and faces p+1, shadow 3p+3.
- Hole 3p+3 has j = 2p+1 and faces 2p+1, shadow p+2.
- The T-lengths are m and p+2 (the 2-leg) and 3p+3 (the leaf). Correct.

**Family E:** m = 5p+5, p ≥ 1, holes {m, 3p+2, 4p+3}.
- X = [0, 3p+1] ∪ [3p+3, 4p+2] ∪ [4p+4, 5p+4], and |Lo| ≤ 3p+1 for p ≥ 1.
- Hole 4p+3 has j = p+1 and faces p+1, shadow 3p+2.
- Hole 3p+2 has j = 2p+1 and faces 2p+1, shadow p+1.
- The T-lengths are 3p+2 and p+1 (the 2-leg) and m (the leaf). Correct.

**Family F:** m = 3q, q ≥ 3, holes {3q, 3q−1, 2q−2, 2q}.
- X = [0, 2q−3] ∪ {2q−1} ∪ [2q+1, 3q−2], and |Lo| ≤ 2q−3 for q ≥ 3.
- Hole 2q has j = q−2 and faces q−2, shadow q+2.
- Hole 2q−2 has j = q−1 and faces q−1, shadow q−1.
- The legs have lengths (3q, q+2) and (3q−1, q−1). Correct.

**Family G1:** m = 5p+1, p ≥ 2, holes {m, m−1, 4p, 2p−1}.
- X = [0, 2p−2] ∪ [2p, 4p−1] ∪ [4p+1, 5p−1]. Since 2p ≤ |Lo| ≤ 4p−2, max Lo and min Hi lie in the middle block.
- Hole 2p−1 is low with j = 2p−1. The (2p−1)-th largest element of Hi is 3p, so the shadow is p+1.
- Hole 4p is high with j = p−1 and faces p−1, shadow 3p+1.
- The legs have lengths (m, p+1) and (5p, 3p+1). Correct.

**Family G2:** m = 5p+2, p ≥ 2, holes {m, p+1, 2p+1, 2p+2}.
- X = [0, p] ∪ [p+2, 2p] ∪ [2p+3, 5p+1], and |Lo| ≥ 2p+1, so the meeting point is in the top block.
- Hole p+1 has j = p+1 and faces 4p+1, shadow 3p.
- Hole 2p+1 has j = 2p and faces 3p+2, shadow p+1.
- Hole 2p+2 has j = 2p and faces 3p+2, shadow p.
- The legs have lengths (m, 3p) and (p+1, p). Correct.

**Coverage arithmetic.**
- A and B cover L ≡ 1 and 0 (mod 3). Among L ≡ 2 (mod 3), that is L ≡ 2, 5, 8, 11, 14 (mod 15), the residues mod 5 are 2, 0, 3, 1, 4.
- E, D and C cover the residues 2, 3 and 1 mod 5, so exactly 5 and 14 (mod 15) are left. Correct.
- The smallest cases of each class satisfy the lower bounds: 3 (B), 4 (A), 6 (C), 8 (D), 17 (E).

**Program check (`families_check.py`, every L ≤ 3000).**
- Every family gives a valid deal for every L in its class at or above the stated bound, with 0 failures.
- Several families also work below their bounds (A and C at L = 1, E at L = 2, and so on), so the bounds are conservative.
- Theorem A coverage of [3, 3000] minus the classes 5 and 14 (mod 15): nothing is uncovered.
- Theorem B claims no coverage. F, G1 and G2 leave L ≡ 0, 1, 4, 6, 9, 10 (mod 15) uncovered, and the failures 99, 159 and 324 are all ≡ 9 (mod 15).

## (4) Pumping Lemma: statement true, proof incomplete as written

**Gaps in precision.**
1. **c([u,v)) for u > v.** It must mean the gaps g with min(u,v) ≤ g < max(u,v). The same applies to [h, f(h)) for high holes, where f(h) < h.
2. **The hole whose shadow is |u−v|.** This is well defined only because the shadows are distinct. That follows from the Spiral Lemma, but the lemma should say so.
3. **The iteration's gap set G′ is not defined.** "The gaps beside the new labels" is ambiguous, since each new label ν has a gap on each side.
   - Precise version: G′ = {φ(g) + s : g ∈ G, g ≠ g*}, with s = 0 or 1 fixed, where φ(x) = x + #{g ∈ G : g < x}. If the meeting gap g* = max Lo is in G, add the new meeting gap.
   - Either choice of s works, because no counted interval has a new label as an endpoint. Counted intervals end at holes, T-labels or facing labels, all of which are old labels.

**Missing proof step: the Lo/Hi split.** Step 1 ("(B) keeps facing pairs together") silently uses the claim that the split moves correctly. That needs an argument:
- New labels in gaps below g* are below max Lo, so they join Lo. Those in gaps above g* are above min Hi, so they join Hi.
- If g* ∉ G, the balance condition in (B) keeps |Lo′| = ⌈(N′+1)/2⌉.
- If g* ∈ G, the label ν inserted at g* goes to Lo when N+1 is even and to Hi when N+1 is odd. Either way, max Lo′ and min Hi′ stay adjacent, so there is still no core hole.
- In every case the meeting-gap insertion lies inside every shadow interval of a low/high pair. It is never counted on either side of (B), because "below h" for a low hole lies below g*, and "at or above f(h)" lies above it.
- Only with this in place is f′(φh) = φ(f(h)) justified, and step 2 then follows as written.

**Test (`pump_test.py`).**
- Setup:
  - spiders S(L,T) for T ∈ {(1), (2), (1,1), (2,1), (2,2), (3,1), (2,1,1), (3,2)} and L ≤ 12;
  - every no-core zigzag deal of these spiders (347 configurations);
  - every gap set G with |G| ≤ 4 satisfying (B), (C), (D) (3,308 certificates).
- Results:
  - one insertion step always gives a valid deal;
  - with my precise G′, four iterations succeed for both s = 0 and s = 1, with hypotheses and validity re-checked at each step from scratch, and 0 failures.

**"Families A–E, F, G1, G2 are instances of this lemma."** Checked for the first two members of each family:
- certificates exist in every case except D from L = 3 to 8 (p = 0, a degenerate start), which has none;
- D from 8 to 13 does have one.

This claim is not load-bearing, because the families have direct proofs.

**Recommendation.** With fixes 1–3 and the split argument above written in, the statement is precise and the proof complete, so it can be recorded as a lemma. As currently written it should be recorded as a method or sketch.

## Files
All in `/home/user/graceful/src/attack2/referee_spiral_VV/`:
- `dealsearch.cpp` — the deal-order exhaustive search: `dealsearch [-a] 44 2 1`
- `complement21.py` — the complement search for (L,2,1)
- `complement22.cpp` — the complement search for (L,2,2)
- `spiral_test.py` — exhaustive test of the Spiral Lemma: `python3 spiral_test.py 14`
- `families_check.py` — Theorems A and B checked to 3000: `python3 families_check.py 3000`
- `pump_test.py` — test of the Pumping Lemma: `python3 pump_test.py 12 4 4`
