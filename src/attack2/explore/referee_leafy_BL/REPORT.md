<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BL: leafy/REPORT.md, statements marked "Proved, awaiting referees"

VERDICT
- Lemma IC (i, ii, iii): NO GAP FOUND in the mathematics. Two proof steps are missing and are listed below.
- ST: ONE WORDING FIX. It needs the hypothesis "v is not the receiver of the new leaf". As written it is false in that case.
- GP: NO GAP FOUND. It needs "g' is not the split gap g", and it should say what the new r becomes.
- Twin lemma: ONE WORDING FIX. It needs m >= 2, because there is a counterexample at m = 1.
- Item 4 (receivers): NO GAP FOUND.
- Theorem G: NO GAP FOUND. The report's proof is a one-liner, so I wrote out the hand-off between the two ends below.
- Checks: zero failures on every placement of every tree with n <= 10 vertices (28,571 placements). That covers all 21,116 (placement, leaf) pairs at n <= 9, and the pair count at n <= 10 is 132,526.

HAND PROOFS AND FIXES

Lemma IC
- Proof that the crossing set is {r..m}. Insert at gap g. The new lengths are N ∪ (C+1) ∪ {r}, where C is the crossing set and N the rest.
  - If c is in C and c+1 is not in C, then c+1 is in N and also in C+1, a collision. So C is upward closed, C = {r'..m}, and the missing value is r' = r.
  - If C is empty, r = m+1.
  - This is a direct count. LR is not needed, but the report's route through LR is also fine.
- MISSING STEP 1: a receiver always exists. The catalogue says "at most two" per gap but never shows "at least one".
  - Proof: for r >= 2, the bracket of length r-1 is not in C. So it lies wholly left of g (which forces r <= g) or wholly right of g (which forces r <= m+1-g). Hence g-r >= 0 or g+r-1 <= m.
  - For r = 1, C = {1..m} is nonempty, so g is interior and g-1 >= 0. For r = m+1, only g = 0 and g = m+1 occur, and both have a receiver.
  - Tested: 0 usable gaps without a receiver.
- (i), r = m+1, labels 0 and m: correct. Gap 0 hangs on old label m (g+r-1 = m). Gap m+1 hangs on label 0 (g-r = 0). Interior gaps cannot have C empty because the tree is connected.
- (ii): correct. Gap g = k+1 with r = 1 gives receivers g-1 and g, the two ends of bracket 1. Tested against the definition of alpha ("some k has every edge a <= k < b") for all placements.
- (iii), 2^(m-1): correct.
  - "Every gap usable" is equivalent to "L in C implies L+1 in C" at every gap.
  - Bracket (a,b) crosses gaps a+1..b, so this says the intervals are nested: a_{L+1} <= a_L and b_L <= b_{L+1}.
  - Each bracket L < m has exactly 2 positions inside the interval of L+1, so there are 2^(m-1) chains. The chain is connected with m edges, so it is a tree on labels 0..m.
  - "Every leaf removable" holds: a leaf has one bracket, the longer ones contain it strictly, and the shorter ones sit inside its bracket's interval, so they cannot pass strictly over its end.
- STEPS 7-8 are too compressed to count as a proof, and the stated invariant ("all non-leaves on a path ending with edge 0-m, last path vertex a leaf") is unclear. A hand proof that works:
  - Take the chain I_m ⊃ I_{m-1} ⊃ ... and order the edges by length. Consecutive edges share an endpoint, so the line graph has a Hamiltonian path.
  - For a tree, that happens exactly when it is a caterpillar (a dominating trail is a path).
  - Conversely, a caterpillar comes from a chain by the alternating scheme: attach a spine vertex's leaves at one end, make the last one the next spine vertex, and switch ends.
  - Computed: the chain trees equal the set of caterpillar shapes for n = 2..10, with counts 1, 1, 2, 3, 6, 10, 20, 36 for n = 2..9, as I read the n = 2..9 lines of the output.
- A nested chain "built from one bracket by end insertions alone": I regenerated the chains from the single edge using only gaps 0 and m+1, and they equal the chain set for every m.
- Worked-example table: reproduced exactly (gap 0, r 4, on 3; gap 1, r 3, on 3; gap 2, r 1, on 1 or 2; gap 3, r 2, on 1; gap 4, r 4, on 0).

ST
- The proof steps 1 and 2 are correct and complete for v other than the receiver. The new bracket cannot make an old bracket pass over v differently.
- FIX: add "v is not the vertex the new leaf hangs on".
  - If v is the receiver it stops being a leaf, but the criterion "(new passes over v) == (r < s)" can still say "stays removable".
  - For example, v = label 1 in the star 0-1, 0-2, 0-3, with the new leaf hung on 1 at gap 1: the new bracket does not pass over v, r = s = 1, and both truth values are false.
  - This happens in 1,690 of the cases at n <= 9, and it is a real mismatch. Counts for n <= 10 are in the checks below.
- The END-insertion consequence ("keeps every removable leaf not at label 0 or m") is correct. It is slightly conservative: the leaf at label m survives gap m+1. Fine as stated.

GP
- Needs "g' is not the gap g that was split" and "g' is not the same gap".
- Case s = r never fails, because s joins or not, giving {r..m+1} or {r+1..m+1}. The report's "iff neither" is correct, but the new r should be stated. New r' = r+1 if s <= r and the new bracket does not cross g'. Otherwise r' = r. Tested.
- The two halves of the split gap are always usable, with r' = s+1 and r' = s. That is why the twin works. Tested, 0 failures.
- "Same receiving vertex" for end insertions: correct as an inclusion. The new receiver set may also contain the new end vertex. An equality version of my test failed for this reason, e.g. P = (0,0), gap 3, gap 2 gains label 3, so say "the old receivers remain receivers".

Twin lemma
- Proof reconstructed.
  - Let ℓ be at x with u at x+r (the other side is symmetric). The crossing set at gap x+1 is (over-set of ℓ) ∪ {r} = {r..m}.
  - The new bracket (x+1, x+r+1) strictly contains the same old vertices as the bracket (x, x+r).
  - So, by ST, every other removable leaf v keeps the same truth value.
  - ℓ itself stays removable because the new bracket does not pass over it, and the twin is removable by IC.
  - The gap is interior, 1..m, so label 0 stays the same vertex and the top label shifts by at most one.
- FIX: add m >= 2.
  - At m = 1, with ℓ = 0 and u = 1, the other removable leaf u becomes the centre of a 3-path and is no longer a leaf.
  - For m >= 2, u is not a leaf.
  - Tested: 35,918 cases at n <= 10, 0 failures. The only exceptions are the two m = 1 pairs.

Receivers (item 4)
- Follows from IC(i) and the twin lemma (with m >= 2).
- The table of smallest non-receivers is confirmed.
  - The smallest sizes are n = 4, 5, 6, 6.
  - All four listed placements are graceful, buildable, and the named vertex cannot receive.
  - Their removable-leaf sets match the report.
- The classes are not defined precisely in the report. I took the non-leaf classes to be:
  - NB: not at label 0 or m, adjacent to label 0 or m, no removable-leaf neighbour.
  - I: all other non-guaranteed internal vertices.
- My exhaustive search finds a different NB witness at n = 6: edges 1-2, 3-5, 1-4, 1-5, 0-5, vertex 1. Both are valid.

Theorem G
- Hand proof.
  - Twins use interior gaps and are inverse removals, so z stays at label 0.
  - Repeated twins at W(P) vertices stay legal, because every earlier removable leaf stays removable by the twin lemma.
  - The caterpillar then goes in by end insertions that alternate between the two ends:
    - z is at 0. Insert leaves of z at gap m+1 (they hang on label 0 = z). The last such insertion is v1, which sits at the top.
    - v1's leaves go in at gap 0 (they hang on the top = v1). The last such insertion is v2, which sits at label 0.
    - Continue alternating.
- The report's step "grow the caterpillar by end insertions as in 1(iii)" omits this alternation. Add it.
- I also implemented the construction literally, tracking vertices by id. I tested it on all buildable seeds with 2 <= m <= 7, up to 2 extra leaves at W vertices, and 12 caterpillar shapes (leaf counts up to 2, spine up to 3 vertices).
  - Result: 17,126 constructions, 0 failures. Every step was graceful with the new leaf removable. The final tree is isomorphic to the described target, and 1,900 of the results are not caterpillars.
- "W(P) not on one path first happens at n = 9": confirmed. There are 0 placements at n <= 8 and 2 at n = 9, the first being the seed in the worked example.
- The worked example is confirmed.
  - W = {0, 1, 2}, with removable leaves 3, 6, 8.
  - The twin gaps 6 and 3 are forced and correct.
  - The five steps are graceful, each new leaf is removable, and none of the intermediate trees is a caterpillar.

CHECKS RUN

Files are in /home/user/graceful/src/attack2/explore/referee_leafy_BL/, written independently and without reusing the helper's code or anyone else's.

Commands:
- `python3 bl.py 9` writes run9.out (8 s).
- `python3 bl.py 10` writes run10.out (40 s).

Placements are enumerated by DFS over lengths. Insertion, removal and gracefulness are brute force. LR is tested against brute-force removal.

Counts:
- Placements per n for n = 2..10: 1, 2, 4, 12, 40, 164, 752, 4,020, 23,576.
- LR: 132,526 (placement, leaf) pairs at n <= 10, 0 mismatches. At n <= 9 there are 21,116 pairs, the same figure as in README §15.
- IC (all (g, h) by brute force against the catalogue, including the removal check): 28,571 placements, 0 failures. Also 0 on (i), (ii) and (iii).
- ST: 298,328 cases (v not the receiver), 0 failures. GP: 990,510 cases, 0 failures, including the new r. END-insertion checks: 0 failures.
- ST with v = receiver, at n <= 9: 1,690 mismatches, so the fix is needed. (This count is from the first n <= 9 run, run9.out. I did not re-read the n <= 10 figure.)
- Twin: 35,918 cases, 0 failures apart from the two m = 1 pairs listed above.
- Receivers: 28,571 placements, 0 failures.
- Buildable placements per n for n = 2..10: 1, 2, 4, 10, 26, 76, 224, 694, 2,148.
  - The recursive-removal definition gives the same sets.
  - 694 at n = 9 matches the report's 694.
  - Buildable trees per n: 1, 1, 2, 3, 6, 11, 23, 47. These equal all trees at those sizes.
- Theorem G: 17,126 constructions, 0 failures (details above).

No commit or push was done. No outside services were contacted.
