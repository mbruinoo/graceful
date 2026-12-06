<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Referee DD: explore/deal23/REPORT.md (Props 1-5, §3 jump lemmas, Theorems F, G, M, A3, shift-set table)

**Result:** I found no wrong statement and no failing construction. Everything I built passed my own checker. There are three small items to fix:
- Prop. 4's first vector satisfies the sum condition only for J ≥ 6.
- A sentence about the q = 2 cores is false at J = 7.
- Theorem A3 at J = 7 never exhibits its last row.

All code is in `/home/user/graceful/src/attack2/referee_deal23_DD/`. I edited nothing else and committed nothing. `REPORT.md` there is only a pointer. This message is the report.

## Method

- **Checker (`chk.py`).** It checks labels 0..m once, lengths 1..m once, exact hub sizes, centre at 0, and growth. Growth means edges are taken longest first and each edge after the first has exactly one endpoint already used.
- **Negative control.** 400 random leaf swaps were all rejected.
- **Bases.**
  - I took the §20 families from `allJ/coord_allj.py` and `m1hook/coord_m1.py`, and typed Theorem 20.3 (J = 3, 6) from the README.
  - My checker passes all of them for J ≤ 59, M ≤ 5 (the M ranges of the next bullet).
  - Seams and shifts come from my own code, which tests the seam definition directly.
- **Deals.** I wrote Lemma 21.2 insertion myself.
- **Jump multisets.** I wrote my own C++ enumerator of all jump multisets for D ≤ 12 (3,857,113 distinct at D = 12). I also wrote a separate exact solver for reach.
- **A=3 cores.** I used the stored A = 3 cores (`certs_A3.jsonl`), and my own builder from Lemmas 22.1/22.17. I did not read the referee_* directories, so I did not use referee M's mixed q = 1 cores.

## Verdicts

| Statement | Verdict | What I ran |
|---|---|---|
| Prop. 1 (i), (iii), (iv) | no gap found | Seams (2J,J), (5,2), (10,4) confirmed; every hub is eligible; offset J. Checked for J = 3..79, M = 1..4. Every seam with all hubs eligible has offset J. |
| Prop. 1 (ii) | no gap found | The argument is correct: the mid–hub edge is ≤ τ and the new leaf is > τ. In every base I built, the only seam with a mid ≤ p is the trivial p = m, so no ineligible insertion could be built to test it. |
| Hub shift table | no gap found | Shifts equal the stated sets for every J = 3..79, M = 1..4, at every seam with all hubs eligible. Checked: [−k,k], [−k,k]∖0, F, S′. |
| Prop. 2 | no gap found | Seam (2J−1, J−1) exists and is the only eligible seam for every J ≡ 3 (mod 4) from 7 to 403. Shifts are S′, offset J. For J ≡ 2 (mod 4), J = 10..402, the M = 1 base has only the trivial seam. The proof uses the family (f(2k+2) = 2J+1), not only Lemma 20.10. |
| Prop. 3 | no gap found | Trivial. Its three consequences check out arithmetically. |
| Prop. 4 | gap with repair | Both exclusion arguments are right. The first vector, (2,2,2,1^{J−3}), satisfies the sum condition only for J ≥ 6. At J = 4 it already violates the sum condition. My reach table (below) shows an exceptional vector at J = 6, 8, 12 but none at J = 4. Repair: state "J = 6 or J ≡ 0 (mod 4), J ≥ 8". |
| Prop. 5 | no gap found | Matches my reach table for J = 3: 64 of 120 vectors, exactly those with a repeated size. |
| §3 criterion {a^e, (−a)^e} iff a divides e | no gap found | Proof read line by line. Tested for all a, e with 2e ≤ 12: 156 cases, 0 bad. |
| Comb/sandwich lemma and its negative | no gap found | Every partition v ≤ 11, every choice of jump multisets Y_i: 226,505 multisets, 0 bad. |
| Rotation | no gap found | All p + q ≤ 12. |
| Lemma Z | no gap found | Proof re-derived. The partial sums lie in [min+1, max] and are distinct, and an element of the needed sign always remains. All 528 minimal atoms with span ≤ 12 are jump multisets. The greedy order with random choices of element also worked in every Theorem M build below. |
| Conjecture IS (evidence only) | Conjecture stands | No counterexample. I tested all 693 non-trivial zero-sum multisets whose support with 0 is an interval, for D ≤ 12. The helper tested D ≤ 9. The control {±1,±5,±5} at D = 6 is not a jump multiset. |
| Theorem F (a), (b), (c) | no gap found | Rows lie in F for every J allowed. R_N fits exactly for odd N ≤ k and no further. Y_N fits exactly for even N ≤ k−1; N = k+1 needs −k ∉ F. The chains nest, the smallest J = 10 included, and the size hypothesis is the one the proof needs. All 258 constructions built with every intermediate step checked as a growth placement, and all passed. |
| Theorem G | no gap found | Windows lie inside S′ exactly for N ≤ J−4; N = J−3 needs shift −(k−1), which S′ lacks, so the hypothesis is tight. |
| Theorem M | no gap found | 513 random builds, J = 3..101, z up to 364, all passed. |
| Theorem A3 | gap with repair | See item 3 below. |
| Observation: Family 4 distinct-shift rows of every size except 2 | confirmed, and extended | Sizes 1, 3..J occur and 2 does not, for J = 10, 14, 18, 22, 26. |
| Table 1 | no discrepancy | See below. |

## What I computed

- **Theorem F, exhaustive.** Every vector meeting the hypotheses was built and passed.
  - J = 10 with sizes 2..7, J = 14 with 2..6, J = 18 with 2..5, J = 22 and 26 with 2..4, J = 30, 34, 38 with 2..3.
  - Together these are 698 vectors, and 0 failed.
  - Of the three hypothesis cases, (a) occurs 126 times at J = 10, (b) 35 times and (c) 24 times.
- **Theorem F, random.** 1500 vectors with J up to 402 (four are in the 10..402 range per draw), 0 failed.
- **Theorem G, exhaustive.** J = 7 (sizes ≤ 7), 11 (≤ 6), 15 (≤ 5), 19 and 23 (≤ 4), 27, 31, 35 (≤ 3): 3,432 vectors (49 + 336 + 630 + 480 + 880 + 234 + 315 + 408), 0 failed.
- **Theorem G, random.** 1500 vectors up to J = 403, 0 failed.
- **Theorem A3.** All 259 vectors meeting the hypotheses with sizes ≤ 8, 7, 6, 6 for J = 4, 5, 6, 7, plus 1,953 random ones with sizes up to 39, 0 failed. The stored cores themselves pass my checker at q = 2.
- **Table 1 (Thm 21.5 and F/G columns).** Recomputed from the hypotheses with my own code. All 13 rows (J = 3..15) match.
- **Table 1 (deal reach and sum condition).** Recomputed with my own exact solver over all 13 rows. All 13 rows match: reach / sum condition = 64/64, 75/75, 204/204, 175/176, 325/325, 150/151, 218/218, 996/997, 364/364, 83/84, 104/104, 118/119, 136/136.
  - The only unreached vectors with the sum condition satisfied are exactly Prop. 4's: (2,2,2,1^{J−3}) at J = 6, 8, 12, and (3,3,2^{J−2}) at J = 10, 14.
- **Not reproduced:**
  - Table 3 (needs referee M's mixed q = 1 cores).
  - The "J = 16..27 random local search" evidence.
  - The J = 3 dead end with 174 stored bases.

## Items needing change

1. **Prop. 4 scope.** As above: (2,2,2,1^{J−3}) satisfies the sum condition only for J ≥ 6. The proof that it is unreached is fine; Finding 2's wording "when J ≡ 0 (mod 4) or J = 6" should read "J ≥ 6".
2. **False sentence, §4 after Table 3.** "With the q = 2 cores alone, reach again equals the sum condition, except (3,3,3,2,2,2) at J = 6."
   - It holds at J = 4 (sizes 2..7) and J = 5 (sizes 2..6). At J = 6 (sizes 2..6) the exception is exactly (2,2,2,3,3,3).
   - It is **false at J = 7**: the J = 7 core has shifts {0, ±2, ±3, ±4}, with no ±1. With sizes 2..5 there are three more unreached vectors that satisfy the sum condition: (2,2,2,2,2,3,3), (2,2,2,2,2,3,4) and (2,2,2,3,3,3,3). The first is immediate from D = 2 forcing jumps {1, −1}.
   - Repair: list these three under J = 7, or restrict the sentence to J ≤ 6.
3. **Theorem A3, J = 7.**
   - The proof needs the full shift set {0, ±2, ±3, ±4} to be a jump multiset, so that every vector with smallest size above 2 can use it as its last row. The report only exhibits the sub-chain {0} ⊂ R_3 ⊂ R_5.
   - It is a jump multiset. For example ρ = (1,5,7,6,2,4,3) on [1,7], and my 259 vectors used it. Repair: state it.
4. **Provenance.** The "Proved" status of Theorem A3 and Table 3 depends on stored cores. That part is already stated honestly.

Because the Table 1 columns reproduce, the "reach = sum condition except Prop. 4" Observation is confirmed in the Table 1 ranges (J = 3..15).

## Novelty

I did not do a literature search. My result is limited to correctness of the stated arguments and constructions.

## Rebuild note

I deleted the compiled binaries and the large enumeration files to keep the directory small (252 KB). To rerun, rebuild with `g++ -O2 -o jumpenum jumpenum.cpp`, run `./jumpenum d > je_d.txt` for d = 1..12, then `g++ -O2 -o reach reach.cpp`.
