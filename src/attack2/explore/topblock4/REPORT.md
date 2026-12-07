<!-- Helper hand-back, saved verbatim by the coordinator. -->

TOP BLOCKS AT A FIXED OFFSET m: A RECURSION IN k THAT KEEPS m FIXED (topblock4)

RESULT FIRST
1. **m = 1: a top block exists for every k ≥ 3.** Status: **Proved.** The construction is an explicit recursion. Its base is 18 stored blocks that CP-SAT found, and each of those is checked from the definition. Every k in 3..2000 was also rebuilt by the rule and passed two independent checkers.
2. **m = 2: a top block exists for every k ≥ 5.** Status: **Proved.** This uses the second rule (even.py, built on the offset-0 caps of src/rules/len2) plus 30 stored blocks. Every k in 5..2000 passed the checks.
   - **m = 3 is not finished.** The base-block search for the general rule was still running when I stopped. Nothing is proved or checked for m = 3, and nothing beyond m = 2.
3. **The general mechanism.** For a fixed m there is one recursion T → 3T + s + e (s ∈ {1, 4, 7}) on blocks that carry a split of fixed "excess" e. It needs only three explicit split families, at every offset T: the ladder, cap_5 laid out contiguously, and one new family H_8 found here (Proved, argument below). This reduces "every k for offset m" to finitely many base blocks for each m. The m = 1 and m = 2 results are instances of it.

DEFINITIONS
- Split. T is a split of a block if every leg equation a + b = c (sum leg v + x = u, difference leg u + x = v) has [a>T] + [b>T] = [c>T].
- Excess. With top label m+2k, the excess of a split T is e = (m+2k) − 2T. So T+e labels lie above T, and e ≡ m (mod 2).
- Class E_e(m): the blocks at offset m that have a split T of excess e.

PROVED LEMMAS (full arguments)

L1. Residue lemma (Proved). If T is a split, the number of labels above T is three times the number of high outer labels. Hence T ≡ −e (mod 3).
- Every equation is low+low=low or low+high=high, with exactly one high summand and a high result.
- A sum leg with a high inner u has exactly one high outer role (o or x).
- A difference leg with a high outer o has a high inner u, because x < u forces u high.
- Counting high outer roles gives 2h_O = h_I^sum + h_O^diff and h_I^diff = h_O^diff.
- So h_I = 2h_O, and the count above T is h_I + h_O = 3h_O.
- Consequences: the classes found by search are exactly the forced residues, and two splits of one block differ by a multiple of 3.

L2. Merge lemma (Proved). Let B be a block at offset m with split T and t_B = top − T labels above T. Let H be a block at offset T with j legs and split S.
- Construction: shift the labels of B above T by S − T, and shift the labels of H above S by t_B.
- The result is a block at offset m with k_B + j legs.
- It has the split S + t_B, with excess 2(j − S) − e.
- Proof: every equation of B and of H is low+low=low or low+high=high, so it gains the same amount on both sides. A difference leg has u high and x low, so x < u survives. The two label sets tile [m+1, top].
- Special case: hole insertion (topblock2 C1) is the case where S is the top of H.

L3. Gap-independent families (Proved). Each H_c below is a block at offset T with j = 2T+c legs and split S = 2T+c−1, so it changes the excess e to 2 − e and gives T' = 3T + s + e with s = c − 1.
- H_2 is the ladder (topblock2 B2).
- H_5 is cap_5 of src/rules/len2 with its high part moved down to sit next to its low part. That cap's equations already split between its low and high parts, which is why it can be moved.
- H_8 is new. Write X_v = T+v.
  - Backbone: Y_i = 2T+9+i is joined to X_{i+2} and X_{i+7}, for i = 1..T−1.
  - One difference edge: (2T+3) − (T+1) = T+2.
  - One low edge: (T+1) + (T+6) = 2T+7.
  - Eight end edges: (T+3)+(2T+8), (2T+8)+(T+4), (T+5)+(2T+9), (2T+9)+(T+7), (2T+2)+(3T+9), (3T+9)+(2T+4), (2T+5)+(3T+10), (3T+10)+(2T+6).
- Proof for H_8, T ≥ 7, by hand:
  - The low outers are X_v for v ∈ [1, T+6] \ {2}; the high outers are 2T+8, 2T+9 and [2T+10, 3T+10]. Every vertex has degree 2.
  - The backbone sums are {3T+13, …, 5T+9} and {3T+18, …, 5T+14}, both in steps of 2.
  - Together with the end sums 3T+11, 3T+12, 3T+14, 3T+16, 5T+11, 5T+13, 5T+15, 5T+16 they fill [3T+11, 5T+16] exactly.
  - The inners are T+2, 2T+7 and that interval, so labels and numbers both tile [T+1, 5T+16].
  - Orient each cycle, with the single difference edge oriented 2T+3 → T+1. Then the difference leg has x* = T+1 < i* = T+2.
  - Every equation is low/low/low or low+high=high, so 2T+7 is a split.
  - T ≤ 6 is machine-checked.
- All three families were checked for T = 1..300 by check, is_split and the topblock2 replay checker. H_8 was also checked for T ≤ 1000.

L4. Class recursion (Proved). From E_e(T) and H_{s+1}(T) the merge gives E_{2−e}(3T + s + e).
- If T' ≡ −(2−e) (mod 3), exactly one s ∈ {1, 4, 7} makes (T' − s − e)/3 an integer in the class of e. The images cover residues s − 2e (mod 9).
- Classes used:
  - m odd: e = 1 (it maps to itself) and the pair −1 ↔ 3.
  - m even: the pairs 0 ↔ 2 and −2 ↔ 4.
- Each k lies in exactly one used class: T = k + (m − e)/2 ≡ −e (mod 3), with e ∈ {1, −1, 3} for m odd and e ∈ {0, 2, −2} for m even.
- By strong induction: if every class T in [L_e, 3·L_partner + 12] has a block, then every larger class T does. So every k beyond a finite bound is covered, and the smaller k are stored blocks.

L5. Constant caps (Proved; answers the "add c legs at the top" question).
- Setup: shift by δ at a split T and add new labels with no re-pairing of old legs.
- Then for T > 2c every new equation is new-low + new-low = new-top. Every new top label is an inner, every new low label is an outer, and all legs are sum legs.
- Counting gives c = 1 − 2e. So e = 0 gives +1 (the loop) and e = −1 gives +3 (the 3-cycle T+1 → T+2 → T+3, inners 2T+3, 2T+5, 2T+4).
- **e = 1 has no constant cap.** Steps that add a bounded number of legs therefore need re-pairing, which is why the recursion here multiplies T by 3.
- The +1 and +3 caps destroy the split (shown for the 3-cycle; I did not check the loop case).

THEOREMS
- m = 1 (Proved).
  - Bases: E_1 at T = 8, 11, 14, 17, 20, 23. E_3 at T = 3, 6, …, 27. E_{−1} at T = 10. Direct blocks for k = 3, 5, 6.
  - Rule: L4 with H_2, H_5, H_8.
  - Checked: k = 3..2000, unified.py.
- m = 2 (Proved).
  - Class C_2(n): split n, excess 0, base n = 15..45. The class is closed under the offset-0 caps c = 3, 6, 9. Terminal steps: the loop for n ≡ 1 (mod 3) and the caps c = 2, 5, 8 for n ≡ 2.
  - Direct blocks for 19 small k. The offset-0 caps work here because the class has excess 0, the same gap as at offset 0.
  - Checked: k = 5..2000, even.py.
  - The general rule's base search for m = 2 was about half done when stopped. Its partial bases are in the json, but the unified rule for m = 2 is not complete.
- Observation: the class starts L_e grow roughly like 6m. For m = 1: L_1 = 8, L_{−1} = 10, L_3 = 3. For m = 2: C_2 starts at n = 15. For m = 4 the excess-0 class starts at n = 27, with no blocks for n = 12..24.

NECESSARY CONDITIONS / ZIGZAG
- No new condition for general blocks. L1 is a new necessary condition on splits only.
- The zigzag question is open from my side: my run (zigzag.py) was killed before it produced output. The only known fact remains topblock2's necessity proof of 3 | k(2m+2k+1).

SURVEY (Observation, CP-SAT, T = 2..7, j = 2T+c)
- Splits S = 2T+s exist exactly at these (c, s): (2,1), (4,2), (5,4), (6,3) (and (6,6) at T = 3), (7,5), (8,4), (8,7), (9,6), (9,9).
- c = 1 and c = 3 have no split.
- (9,9) at T = 5 and T = 7 timed out (shown with "?" in survey_2_7.txt).

DEAD ENDS
- The offset-0 caps 3, 6, 8, 9 are not gap-independent (they use cross edges). With the gap moved off n by e ≠ 0 they fail for all n ≤ 59 checked; only cap_2 and cap_5 move.
- Local "+3 surgery" (cap_2 → split at S+3, maximising the kept legs of the shifted block): the minimum number of changed legs was 5 at T = 6 and 6 at T = 9. T = 12 did not finish. No local pattern was visible.
- A ladder-frame family search for (4,2) found nothing in about 20 minutes of search. It is not needed.
- The topblock2 ladder cap is a special case of L2.

FILES (src/attack2/explore/topblock4/)
- core.py: definition checker and splits.
- solve4.py: CP-SAT with splits.
- unified.py: the general rule. `families 300` and `check K m` run the checks.
- findbase_unified.py, bases_unified.json, families.json (H_8).
- even.py, findbase_even.py, bases_even.json: the m-even rule; m = 2 is complete.
- caps.py: offset-0 caps with a moved gap.
- famsearch.py, famdrive.py, fam87.py, fam87.txt: the family search.
- survey.py, survey_2_7.txt: the split survey.
- exp_split.py, look.py, plus3.py, coverage.py, zigzag.py.
- Logs: bu1.log, bu2.log, base_even_2.log.

README.md, CLAUDE.md, INTUITION.md, LOG.md and topblock2 were not edited.
