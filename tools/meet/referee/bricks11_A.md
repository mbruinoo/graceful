# Referee A on `src/cubic3/BRICKS11.md` (30 Dec 2026, Sonnet, first pass)

**Verdict: stands with small repairs.** No gap found in the arguments of §§3 to 6. Four statements need tightening.

## Repairs

1. **§3, "Without (a)".** "m = 0 is guaranteed by sizes alone only if nodes(S) ≥ 3.5·nodes(B) + 21" is wrong as "only if".
   It is a sufficient condition from a weak bound. A side of a deep stretch has at least 3n/7 nodes (spine pairs give
   at least 5/11, a left-over letter at least 3/7), not just 2n/7. With B also deep (β0 at most about 4/7 of B), about
   4/3·nodes(B) + 14 already guarantees it. "Short by a factor, not by a constant" still holds; the factor 3.5 does not.
2. **§4, "with three deep stretches the only trees left open".** Add: all three of at least 36 nodes (the X of the theorem).
3. **Headline.** "43.8 to 43.10 carry over" should say: not the "ends need no heavy stretch" addendum (§3 says so) and not
   the lopsided or stacked lopsided junctions of 43.10 (§5 says so).
4. **§5, table.** With the counts as listed (7.5·2^H pieces, 3·2^H junctions) the top node gives 2^H(24e+123) + 20, which
   exceeds 2^H(32e+120) at e = 1, H = 1 (314 against 304). The row is right only with the exact counts of
   `top_junction_B` §3 (7.5·2^H − 3 pieces, 3·2^H − 2 junctions), which give 2^H(24e+123) − 30. Print those. The first
   row's "+2" likewise needs the exact counts (crude ones give +20, still inside the bound).

## Checked and found right

* **Counts.** Letter sizes 4, 5, 6, 7 and own/other (2,2), (3,2), (3,3), (3,4). First letter's nodes of u's colour 2, 2, 3, 4;
  two first letters' nodes of the other colour at most 7. Cut bounds +28 and +16. The m = 1 room count σ0 ≥ β1 + 8, the
  rule G count σ0 ≥ β1 + 10, the places in cases I0, II1, II2, I1 and rule H, and the pieces left after U (at least 22).
* **Parity and boundaries (§5).** Error at most 3.5 per block below, also for a three-piece stretch (middle piece off by 7
  over two blocks). E at the top node with the sharper count. Rows one to three meet the printed μ.
* **Small blocks** (own exhaustive search): u+d, u+g have u on place 2 with δ = 0, on place 0 with δ = 1 or 2, never on
  place 1. u+i and u+j have no α-labelling. Two letters: u on place 3 for all 16; on place 4 for all but i d.
* **Mixing.** A junction sees a piece only through its end places; D (mixed stretch) and ENDS11 offer the same requests.

## Whole trees (own programs, `work_bricks11/`; the writer's programs were not read)

Every tree is tested from the definition of α-labelling (and as a graceful labelling), with the asked end depth.

| run | right | wrong |
|---|---|---|
| 43.8 deep, m exactly as §3 (to 1,041 nodes) | 192 | 0 |
| 43.8 deep, m = 1 also used when m = 0 was available | 207 | 0 |
| 43.8 with u on place 0 (rule G's form) | 145 | 0 |
| 43.8 lobster and deep mixed (to 880 nodes) | 127 | 0 |
| 43.9 three arms, all four cases, first letters all of d g i j (random) | 292 | 0 |
| 43.9 three arms, very unequal lengths (to 150 against 22) | about 150 | 0 |
| rule G with deep Z, m = 0 and m = 1 | 239 | 0 |
| rule H, u on place 4 and on 3 (i d) | 150 | 0 |
| rule F, lobster long arm X with deep Y and G, both orders | 227 | 0 |

Controls, all of which must fail: a on place δ instead of δ + β (30 of 30 fail); two places swapped (43.8, 43.9, G, H: all
fail); Y's place off by one in 43.9 (94 of 95 fail; the one that passes is a case the program left unchanged).

## Limits

* Piece labeller: my own local search plus Kotzig cuts and end blocks. Some large requests it did not solve (mostly lobster
  pieces in mixed trees); those trees were dropped, not counted as right. One such 49-node request was solved on retry.
* Rules G and H were not built over composite arms. 43.10 was checked by counting only; no whole tree.
* Statement D and ENDS11 were not rerun. The §8 lead was not examined.
