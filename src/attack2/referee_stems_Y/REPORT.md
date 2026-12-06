<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Referee Y report on src/attack2/explore/pk4/REPORT.md (pk4.py)**

**Verdict: no gap found.** This holds for both tables: u even (k = 8v−2, k ≡ 6 mod 8, v ≥ 5, so k ≥ 38) and u odd (k = 8v+2, k ≡ 2 mod 8, v ≥ 7, so k ≥ 58). I checked every interval symbolically in v. The coverage proof is correct, but the report only asserts it: it lists the pieces and adds the "two values of v" sentence, without the end-point comparison. That comparison is supplied below.

**(1) Lower half.** Correct for k ≡ 2 (mod 4), k ≥ 10.
- Hubs k+a for a ∈ [1, k−2], a ≠ k/2+3: these are [k+1, 2k−2] minus p = 3k/2+3. Hub p itself is in [k+1, 2k−2] when k ≥ 10.
- Their leaves are k−a: [1, k−1]... more exactly [2, k−1] minus k/2−3. Leaf 1 and leaf k/2−3 (which is ≥ 2 when k ≥ 10) go to hub 2k+1, so the lower leaves are exactly [1, k−1].
- Lengths: 2a gives the even numbers 2..2k−4 except k+6. Hub 2k+1 adds 2k and 3k/2+4. Since k/2 is odd, 3k/2+4 is odd.
- Hub p goes to 7k/2+1 ∈ [3k+3, 4k], length 2k−2.
- Hub 2k+1 appears exactly twice, both times in the lower half. The upper i-range [1, k−2] is exactly the hubs [2k+3, 3k] and does not reach 2k+1.

**(2) Reduction to R(u).** Correct and exact. P(k) for even k has:
- hubs [k+1, 2k−2] ∪ {2k+1 twice} ∪ [2k+3, 3k]. There are no hubs 2k−1, 2k, 2k+2.
- leaves [1, k−1] ∪ {3k+1} ∪ [3k+3, 4k]. There is no leaf 3k+2.

In mirrored coordinates the upper hubs are i ∈ [1, k−2]. The upper leaves are j ∈ {0} ∪ [2, k−1] minus k/2, since p takes 3k+1+k/2. No table row uses j = 1.

The remaining lengths are 1, the odd numbers [5, 2k−3] without 3k/2+4 = 2N+1, and the even number k+6. The top block [N+1, k−2] with d = +1 takes the leaves [N+2, k−1] and the odd sums [2N+3, 2k−3]. What remains is exactly R(u) as stated. The counts are N hubs, N leaves and N sums.

**(3) Tables, row by row.** For each row I derived the leaves j = i+d and the sums 2i+d as intervals with end points in v.

u even:
- Leaves: 0, 2, [3, v+1], v+2, v+3, [v+4, 2v+1], 2v+2, 2v+3, 2v+4, [2v+5, 3v], 3v+1, [3v+2, 4v−2], 4v, 4v+1, [4v+2, 5v], 5v+1, 5v+2, [5v+3, 6v], 6v+1. That is {0} ∪ [2, 6v+1] minus 4v−1.
- Odd sums: 1, [5, 2v+1], 2v+3, [2v+5, 4v−1], 4v+1, 4v+3, 4v+5, [4v+7, 6v−3], 6v−1, 6v+1, 6v+3, [6v+5, 8v−3], 8v−1, 8v+1, 8v+3, [8v+5, 10v+1], 10v+3, [10v+5, 12v−1]. The even sum 8v+4 comes from row 6v.
- This matches the report's listing exactly. The hubs tile [1, 6v] consecutively.

u odd. The report gives no explicit list here, only the sentence "the same listing gives …". I derived it:
- Leaves: 0, 2, [3, v+1], [v+2, 2v−2], 2v−1, [2v, 3v−4], 3v−3, [3v−2, 3v−1], 3v, [3v+1, 3v+3], 3v+4, [3v+5, 4v−3], 4v−2, 4v−1, 4v, (4v+1 skipped), [4v+2, 4v+4], 4v+5, 4v+6, 4v+7, [4v+8, 5v+2], [5v+3, 5v+5], 5v+6, [5v+7, 6v+4].
- Odd sums: 1, [5, 2v+1], 2v+3, [2v+5, 4v−3], 4v−1, 4v+1, [4v+3, 6v−5], 6v−3, 6v−1, 6v+1..6v+5, 6v+7, [6v+9, 8v−7], 8v−5, 8v−3, 8v−1, 8v+1..8v+5, 8v+7, 8v+9, [8v+11, 10v−1], 10v+1, 10v+3..10v+7, 10v+9, [10v+11, 12v+5]. The even sum 8v+8 comes from hub 4v+2. Hub 6v+3 gives sum 10v+1 and leaf 4v−2.
- Every step is consecutive, so the result is exactly the required set. The hubs tile [1, 6v+3].

**Lower bounds.** The tiling holds whenever every interval has hi ≥ lo − 1 (the interval is non-empty or exactly empty).
- u even: the binding interval is [2v+2, 3v−3], which needs v ≥ 4. At v = 5 it is the single hub 12. At v = 4 it is empty, consistently in hubs, leaves and sums.
  - So the printed table also solves k = 30. My check confirms this. The stated bound v ≥ 5 is safe but not tight.
  - pk4.py's window code fails at k = 30 ("hubs"), so the report's line "formulas fail at k = …, 30, …" is true of the code but not of the printed table. This is harmless: k = 30 ≡ 6 (mod 12) is covered by Family II.
- u odd: the binding interval is [3v+4, 4v−4] (also its leaves [3v+5, 4v−3] and sums [6v+9, 8v−7]), which needs v ≥ 7. At v = 7 it is empty. At v = 6 it has length −1 and the check fails at k = 50. So v ≥ 7 is tight. The other intervals need v ≥ 3 or v ≥ 5.

**(4) Gluing to P(k).**
- Odd lengths: 1 and [5, 2N−1] from R, 2N+1 = 3k/2+4 from the lower half, [2N+3, 2k−3] from the top block. That is every odd length except 3 and 2k−1.
- Even lengths: 2..2k−4 without k+6 from the lower diagonal, k+6 from R, 2k−2 from p, 2k from 2k+1. The value k+6 needs k ≥ 10.
- So the lengths are [1, 2k] minus {3, 2k−1}, each once.

**Places where the report asserts rather than shows:**
1. The u-odd coverage has no listing. Only "the same listing gives …" is written; the listing is supplied above.
2. "Checking two values of v of each parity proves every v." This is valid only after the order of the pieces is fixed and each piece is shown to have length ≥ 0. The report does not establish either, and "|b| ≤ 11 … past a small threshold" is not a proof. Repair: replace the sentence with the explicit end-point chains above and the conditions v ≥ 4 (or 5) and v ≥ 7.
3. "Forced" appears twice. The top block "is forced", and "hub p's leaf j = k/2 is forced because 2k−2 can only come from p". Neither is argued, and neither is needed. Hub p's leaf is fixed by the lower half itself. Suggest the wording "chosen".
4. "This satisfies the forced hub-sum identity" and "the pk3 obstruction does not apply" are not argued. They are not needed for correctness.
5. Two places in the u-odd paragraph are loose. "Single sums such as … 6v−3..6v+7 and 8v−5..8v+9" mixes single sums with sums from 3-hub rows. The "u odd" sum list says "the odd numbers [5, 12v+5]" but omits that 1 is included (it is). Both are minor.

**Text versus code.** pk4.py builds the pairs from a window description: w = 2 for u even, w = 3 for u odd, with stretches between windows. For every class k with 38 ≤ k ≤ 6000 its pairs are identical to the pairs I built from the printed tables. The two differ only below the stated bounds (k = 30, see above). `classes()` matches the stated classes. pk4.py's judge `resP.data` matches the README's P(k) for every even k in 10..398.

**Numerical checks.** My own code is in `/home/user/graceful/src/attack2/referee_stems_Y/ref_y.py` (written from the report text), with the comparison script `/home/user/graceful/src/attack2/referee_stems_Y/cmp.py`.
- **P(k) coverage:** every class k ≤ 12000 against the P(k) definition taken from the README. That is 1496 values with k ≡ 6 (mod 8) and 1493 with k ≡ 2 (mod 8), 997 of them with k ≡ 10 (mod 12). No failures.
- **Trees:** 210 trees S(2k, 4, M), built from the README skeleton (r, w, cross and special leaves, P(k) doubled) and Lemma 22.1 with q = 2 and dealt leaves b_4 + δ + Jt. Each tree was checked as follows:
  - labels are [0, m] and lengths are [1, m], each once;
  - the shape is right: centre 0 of degree J, stems of length 4, M leaves per hub;
  - the growth Definition holds (longest edge first, exactly one foot already used);
  - lengths decrease strictly away from 0 (Theorem 7).

  Samples:
  - every class k in [38, 301] at M = 2 and 3 (128 trees);
  - k ∈ {38, 46, 54, 58, 62, 66, 70, 74, 82, 86, 90, 98, 106, 114, 122, 130, 142, 154} at M = 2, 3, 4, 7 (72 trees);
  - k = 398, 402, 1002, 1010 at M = 2 and 5;
  - k = 2002, 2006 at M = 2;
  - k = 30 at M = 2 and 3.

  No failures. Negative control: 90 random leaf swaps (k = 38, 58, 70), all 90 rejected.

**Statements stronger than argued.**
- The headline "That would make S(J,4,M), M ≥ 2, true for every J ≥ 3" needs care. "True" should read "has a growth placement with the centre at 0". For small even J it is Proved only given the stored cores (Corollary 22.2 and certs_A4even, k ≤ 40). With these tables, the README's remaining exception (k ≡ 10 mod 12, k ≥ 46) is covered, since every such k is ≡ 6 (mod 8) with k ≥ 46, or ≡ 2 (mod 8) with k ≥ 58.
- "No literature search was done" is stated correctly.

Nothing outside `src/attack2/referee_stems_Y/` was edited, and nothing was committed.
