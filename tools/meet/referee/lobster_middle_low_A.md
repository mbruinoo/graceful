# Referee A on the middle of a lobster from 32 places on (26 Dec 2026)

**Verdict: stands with repairs.** No gap and no counterexample; the repairs are to the text (§1). My own search, written from §6 before I opened the writer's code, closes **both end tables in full**: 302,688 and 1,735,000 layouts, 0 open. So each table now has two programs by different hands.

Under review: [`lobster_middle_low.md`](../../../notes/proofs/lobster_middle_low.md) (Statement M32, status **Conjecture**). The [Middle theorem](../../../notes/proofs/lobster_middle_26dec.md) and [Statement T](../../../notes/proofs/lobster_anyletters_26dec.md) are taken as **Proved**. My programs: [`work_lobster_middle_low_A/`](work_lobster_middle_low_A/).

| Weak place of the brief | Verdict |
|---|---|
| 1. End statement L | **stands**: hypotheses are what (S2) gives; 2,353 start cases, the same by my count |
| 2. least sizes, overlapping readings | **stands**; the readings in F never meet at all (repair 1) |
| 3. two programs by one hand | **settled** by a third program, all sizes (§2) |
| 4. the stop condition | **stands** |
| 5. Lemma A | **stands**, and 9 is reached |
| 6. room lemma | **stands**; six sums right; C = 31 is reached by whole numbers |
| 7. the three numbers of §1 | **right**: 13 letters, p − 4, A − p − 6 |
| 8. the join, `run.sh` | **stands**; ALL SHOWN twice; `TESTS=1` gives the printed numbers |

## 1. Lines to repair

1. **§6, "Small sizes make one new test necessary".** The text only says how many letters are read before W, not how many after the beginning of w, and then excuses overlaps with one sentence. Neither is needed. I counted over all layouts: at most 6 letters after the beginning of w; and the letters read in F from both ends together are always at least **10** (H) or **8** (L) fewer than the least number of letters F can have. In W at most 5 + 6 (H) or 5 + 8 (L) are read, and W has at least 22. **So no two readings overlap.** Say this. If the sentence stays, its reason is: a piece with unread letters has at least 19 nodes *by its formula, for all allowed sizes*, so also for the true ones; hence the cuts stand in order.
2. **§6, "start cases in which a word exists: 764".** For H a word exists in **756**. In 8 cases, for example a(R), b(R) = 0, 1 with da = db = 1 and both end letters of W on side 0, the tree has layouts for some readings, but every full reading ends in "no such word". Harmless. For L 2,353 is exact.
3. **§4, "M is W_i without its last one or two letters".** Good was defined by *some* run M. Give the reason: a letter without a node on side 0 is a 0 on side 1, and two neighbours are not both on side 1.
4. **§7, "what the tests did not meet".** I did not meet these two cases either (§4). Say that they rest on the argument.

## 2. The end tables, by a program of another hand

[`endown.cpp`](work_lobster_middle_low_A/endown.cpp) knows only §6 and Statement T. It finds its own layouts: 2 to 5 pieces, each in its own layer, or the first and last piece together. Small pieces are labelled by its own search and tested from the definition; long ones need 20 nodes (stricter than the text). A letter that no layout used is taken back, so the tree stays small. The arithmetic of every layout is tested once more on random sizes.

*How independent.* The program was written and closing sizes up to R = 6 before I opened any code of the writer. After that I had seen the writer's changes against the two originals and the layout counts, and I made my search faster: letters taken back, a better order, and a sixth reading spot (the end of w, from R = 15 on), which §6 cites from the old proof and the writer also uses. No code, layout or table of the writer went in. The version before that change had closed H to 19 and L to 15 as well.

| | H, R of 0 to 25 nodes | L, R of 1 to 18 nodes |
|---|---|---|
| start cases not barred at once | 1,053 | 2,364 |
| **layouts** | **302,688** | **1,735,000** |
| readings without a word | 326,462 | 2,969,274 |
| **open** | **0** | **0** |
| letters read, at most | 31 | 31 |
| least sizes tested against | p, q ≥ 32; a(F) ≥ 33 − da − a(R); b(F) ≥ 33 − db − b(R) | the same |

The counts differ from the writer's (360,066 and 2,853,874 layouts) because the reading order does. One line for each size of R: [`result_endown.txt`](work_lobster_middle_low_A/result_endown.txt).

*Does it notice a table that cannot close?* Yes. With distance 12 instead of 32, readings stay open for each size tried (H: R = 5 to 8; L: R = 4 to 6).

*"No such word", the other direction.* [`empty.cpp`](work_lobster_middle_low_A/empty.cpp) goes through all 14,728 start cases and reads all of R, 5 letters of W and its last one. No case with a word is called empty in the writer's table, and none is missing.

## 3. The hand parts

* **§2, §3.** Every number recomputed. (S2) gives exactly the hypotheses of L: the window exists by C1; b(W) + b(R) ≥ q + 1 is the negation of (S1); later runs lie in light windows or in an end covered by C1. In (S1) a window after i\* has at most b(w_{i\*+1}) ≤ q nodes on side 1, so it is light.
* **Lemma A.** By brute force ([`lemmaA.cpp`](work_lobster_middle_low_A/lemmaA.cpp)): all 391,906 irregular words of 12 letters, 48,174,370 runs, and every letter strictly between is a 2 on side 0 or a 0 on side 1. The bound 9 is reached: 2 2 0 2 0 2 2 0 1 2 0 2 0 2 2 0, first letter on side 1, p = q = 10.
* **§4.** Conditions 1 and 2 recomputed; A, B, D are the exact negations of conditions 3 and 4 with b(x) ≤ 1 and a(x) + b(x) ≤ 3.
* **§5.** The order of the pieces, the nine inequalities, (H) and the case D D′ redone by hand. [`roomown.py`](work_lobster_middle_low_A/roomown.py) adds the five other sums in fractions: all right. A whole-number point with C = 31 satisfies everything (p = q = 31, N₀ = (1, 2), R₀ = (2, 1), y = (21, 10), y′ = (10, 21), e₁ = e₂ = 9); for C = 32 the sum forbids it.
* **§1.** [`jumpnum.py`](work_lobster_middle_low_A/jumpnum.py), my own reader of `jump.txt`: 3,463 layouts, 216 readings with 0 0 0, 0 wrong.

## 4. Trying to break it

* **Short words, overlapping readings** ([`short.cpp`](work_lobster_middle_low_A/short.cpp)). Words with 65 to 76 nodes a side, distance 32. I read far too many letters on purpose and looked every accepted layout up in the real word. 83,607 layouts, in 10,950 of them the readings overlap in F: **0 wrong**.
* **§3 and §4 on whole words** ([`sec3.cpp`](work_lobster_middle_low_A/sec3.cpp)): every pair at distance 32 or more on random words and on words of steep, changing slope. 4,619,560 pairs, 1,202 readings that end in (S1). Every claim of the text held in each.
* **Not met by any test, the writer's or mine:** a reading without room, and table H reached through (S1). These two steps rest on the argument, which I read line by line.
* **The writer's runs.** Both checks end with ALL SHOWN (360,066 and 2,853,874 layouts, 36 seconds). `TESTS=1` gives every number of the table in §7, 0 wrong.

## 5. Two of the five sums replaced by arguments (for reader B)

**Both cases with A start alike.** A says v ≥ p − 1, that is n₀ + e₁ ≥ p − 1 + s.

**A A′.** A′ says in the same way r + e₂ ≥ q − 1 + m. Put both into (H): m + s ≤ 4. But F3 for N₀ gives 2m ≥ n₀ − 1 ≥ p − 11 + s, and F3 for R₀ gives 2s ≥ r − 1 ≥ q − 11 + m. Adding: m + s ≥ p + q − 22 ≥ 42. Contradiction. ∎

**A B′.** B′ says v′ ≥ p − r + m − 2.
* Put both into (H): p + e₂ + u + s + m ≤ q + 5. Here 2u ≥ v − 1 ≥ p − 2 (F3 for y), and q ≤ 2(p − r + m) + 1 (F3 for N₀O). So 4r + 2s + 2e₂ ≤ p + 2m + 14.
* F3 for y′N₀, v′ + n₀ ≤ 2(e₂ + r) + 1, becomes 2p + m + s ≤ 3r + e₁ + 2e₂ + 4.
* Use 2s ≥ r − 1 (F3 for R₀) in both: 5r ≤ p + 2m + 15 − 2e₂, and 5r ≥ 4p + 2m − 9 − 2e₁ − 4e₂. Together 3p ≤ 24 + 2(e₁ + e₂) ≤ 60, so p ≤ 20. ∎

A D′, B B′ and B D′ I did not try.

## 6. My own lead: why 32, and how to get lower

The 31 of the room lemma comes only from **three stretches of 7 letters**. b(L) ≥ 8 needs all seven letters i\* − 6, …, i\*, the first on side 1, and then L is one of

> 1 2 0 2 0 2 2,  2 2 0 2 0 2 1,  2 2 0 2 0 2 2.

In every other word e₁, e₂ ≤ 7, and the same sums give C ≤ 25 (D D′: 2C ≤ 42 + 8; A B′ 17⅓, A D′ 20.4, B B′ 21, B D′ 23.8). The other numbers of §2 to §5 also hold at 26 (for example 27 − 7 = 20 > 15 in the order of the pieces). **Both end tables close at distance 26 too**: `C=26 endown H 0 25 34` and `C=26 endown L 1 18 34`, 0 open at every size (my program only). So **26 in place of 32 needs only these three stretches treated apart.** Status: **Conjecture** (one writer; the three stretches are not worked out).

## 7. Not checked

* Statement T, Lemma 1, Lemma 2 and the search behind the jump table are taken as they stand.
* I read the writer's two programs only as differences from their originals; those are the ones named in the text and nothing else.
* My search labels small pieces but does not print them; whole labellings from the definition were built only by the writer's `build_low.cpp`, which I ran and did not audit.
* §8 (`probe.cpp`, `strip0.cpp`), the picture and the literature.

## 8. How to run

`sh tools/meet/referee/work_lobster_middle_low_A/run.sh DIR` (about 6 minutes); with `FULL=1` both end tables in full (10 minutes on 4 cores). With `TABLES=` the folder of the writer's tables it also compares the start cases.
