<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT, topblock4 (referee AA)

RESULT: No mathematical gap found. Theorem m = 1 (a top block for every k ≥ 3) and Theorem m = 2 (every k ≥ 5) both hold: the stored bases, H_2, H_5, H_8, L1, L2 and L4 together give them for all k, not only for the k that were checked. There are four problems with how the results are presented and labelled. (a) m = 2 is called **Proved**, but it rests on the len2 caps, which README §15 records only as "verified with a written argument". (b) The REPORT gives no explicit description of H_5 and no proof of it; I supply one below. (c) The closure condition written in L4 is not the one the m = 1 bases actually satisfy; the real closure argument is short and given below. (d) A few small miscounts and some loose wording.

My code is in /home/user/graceful/src/attack2/referee_topblock4_AA/: ref.py and small.py. It imports nothing from topblock2, topblock4 or src/rules/len2. The checker comes straight from the definition: labels and numbers {u, |u−v|} each tile m+1..m+2k, and 0 < |u−v| < u on every leg. A second check replays the deal one number at a time. Splits are computed from the leg equations. A mutation test confirmed the checker rejects corrupted blocks.

STORED DATA
- I checked all 69 stored blocks from the definition: bases_unified.json, bases_even.json and the direct blocks. All are valid.
- Each class block has the claimed split T and excess e = top − 2T.
- Miscount: the REPORT says m = 1 uses "18 stored blocks". There are 19: 6 for E_1, 9 for E_3, 1 for E_{−1}, and 3 direct (k = 3, 5, 6). The m = 2 count of 30 (11 C-blocks and 19 direct) is correct.

1. LEMMAS, LINE BY LINE

L1 (residue lemma): follows, every step.
- Sum legs with a high inner contribute exactly one high outer role.
- On a difference leg, x < u means a high x would force two high summands, so x is low and [u>T] = [v>T].
- Hence 2h_O = h_I, and the number of labels above T is 3h_O = T + e, so T ≡ −e (mod 3).
- My small exhaustive search agrees: every split T < top found has top − T ≡ 0 (mod 3).

L2 (merge lemma): follows.
- The combined label sets tile [m+1, top]: B low, H low, B high, H high.
- Each equation is low+low=low or low+high=high, so it gains the same amount on both sides. The new x is the shifted outer label, so numbers still match labels.
- On a difference leg x is low, so x < u survives.
- The split S + t_B holds: all of B now sits at or below it, and H's high part sits above it.
- Excess: 2(j − S) − e, checked algebraically and numerically (for example E_3(3) merged with H_8(3) gives split 19 and excess −1).

L4 (class recursion): the algebra follows; the stated closure condition does not fit the bases.
- These all follow: for a target T' in class 2−e, the three candidates (T' − s − e)/3, s ∈ {1, 4, 7}, are consecutive integers, so exactly one is in the right class.
- The images are the residues s − 2e (mod 9).
- Each k lies in exactly one class, because (m+e)/2 runs over three consecutive integers.
- For m even, class 4 is needed as an auxiliary partner of −2. It covers the same k as class −2. The REPORT lists the pair but the coverage sentence omits it. This is harmless, since m = 2 does not use this rule.
- The stated sufficient condition, "every class T in [L_e, 3·L_partner + 12] has a block", is not what the m = 1 bases satisfy as stored. E_1 is stored only up to 23 (the condition asks for 36), E_3 up to 27 (asks for 42), E_{−1} only at 10 (asks for 21). Read as "has a block, stored or derived", the condition is true, but the REPORT never shows it.

The correct closure for m = 1 is a short hand argument. Use strong induction on T, all three classes at once. A target T' beyond the stored bases takes its source T from three consecutive integers, keeping the one in the partner class:
- e = 1, T' ≥ 26: the source lies in [(T'−8)/3, (T'−2)/3], is ≡ 2 (mod 3) and is ≥ 6, so it is ≥ 8 = L_1.
- e = −1, T' ≥ 13: the source is ≡ 0 (mod 3) and ≥ 1, so it is ≥ 3 = L_3.
- e = 3, T' ≥ 30: the source is ≡ 1 (mod 3) and ≥ 8, so it is ≥ 10 = L_{−1}.

The source is always smaller than T'. So every class T ≥ L_e has a block (L_1 = 8, L_{−1} = 10, L_3 = 3). Translating to k:
- e = 1: T = k ≡ 2 (mod 3), so every such k ≥ 8.
- e = −1: T = k + 1, so every k ≡ 0 (mod 3) with k ≥ 9.
- e = 3: T = k − 1, so every k ≡ 1 (mod 3) with k ≥ 4.
- k = 3, 5, 6 are the direct blocks.

So every k ≥ 3 is covered, for all k. This argument should replace or supplement the bound in L4.

L5 (constant caps): the conclusion c = 1 − 2e is right, but one step is missing.
- The REPORT asserts that every new low label is an outer and every leg is a sum leg, without arguing it.
- The missing step: the new legs' x values are exactly the new outers, and every x is a gap label. A new difference leg would have its outer at the top, which is a contradiction. So all new legs are sum legs.
- Then δ = c, and the label sums give c = 1 − 2e. So e = 1 has no such cap.
- Overstated: "therefore steps that add a bounded number of legs need re-pairing" is stronger than shown. L5 only excludes one shift at one split plus fresh labels.
- The REPORT itself says the "destroys the split" remark was not checked for the loop.

2. L3 FAMILIES
- H_8: rebuilt from the REPORT text alone. Valid with the claimed split 2T+7 for every T = 1..1000.
- The hand proof for T ≥ 7 follows line by line. I re-derived:
  - the degree-2 count (the end vertices X_3..X_7 and X_{T+2}..X_{T+6} avoid the wrong backbone ranges once T ≥ 6);
  - the two parity classes of sums, which fill [3T+11, 5T+16];
  - the label tiling of [T+1, 5T+16];
  - the orientation of the difference leg (x* = T+1 < i* = T+2);
  - all equations being low/low/low or low+high=high, including 2T+7 = (T+1)+(T+6) and (T+2)+(T+1) = 2T+3.
- H_2: the ladder from topblock2 B2 is valid for T = 1..300.
- H_5: the REPORT gives no explicit H_5, only "cap_5 of src/rules/len2 moved down" plus a one-line reason. I rebuilt it from src/rules/len2/REPORT.txt; the c = 5 entry there is unambiguous. With n = T, low vertex n+v and high vertex 3n+5+j (j = 1..n+2):
  - backbone: j joined to v = j and v = j+3, for j = 2..n;
  - bottom: (1,2), (1,4);
  - top: j = n+1 joined to low label 2n+1; j = n+2 joined to 2n+2 and 2n+3;
  - small edge: {n+1, n+3}, sum 2n+4;
  - difference edge: 4n+6 → n+1, label 3n+5;
  - then shift the high part [3n+5, 6n+10] down by n.
- This H_5 is valid with split 2T+4 for every T = 1..300. Hand check for T ≥ 4: every low v = 1..n+3 has degree 2, and the sums are the odd offsets 4n+9..6n+9 and the even offsets 4n+8..6n+10, so together [4n+8, 6n+10]. The only low+low equations are the small edge and the difference edge, and both stay within the low part. So the move down is legitimate.
- The REPORT should include this explicit H_5 and its argument. As written it leans on the len2 argument, which README §15 records as "verified with a written argument", not **Proved**.

3. THEOREMS m = 1 AND m = 2
- m = 1: my own recursion builds every k = 3..3000, all valid under both checks, and each class block has its claimed split and excess. Index-only reachability misses no k up to 66,665. The induction is closed for all k by the argument in item 1. Machine-checked parts: the 19 finite bases (a finite certificate), and H_8 and H_5 for small T. Argued by hand: the families for large T, L2, and the closure.
- m = 2: I rebuilt the even rule from even.py's docstring and the caps from the len2 REPORT text. Note the REPORT's "loop for n ≡ 1, caps for n ≡ 2" uses n = k + 1, which the REPORT itself never says. Every k = 5..3000 is valid; index reachability is complete to 66,665.
  - Coverage for all k: the C-class covers every n ≡ 0 (mod 3) with n ≥ 15, since 3·15 + 3 = 48 follows 45. That gives k ≡ 2 (mod 3) for k ≥ 14 directly, k ≡ 0 (mod 3) for k ≥ 15 by the loop, k ≡ 1 (mod 3) for k ≥ 46 by caps 2, 5, 8, and the direct blocks cover the rest.
  - Merging an excess-0 block with an offset-0 cap is valid; I checked the gap arithmetic.
  - However, this depends on cap_c(n) for c = 2, 3, 5, 6, 8, 9 at all n ≥ 15. I checked these only for n = 15..399. Their general proof is the len2 argument, which uses n-free table checks done by machine (prove_cap) and which README §15 labels "verified with a written argument, not Proved".
  - So under the CLAUDE.md status words, m = 2 should not be **Proved** until that cap argument is promoted. The construction is correct as far as checked.

4. OVERSTATED OR INACCURATE
- m = 2 is labelled **Proved**, but it inherits the len2 caps' "verified with a written argument" status.
- m = 1 is labelled **Proved** while relying on H_5 without an argument in the report. My hand proof above fills this, and then m = 1 stands, pending the second referee CLAUDE.md requires.
- "18 stored blocks" should be 19.
- L4's closure bound "3·L_partner + 12" is not met by the stored bases; the induction closes by the different argument above.
- L5's "therefore needs re-pairing" goes beyond what was shown.
- "L_e grow roughly like 6m" rests on three values of m. L_3 = 3 does not fit that trend.
- My exhaustive search for m = 1 does confirm the stated L_e are true minima: for k ≤ 9, no E_1 block exists at T = 5 and no E_{−1} block at T = 4 or 7.

No repository files were edited. The only additions are ref.py and small.py in the referee folder. No __pycache__ and no binaries were left.
