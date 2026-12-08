<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee verdict on dmove3/PROOF.txt: Theorems A and B are exactly right and their arguments are complete. I found no gap in Lemmas 0-3, 5, 6, 7 or Corollaries E, F. I found two small wording gaps (below) and nothing that changes a statement. I did not run, read or reuse check.py or explore.py.

**How I checked.** My scripts are in /home/user/graceful/src/attack2/explore/referee_dmove3_B/. They are ref.py, ref2.py and ref3.py (run `python3 ref.py 25 300`, then `python3 ref2.py`, then `python3 ref3.py`), and all passed.

- **Definition of D.** `is_D` takes the placement before and after and searches for g1 <= g2 directly from the definition in legmove/PROOF_IC2.txt (lines 5-6). It requires four things:
  - every old label z moves to z+[z>=g1]+[z>=g2];
  - all old edges survive under that map;
  - exactly two new edges remain, one at X=g1 and one at Y=g2+1;
  - each new edge joins its new point to an old vertex.
- **Theorem B for every a in 0..25, b in 1..25 (650 spiders), plus 300 random pairs with a, b up to 150.** The scripts built T_b from the formulas, then peeled back with the stated tips X=ceil(b/2), Y=C+ceil(b/2). After each peel they checked all of these:
  - the tips are leaves with the claimed crosswise neighbours;
  - Y-X=C;
  - the closed-up result equals the formula T_{b-1} exactly;
  - it is graceful;
  - the step is a D move under `is_D`. This was run on every step for a, b <= 25, and not on the random larger cases.

  They then checked that T_0 is exactly Z(a+1), peeled its two ends down to a seed, and checked the shape, the move count, and the seed. The shape is S(a,b,b+1), or a path for a=0. The move count is floor(a/2) plus b. The seed is the edge 0-1 for n even and a path for n odd, and it is 2-0-1 exactly when a is 3 mod 4. For that case I also checked that the complemented chain is a chain of D moves.
- **Theorem A for 300 random graceful trees with 2 to 12 edges (up to 6 vertices past the first),** built by random forward D moves, with b = 1..7. The v at label t is arbitrary and the shape is not a path. All pass.
- **Lemma 5 for 3 <= m < 200.** Peeling both ends of Z(m) gives comp Z(m-2). The D-move property is checked for m <= 60.
- **Lemma 7 for a, b in 1..25.** Both parities pass, and L(a,b,b) for b even and L(a,b,b+2) for b odd are not graceful in the range tested, as claimed. The D-move property is checked for a+b <= 14.
- **Corollary E for x in 1..60.** T_0 has leaves 0 and 1 on x+2, and peeling them gives exactly comp Z(x). The layers were peeled for b in {1,2,3,4,7}. The 4-leg shape check is weak: it only confirms one degree-4 vertex for b=3.
- **Corollary F for s in 0..119.** The star chain descends to a seed, and the layers peel for b in {1,2,5}.

**Statements.**
- **Theorem A (adding legs b, b+1 at the top label).** Stated exactly as written. The hypothesis is the placement "T raised by 1 plus leaf 0 on v", not just the tree. No gap.
- **Theorem B (S(a,b,b+1) by D moves alone).** Stated exactly as written.
  - The chain length is b + floor(a/2).
  - The end labelling is L(a,b,b+1), or its complement exactly when a is 3 mod 4.
  - "Built from 0-2-1" for odd n is true only after complementing the whole chain (Lemma 6), as §8 says. Since 2-0-1 is also an allowed seed, nothing is lost.
  - For a=0 the "legs b and b+1 edges" wording matches the vertex counts used in §2. The path has n=2b+2 vertices, and v=C=b+1.

**Lemmas, checked by hand and by script.**
- **Lemma 0.** The inverse map is correct, including the edge case Y=X+1, where g2=g1.
- **Lemma 1.** The floor/ceil counts and all three length ranges check out.
- **Lemma 2.** All four parity cases check out, including the small ones.
  - b=1: X=B_0=1 hangs on v=C=Y-1, and Y=Cc_1=m hangs on 0=X-1.
  - b=2: X=Cc_2=1 hangs on Cc_1=m, which equals Y+1. Y=B_1=C+1 hangs on B_0=2=X+1.
- **Lemma 3.** The shifts of 0, 1 and 2 are right, and b=1 leaves B empty and Cc=(0), as it should.
- **Lemma 5.** The re-indexing checks out. The step rests on Z_m being the middle label.
- **Seed parity.** a=1 gives Z(2)=0-2-1 with zero moves. a=3 gives Z(4), which peels to 2-0-1. a is 3 mod 4 exactly when p=(a-1)/2 is odd.
- **Lemma 6.** Correct.

**Corrections, both wording only.**
1. Lemma 7(i) with b=1 lands on L(a-1,0,1)=Z(a), which is T_0 for a-1. Theorem B requires b>=1, so "Theorem B (with a-1>=0) finishes" does not literally cover it. Section 3 does cover it, because Z(a) is built from a seed. I checked that the peel gives exactly Z(a) for a=1..39. Suggested text: "for b=1 the peel lands on Z(a), built by §3."
2. Lemma 7 and Corollary E use Theorem B or §3, whose chain may end at the complement of the target. Lemma 6 closes this, but the text should say so once, since the chain may then run through comp L(a-1,.,.). I verified the complement chains for a = 3 mod 4.

**Not checked.** I did not check §7d's search claims (the leftover spiders and the four-leg search results), the a, b up to 50 and n up to 1,002 runs, the claim that L is the Huang-Kotzig-Rosa labelling, or any literature or novelty claim.

**Status.** Both of my own independent checks agree with the author's: I find the argument complete. With one referee pass in hand, it needs a second independent referee before the repo's rule allows "Proved". Until then it stays Observation, and the corrections above are cosmetic. Nothing was committed.
