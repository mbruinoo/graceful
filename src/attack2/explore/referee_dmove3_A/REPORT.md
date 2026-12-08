<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no gap that affects Theorem A, Theorem B, Lemmas 0–7 or Corollaries E and F. My independent replay found 0 failures. There are three small corrections, all wording only; none changes a statement or a status. Nothing was committed.

**Statements as I checked them**
- **D move (PROOF_IC2.txt and dmove/dexh.cpp):** pick gaps g1 ≤ g2 in 0..m+1. Old label z goes to z + [z ≥ g1] + [z ≥ g2]. The new points are X = g1 and Y = g2+1. Each new point gets one leaf edge to an OLD vertex, and the edge lengths must be exactly 1..m+2. The seeds are 0-1, 0-2-1 and 2-0-1. (dexh only seeds with 0-2-1; Lemma 6 covers the difference.)
- **Theorem A:** let T be gracefully labelled on 0..t, and let v be the vertex labelled t. Set C = t+b+1 and m = t+2b+1. T_b is T raised by b+1, with two paths at v:
  - B_i = b − i/2 (i even) or C+1+(i−1)/2 (i odd), for i = 0..b−1;
  - Cc_i = i/2 (i even) or m−(i−1)/2 (i odd), for i = 0..b.

  If the exact placement T_0 is built from a seed, then T_b is built with b more D moves. If T_0's chain starts at 2-0-1, comp T_b is built from 0-2-1.
- **Theorem B:** for a ≥ 0 and b ≥ 1, take T = comp Z(a). Then T_b = L(a,b,b+1), which is the REPORT's block-zigzag formula; I re-derived it from the REPORT text. Its shape is S(a,b,b+1), or for a = 0 the path with 2b+1 edges.
  - The chain has b + ⌊a/2⌋ moves.
  - It starts at 0-1 when a is even and at 0-2-1 when a is odd.
  - It ends at comp L exactly when a ≡ 3 (mod 4).

**Verdict per statement**
- **Lemma 0: no gap.** g1 = X ≤ Y−1 = g2 ≤ m+1, and the two maps are inverse on the surviving labels. Non-adjacency is exactly what makes each new leaf hang on an old vertex. X = 0, Y = 1 (g1 = g2) is allowed. On 300 random graceful trees I checked all 476 non-adjacent leaf pairs whose peel stays graceful. An exhaustive search over every g1 ≤ g2 and every hanging found each one to be a D move.
- **Lemma 6: no gap.** I checked algebraically that closing up commutes with x → m−x.
- **Lemma 1: no gap.** The even indices give ⌈b/2⌉ labels on B and ⌊b/2⌋+1 on Cc; the odd indices give ⌊b/2⌋ on B and ⌈b/2⌉ on Cc. m − ⌈b/2⌉ + 1 = C + ⌊b/2⌋ + 1 holds. The leg lengths come to t+1..t+b, C, and t+b+2..m. b = 0 also works.
- **Lemmas 2 and 3: no gap, including b = 1 and b = 2.**
  - b = 1: the B tip hangs on v = Y−1.
  - b = 2: B_0 = 2 = X+1.
  - The surviving lows and highs lie on the claimed sides of X and Y in both parities, the T block lies between X and Y, and the shifts 0/1/2 give the T_{b−1} formulas.
  - The gaps ⌈k/2⌉ and t+k+⌈k/2⌉ are confirmed.
- **Lemma 5: no gap.** The ends are Z_0 = 0 and the middle label, and the re-indexing k = position − 1 gives comp Z(m−2). Seed parity: a even reaches 0-1 after a/2 peels. a odd reaches comp^p Z(2) with p = (a−1)/2, which is 2-0-1 exactly when a ≡ 3 (mod 4). a = 0 (Z(1) is the seed) and a = 1 (Z(2) is 0-2-1) take 0 peels.
- **Theorem B: no gap.** T_0 = Z(a+1) exactly, as a labelled placement and not just as a tree.
- **Lemma 7: no gap in the argument; one small citation gap.**
  - The A tip is C − ⌈a/2⌉, the middle of the zigzag in both parities of a.
  - a = 1 works: L(0,·,·) is the path case.
  - **Small gap:** for (i) with b = 1, the peel gives L(a−1, 0, 1). That has b' = 0, which is outside Theorem B's b ≥ 1. It equals Z(a), and Section 3 builds it, so the claim holds, but the text should cite Section 3 there and not only Theorem B.
  - I also confirmed that the formula is not graceful in the excluded parities (a, b ≤ 9).
- **Corollaries E and F: no gap.**
  - E: T_0 peeled at (0,1) is comp Z(x), and the gaps g1 = g2 = 0 are fine.
  - F: the stars peel down to 0-1 or 0-2-1. s = 0 and 1 are fine.
  - The T_0 each corollary supplies is exactly the placement Theorem A needs.

**Corrections to PROOF.txt**
1. In Lemma 7a(i), case b = 1, write "Section 3 (Z(a))" in place of "Theorem B".
2. In 7d, the line "n = 13 adds S(4,4,4), S(1,4,7)" is imprecise, and so is "n = 11: S(1,3,6), S(2,2,6)" followed by a jump to 13. My recount of the spiders left over:
   - n = 12: S(1,3,7), S(2,2,7)
   - n = 13: S(1,3,8), S(1,4,7), S(2,2,8), S(4,4,4)
   - n = 14: 5 left over
   - n = 15: 6 of 16, which matches the text; so do n = 7, 10 and 11.
3. Cosmetic: the lemmas are numbered 0, 1, 2, 3, 5, 6, 7 (there is no Lemma 4). The Theorem A remark about complementing 2-0-1 chains is only needed under dexh's 0-2-1-only seed convention.

**Independent check** (`ref.py`, which imports nothing from check.py or explore.py)
- It builds every labelling from the PROOF formulas and runs the chain backwards, deleting the stated pairs and closing up.
- At every step it checks that the placement is graceful and a tree.
- It checks every step is a genuine D move by rebuilding it forwards from the definition with g1 = X, g2 = Y−1, and the tips' neighbours pulled back. For a, b ≤ 8 it also searches all gap pairs and hangings exhaustively, without using Lemma 0.
- It checks the final spider shape, the move count, the seed and its parity, the complement rule, and the final labelling.

Coverage, 0 failures in each, about 10 s in total:
- Theorem B: all a ≤ 30, 1 ≤ b ≤ 30, plus (131,35), (124,90), (112,48), (79,99), (85,71), (106,42), (200,1), (1,200), (151,150) and (0,300).
- Lemma 5: 3 ≤ m ≤ 300, for both Z(m) and comp Z(m).
- Lemma 7: a, b ≤ 30, then the continuation chain to the seed.
- Corollary E: x, b ≤ 30.
- Corollary F: s ≤ 30, b ≤ 30.
- Theorem A layer: 400 random graceful trees with t ≤ 25 and b ≤ 20, the first 60 with the exhaustive D check.

Files are in /home/user/graceful/src/attack2/explore/referee_dmove3_A/:
- ref.py
- ref.out
- extra.py
- extra.out
