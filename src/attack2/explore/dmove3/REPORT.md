<!-- Helper hand-back, saved verbatim by the coordinator. -->

I wrote the argument: S(a, b, b+1) is built by D moves alone, from the edge 0-1 or the path 0-2-1, for all a ≥ 0 and b ≥ 1. It is complete as far as I know, with no known gap, but it has not been refereed. Until two referees pass it the status word is **Observation**. Every formula and every chain is replayed from the definition of D for all a, b ≤ 50 (2,500 spiders, 0 failures), for a = 0 with b < 80, and for single spiders up to n = 1,002. The full write-up is `/home/user/graceful/src/attack2/explore/dmove3/PROOF.txt`. Nothing is committed and no file outside `dmove3/` was changed.

**Statement.**
- **Theorem B:** S(a, b, b+1) is built by b + ⌊a/2⌋ D moves. The chain ends at L(a, b, b+1). When a ≡ 3 (mod 4) the path tail peels down to 2-0-1 instead of 0-2-1, so I complement the whole chain and it ends at the complement of L.
- **Theorem A (the general tool):** take any gracefully labelled tree T on labels 0..t, and let v be the vertex labelled t (the top). Add two legs of b and b+1 vertices at v with the block-zigzag formulas. The result T_b is built by D moves whenever T_0 is. T_0 is T with every label raised by 1, plus a new leaf 0 hung on v.
- Theorem B is Theorem A with T = the path labelled a, 0, a−1, 1, … (the complement of Rosa's zigzag Z(a)). Then T_0 is Z(a+1).

**How the argument goes.**
- **Lemma 0:** deleting two non-adjacent leaves, closing up the labels, and still being graceful is exactly a D move read backwards (gaps g1 = X, g2 = Y − 1).
- **Lemma 1 (graceful):** the labels fall in three blocks: low [0, b], then T's block [b+1, C] with v = C on top, then high [C+1, C+b]. T keeps its lengths 1..t, leg B takes t+1..t+b, and leg C takes t+b+1..m.
- **Lemma 2 (the tips):** the two tips are X = ⌈b/2⌉ and Y = C + ⌈b/2⌉, exactly C apart. Each hangs on the neighbour of the other (Y ± 1 and X ± 1), so their edges have lengths C − 1 and C + 1.
- **Lemma 3 (one step backwards):** deleting the tips and closing up gives exactly T_{b−1}, leg by leg, never mirrored. Leg C's low labels and T's labels stay below or between the tips as needed, so each label shifts by 0, 1 or 2 in a fixed pattern, split by the parity of b.
- **Lemma 5 (path tail):** Z(m) with both ends deleted is the complement of Z(m−2).
- **Lemma 6:** D commutes with complementing all labels; this handles the 2-0-1 seed.
- **Worked example:** S(2,2,3) is drawn on the rail in PROOF.txt §5. A larger chain, S(3,4,5), is in `example_3_4.out`.

**Further results, same status:**
- **S(a, b, b) for b odd, and S(a, b, b+2) for b even, for every a ≥ 1 (Lemma 7).** The three-block formula is graceful for these too. The REPORT found that peeling legs B and C together leaves the family. Deleting the tips of legs A and B (when c = b) or of A and C (when c = b+2) instead lands exactly on L(a−1, ·, ·+1). After that Theorem B finishes. Checked for a, b ≤ 60.
- **S(1, x, b, b+1), four legs, for all x and b:** take T = Z(x+1). Then T_0 minus its leaves 0 and 1 is the complement of Z(x). This includes S(1,2,3,4).
- **S(1,…,1, b, b+1), any number of legs of length 1:** take T = a star with its centre on the top label.

**Where it stops (rough, as you asked):**
- **No nesting.** The centre of T_b sits in the middle of the labels, not on top, so Theorem A cannot be applied twice. Each construction adds one leg pair (b, b+1).
- **Three legs.** A spider is covered only if some two legs (x, y), x ≤ y, have y = x+1, or y = x with x odd, or y = x+2 with x even. Uncovered ones start with S(2,2,2) at n = 7. At n = 10 they are S(1,3,5), S(1,4,4) and S(2,2,5); at n = 15, 6 of the 16 three-leg spiders. The uncovered share grows with n. These small ones are D-buildable (all trees n ≤ 17 are), just not by this family.
- **Four legs S(x, y, b, b+1).** Theorem A reduces this to finding a D-buildable T_0. I have a rule only for x = 1. A search found explicit, checked chains for x ≤ 2 with y ≤ 8 (and x = 2, y = 10), and for most x ≤ 7 with y ≤ 8. The cost grows fast, and x = 2, y = 14 did not finish in 300 s.
- **Four consecutive legs S(k, k+1, k+2, k+3).** Found for k ≤ 7; the search slows about 5× per step beyond that. These are search limits, not counterexamples. Only k = 1 has a written rule.

**What a referee should attack:**
1. Lemma 0: that it matches D exactly as defined in `PROOF_IC2.txt` / `dexh.cpp`.
2. The parity split in Lemmas 2–3, including the small cases b = 1 (leg B's tip hangs on the centre) and b = 2.
3. The ⌊b/2⌋ / ⌈b/2⌉ label count in Lemma 1.
4. The re-indexing in Lemma 5, and the a ≡ 3 (mod 4) seed rule.
5. Lemma 7: that leg A's tip lies between the climbing and falling halves of its zigzag, and the case a = 1.
6. That Theorem B and the corollaries supply exactly the labelled T_0 that Theorem A needs, not just the right tree.

**Attribution and literature.** The D move and the "peel B and C together" rule come from `dmove/REPORT.md`; the zigzag is Rosa's. Spiders with at most four legs are known to be graceful (Huang–Kotzig–Rosa 1982), but I did not check whether L is their labelling. Theorem A is the classical trick of slotting a graceful tree into the middle gap of a path labelling. I did no literature search for D-move builds, so I make no novelty claim.

One correction to the earlier REPORT: its note that c = b and c = b+2 "do not peel this way" is true only for peeling legs B and C together; Lemma 7 shows another peel order works.

Files are in /home/user/graceful/src/attack2/explore/dmove3:
- PROOF.txt
- EXPECTED.txt (my guesses written before running, marked RIGHT/WRONG; X5 was wrong and became Lemma 7)
- check.py → check.out
- draw.py → example_3_4.out
- explore.py → variants.out, zfour.out, star_explore.out, four_consec.out, consec_big.out

A background run of the k = 8 consecutive-legs search may still be appending to consec_big.out; it ends at its 900 s timeout.
