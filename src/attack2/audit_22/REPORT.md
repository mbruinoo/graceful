<!-- Helper hand-back, saved verbatim by the coordinator. -->

AUDIT OF README §22 (from "Stems of length 4: every odd number of stems" to the end of Theorem 22.16 and its Open paragraph)

Result: every construction works as printed. I found no mathematical error and no formula I had to look up elsewhere. The wording has real problems: two false or stale statements, one status-word overreach, and several imprecisions, listed below. Files are in /home/user/graceful/src/attack2/audit_22/. I did not edit anything else or commit. The scripts are common.py (tree and growth checker), t228.py, even.py, run_even.py, ranges.py, certs_and_cases.py and skeleton_lemma.py.

## FINDINGS, most serious first

1. **Status word: "Small even J (Proved, given computer-found cores)" overreaches its cited support.**
   - It cites only "the coordinator's check" for certs_A4even.jsonl. No referee is named for it.
   - CLAUDE.md requires two independent referees for results from multi-agent runs.
   - Corollary 22.2 does cite three programs plus referee M, so it is fine. The a4even cores are the weak spot.
   - My own check now passes all 35 cores (finding 2). The line can honestly say "Proved, given the stored cores; checked independently in audit_22".
   - Proposed wording: "…pass the coordinator's check of the tree definition and an independent re-check (src/attack2/audit_22, M = 2, 3, 4)." Otherwise downgrade the line to **Observation** until a referee is named.

2. **Theorem 22.16 header: "the cases J ≤ 81 given stored cores".**
   - The proof uses stored cores only for even J ≤ 80, plus J = 3.
   - J = 81 is odd and comes from Theorem 22.8.
   - Fix the header to "the cases J ≤ 80 given stored cores".
   - The case split itself is complete (see "What passed").
   - The stored cores are really needed for only 18 values of J: 3, 4, 6, 8, 10, 12, 14, 18, 20, 22, 26, 30, 38, 42, 44, 46, 62, 68.
   - Corollary 22.2 alone covers 3, 4, 6, 8, 10, 12, 14, 18, 20, 22, 26. certs_A4even is the only source for 30, 38, 42, 44, 46, 62, 68.
   - J = 10 and 12 are in Corollary 22.2 only, not in certs_A4even.
   - The Theorems 22.13/14/15 already cover every even J ≥ 70, so the cutoff 80 is not tight. It is harmless.

3. **The final "Open" paragraph is wrong: "`M = 1` beyond `J ≤ 26`".**
   - Corollary 22.2 gives M = 1 only for J = 3..22, 24, 26. J = 23 and 25 are not covered (certs_A4.jsonl has no J = 23 or 25).
   - Proposed wording: "`M = 1` for `J = 23, 25` and every `J ≥ 27` (legs of length 5: no formula)".

4. **Theorem 22.13: "the same holds for `S(J+1,4,M)` without the centre at 0".**
   - Lemma 22.4 gives a placement *with a hub at 0*.
   - Proposed wording: "…for `S(J+1,4,M)` with a hub at 0 (Lemma 22.4)". Theorem 22.8 words this correctly.

5. **The "Result" sentence of the odd-J section is false for `J ≡ 3 (mod 4)`.** It says: "Its even-position leaves are a pairing from §20 doubled."
   - For J ≡ 1 (mod 4) this is Family 1 of Theorem 20.8, and it matches.
   - For J ≡ 3 the pairing is the new table R. It gives hub 2k+1 two leaves and hub 2k+2 none. §20's hooked Family 3 does the reverse (hub J bare, hub J+1 doubled) and has different blocks.
   - Proposed wording: "…a pairing from §20 doubled (J ≡ 1 mod 4) or the new pairing R (J ≡ 3 mod 4)".
   - In table R, row B mixes `3k+s+3` and `4k+2−s`. They are equal only because k = 2s+1. Say so, or use one form.

6. **Stale statements elsewhere in §22 that contradict 22.8–22.16.** These are outside the audited range but make the section inconsistent.
   - Line ~2112: "`A = 4` (`J = 3..22, 24, 26`) … There is no formula in `J` yet."
   - Line ~2211: "Open. Explicit cores for every `J` (`A = 3`, `A = 4`)".
   - Line ~2185: "`A = 4`: `J = 23, 25, 27..30`" are listed as timed out.
   - Corollary 22.7 lists A = 4 `K = 4..23, 25, 27`. With Theorem 22.16 and Lemma 22.4, every K ≥ 4 (hub at 0, M ≥ 2) is now covered.
   - Line ~2361: "The puzzle has a formula in three families of J". Theorems 22.14 and 22.15 add two more designs.

7. **Imprecise or incomplete text inside the audited part.**
   - Theorem 22.14: "*Why the chain works*" describes Table A only. Table B differs:
     - holes run `0 ≤ s ≤ S`, and each hole itself takes −12;
     - the first hole `m+9` refills `m+1`, which is not a chain hub (it has `d = 3`);
     - the Table A hole at `2t+9` takes −11.
   - For Table A, the holes with `s ≥ 1` also appear in the refill list (`2t+17+8(s−1)`). The text never says that they take −12. A reader must infer it. Without that reading the construction collides.
   - When `S = 0`, hub `2t+9` equals `last` and lies above `top`. It is not in the chain and takes −11. This is also left implicit.
   - 22.14, lower half: "These use the leaves `[1, k−1]`" omits the leaf `(7k−3)/2`, which is listed in the same sentence.
   - Skeleton Lemma (B): "the leaves of `P(k)` doubled are … `[1,J−3] ∪ {3J+1} ∪ [3J+5,4J−1]`". The map is `b ↦ 2b−1`, not doubling. Say "`2b−1`".
   - Table A's "−(4t−5)" and Table B's "−(k−8)" are the hub's own index, giving `j = 0`. That is correct but should be said once.
   - "13 of every 24" and "22 of every 24" are densities. The pattern has period 48 (lcm of 4, 12 and 16), not 24. I confirmed the densities exactly: 4992/9216 and 0.91667.

8. **Refereeing counts.**
   - Consistent: 474 = 3 × 158 (22.13: the 158 values of k ≤ 300 in the three classes, at M = 2, 3, 6).
   - Consistent: 282 = 3 × 94 (22.15: the 94 values of k < 420).
   - Consistent: the v ≥ 4 / v ≥ 7 remarks, and k = 30 solved by the first table.
   - Not reproducible: "264 trees (k < 260)" for 22.14. The printed classes give 87 values of k < 260, so 261 trees at three values of M. 264 would need an 88th k, perhaps k = 21 from Referee V's note. The text states neither the values of M nor the extra k.
   - Referee V's note "k = 21 follows the Table B formulas with an empty chain" is true only if the holes and `last` are dropped. Taken literally, Table B gives `S = −1` at k = 21. I confirmed that dropping them gives a valid core at J = 42.

9. **Minor, within the proofs.**
   - The skeleton Lemma says "for every k ≥ 4" and the proof says "`2J+7`, which needs `J ≥ 8`". For odd k this is vacuous, since k odd and k ≥ 4 means J ≥ 10.
   - P(5) and P(6) have no solution at all (exhaustive search), so J = 10 and 12 need Corollary 22.2.
   - For exhaustive solutions of P(4) (1), P(7) (56), P(8) (30) and 400 of P(9), skeleton plus solution passed. This supports the Lemma.

## Formulas I had to infer (a finding in itself)
- Theorem 22.8, J ≡ 1 (mod 4): the leaf attached to each hub in Theorem 20.8 Family 1 is given only through block tables ("hub goes up by one as the leaf goes down by one"). I derived leaf = f(hub) per block from the lengths. It reproduces the printed J = 5 data `3→2, 4→9, 5→1, 6→8, 7→10`.
- Table A and Table B hole semantics, as in finding 7.
- Everything else (the skeleton's r and w, the three families, Table R, Tables A and B) I implemented literally from the text and it worked first time. "X → c" means leaf = c − h, which is stated.

## WHAT PASSED
- **Method.** I built each tree from the README's Lemma 22.1 coordinates (top: label m−u; bottom: label = coordinate; dealt leaves at `c_4+δ+Jt`). Checked from definitions:
  - labels 0..m exactly once;
  - lengths 1..m exactly once;
  - tree shape: centre degree J, branches of 3 degree-2 vertices then a hub with M leaves;
  - every child edge shorter than its parent edge;
  - a literal longest-first growth order.
- **Theorem 22.8.** All odd J = 5..701 pass at M = 2 and 3. Both printed examples match exactly (the J = 5, M = 2 stems and leaves; Family 1 at s = 1). J = 3 from the printed formulas fails (a label collision), so "J ≥ 5" is tight.
- **Even J up to 700 (k ≤ 350), M = 2 and 3.** All 332 values of k claimed by 22.13, 22.14 or 22.15 pass, with zero failures.
- **Stated ranges.** Each smallest claimed value works and the one just below fails or is undefined:

| Class | Smallest claimed k | Just below |
|---|---|---|
| 22.13 Family I (`k ≡ 0 mod 4`) | 8 | passes even at k = 4 (J = 8). The printed "k ≥ 8" is conservative, which agrees with referee S's note. |
| 22.13 Family II (`k ≡ 2, 6 mod 12`) | 14 | k = 6 fails (hub multiset wrong). |
| 22.13 Family III (`k ≡ 1, 9 mod 16`) | 17 | k = 9 fails. |
| 22.14 Table A (`k ≡ 3 mod 4`) | 27, then ≥ 35 | S < 0 (undefined) at k = 7, 11, 15, 19, 23 and 31; so 27 and ≥ 35 are exactly right. |
| 22.14 Table B (`k ≡ 5, 13 mod 16`) | 29 and 37 | S < 0 at k = 5, 13, 21. |
| 22.15 (`k ≡ 6 mod 8`) | 38 | k = 30 passes (v = 4); k = 22, 14, 6 fail. The printed bound is conservative by one step. |
| 22.15 (`k ≡ 2 mod 8`) | 58 | k = 10, 18, 26, 34, 42, 50 all fail; 58 is exactly right. |

- **Density claims.** 13/24 for 22.13 and 22/24 for 22.13 plus 22.14 are exact. The class left is exactly `k ≡ 10 (mod 12)`. Every odd k ≥ 33 is covered. Every `k ≡ 10 (mod 12)` with k ≥ 46 is covered by 22.15, and 22 and 34 are not (so 46 is exactly right). The families have no overlap in the printed classes.
- **Example.** The k = 8 pairing printed under 22.13 equals Family I's output exactly.
- **Stored cores.**
  - certs_A4even.jsonl: 35 cores, J = 8, 14, 16, …, 80 (all even J from 14 to 80, plus 8), q = 2, no duplicate J. All pass at M = 2, 3, 4.
  - stems3/certs_A4.jsonl: J = 3..22, 24, 26, q = 1. All pass at M = 1..4, including M = 1.
  - certs_k10.jsonl (J = 92, 116, 140, 164, 188, 212, 260) also passes. This is extra.
- **Coverage of J = 3..81.**
  - Uncovered: none.
  - Odd J ≥ 5 are covered by Theorem 22.8 (and by Corollary 22.2 for J ≤ 21), and J = 3 by Corollary 22.2.
  - Even J are covered by Corollary 22.2 (4, 6, 10, 12, and the J ≤ 22, 24, 26 it also lists), by the stored cores (8, 14, 16..80), or by Theorems 22.13/14/15.
- **Theorem 22.16 case split.** I applied the printed cases to every J = 3..20000 and found no gap. For even J ≥ 82 the k = 42 and k = 50 exceptions are needed and correctly assigned to Theorem 22.13 (Family II).
