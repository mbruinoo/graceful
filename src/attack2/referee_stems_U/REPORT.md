<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee U report on src/attack2/explore/pk2/REPORT.md (P(k) tables, Tables A and B)

**Verdict: no gap found in the mathematics, for Table A (all four subclasses) or Table B (both subclasses).** Each block table solves P(k) for general k in the classes claimed, and the lower bounds are right. There is one wrong number in the summary text (the coverage fraction), two miscounts in "What was run", and a few places where the text asserts something it does not show. None of these affects correctness.

### Hand check for general k
P(k) for odd k is as defined in README §22. Upper hubs in mirrored coordinates are i ∈ [1, k−4] ∪ {k−2, k}. Upper leaves are j ∈ {0} ∪ [2, k−1]. Lengths are [2, 2k] minus {2k−1}.

- **Lower half L1–L4.** I recomputed every block:
  - L1: leaves [(k−3)/2, k−1], lengths even 2..k+3.
  - L2: leaves [2, (k−5)/2], lengths odd k+6..2k−3.
  - L3: leaf 1, length 2k.
  - L4: leaf (7k−3)/2, length 2k−4.

  So [1, k−1] is used exactly once, and the remainder (k−2 hubs, k−2 leaves, k−2 sums) is exactly as stated.
- **Table A, k = 4t+3.**
  - U1, U2, H0 and Z give every odd sum 3..4t+7. Their leaves are {0} ∪ [2, 2t+4] minus {2t−1}, as claimed.
  - **Chain.** The holes are 2t+9+8s for s < S. They all lie in [2t+2, top] because last − top ≤ 3. H hub hole+8 gives sum 2·hole+4 and leaf hole−4. The telescoping holds: the leaves are [2t+5, top+4] minus {last−4}, the sums are every even number in [4t+8, 2top+4], and the hubs are [2t+2, top] ∪ {last}. I checked the first and last terms exactly.
  - **S = 0** (k = 27, 35, 39, 47). H is empty and H0's hub 2t+9 equals last. The net formulas still hold, because last−4 = 2t+5.
  - **S = 1.** The first and last terms coincide and nothing breaks.
  - **Top blocks.** I checked all four by hand, writing every entry as 4t+const. Each uses exactly:
    - the remaining hubs [top+1, 4t−1] ∪ {4t+1, 4t+3} minus {last, 4t−5};
    - the leaves [top+5, 4t+2] ∪ {last−4};
    - the even sums [2top+6, 8t+4] minus {8t+2}.

    The report's per-subclass lists of sums and leaves are correct. No top block uses i = 4t or 4t+2.
  - **Z hub 4t−5.** It is above top in every subclass and differs from last. In the one case where last > 4t−5 (t ≡ 2), the H hubs are ≡ last ≡ 4t−3 (mod 8), so none equals 4t−5. H0 = 2t+9 differs from 4t−5 except at t = 7, which is k = 31 and excluded.
  - Every leaf lies in [0, 4t+2] and avoids 1 and 2t−1.
  - **Bounds.** S = (t−6)/4, (t−8)/4, (t−9)/4 and (t−11)/4 are correct, so S ≥ 0 gives k ≥ 27, 35, 39, 47. Coverage is k = 27 and every k ≥ 35 with k ≡ 3 (mod 4).
- **Table B, k = 4t+1, m = 2t.**
  - U1, U2 and Z give the odd sums 3..k+4.
  - H at m+9+8s (s = 0..S) takes leaf m−3 and sum k+5 at s = 0.
  - U3 together with H gives the sums every even number in [k+5, 2top+4], the leaves {m−3} ∪ [m+5, top+4] minus {last−4}, and the hubs [m+2, top] ∪ {last}.
  - Both top blocks check exactly: for k ≡ 13 the leaves are [k−4, k−1] ∪ {k−10}; for k ≡ 5 they are [k−6, k−1] ∪ {k−14}. Z = k−8 is above top, differs from last, and is not ≡ last (mod 8).
  - **Bounds.** 8S = (k−29)/2 and (k−37)/2 are correct, giving k ≥ 29 and k ≥ 37.
  - **k = 21** (S = −1). It is correct by computer only, as the report says. It works because T3's leaf k−14 = 7 happens to equal m−3.
- **Bounds are tight for these formulas.** Run with S < 0, pk2's own tables fail the hub check at k = 13, 19, 23 and 31.
- **Report text versus pk2.py.** They agree. My implementation, written from the report text, gives the same pairs as `pk2.pairs` for every class k ≤ 3000.

### Imprecisions (all repairable by rewording)
1. **"23 of every 24 values of k now have a table" is wrong.** Families I–III cover 13/24, k ≡ 3 (mod 4) adds 6/24, and k ≡ 5, 13 (mod 16) adds 3/24, for 22/24. The class still missing, k ≡ 10 (mod 12), is 2/24.
   - Repair: "22 of every 24 (every k except k ≡ 10 mod 12 and finitely many small k)".
   - The statement "covers every odd k ≥ 33" and the list of missing odd k (5, 7, 9, 11, 13, 15, 19, 23, 31) are correct; I confirmed both by computation.
2. **"What was run" miscounts.** There are 3741 class values of k ≤ 10000, not 3745; that is what `pk2.py 3 10000` itself prints. There are about 624 values per residue mod 16, not "about 104". The tree counts 330, 225 and 74 are right.
3. **Table A step 2.** "They use the hubs [2t+2, top] together with H" misses H0's hub when S = 0, where 2t+9 = last lies outside [2t+2, top]. "H takes 2t+5, …" is also false when S = 0.
   - Repair: "hubs [2t+2, top] ∪ {last}", which is what step 3 already assumes.
4. **Table B coverage.** "H adds the leaves m−3 and m+5" is false at S = 0 (k = 29, 37), where m+5 = last−4 goes to the top block. The net statement still holds.
5. **Asserted rather than shown.**
   - Table B's coverage is only "the same telescoping as in Table A". It is true, and the derivation is in the Table B bullet above.
   - Neither table shows that Z's hub avoids the chain, H and the top block, or that H0 ≠ Z needs t ≠ 7. Both hold, with the arguments given above.
   - "Done symbolically" for the top blocks is not shown in the report. It is true; I redid all six by hand.
   - The claim that CP-SAT found the remainder feasible only for j = (k−5)/2 or (k−1)/2 is a scan at a few k, and should not be read as a general statement.

### Numerical checks (my own code: /home/user/graceful/src/attack2/referee_stems_U/check_u.py and /home/user/graceful/src/attack2/referee_stems_U/extra_u.py)
- **P(k) against the README §22 definition**, rewritten by me rather than via resP: all 3741 class values of k ≤ 10000 pass, with no failures.
- **Full trees.** I built them from the README skeleton (u1, b2, u3, b4, δ, r, w, cross and special leaves) plus P(k) doubled, then applied Lemma 22.1. Each tree is checked for graceful labels, the S(2k,4,M) shape with centre 0, and a growth placement by the definition: longest first, exactly one foot on an already used vertex.
  - All 397 trees pass, with no failures.
  - Every class k in [21, 119] at M = 2, 3, 4, 7, including the smallest k of every subclass (21, 27, 29, 35, 37, 39, 47) and the first S = 1 cases (43, 45, 51, 53, 55, 63).
  - Every class k in [121, 399] at M = 2, 5.
  - Every class k in [1001, 1099] at M = 2.
  - k = 2003, 2005, 2007, 2011, 2013, 2015 at M = 2.
- **Negative control.** I swapped two random leaves in 120 pairings; both my P(k) check and my tree check rejected all 120.

I did not edit anything outside src/attack2/referee_stems_U/ and did not commit.
