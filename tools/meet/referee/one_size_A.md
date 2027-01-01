# Referee A on [one_size.md](../../../notes/proofs/one_size.md) (1 Jan 2027 UTC)

**Verdict: no gap found.** The three cases cover every tree, their borders meet, and n₀ is below a tower of 19 tens (my own program agrees). No repair is required. Nothing here needs a stronger reader. The verdict takes the three theorems as their pages state them; I did not referee them again. An AI reader.

## 1. The three cases

| point | finding |
|---|---|
| m ≤ 2f−3 | correct: the reduced tree has m = f+t−1 edges and 2m ≥ f+3t, so t ≤ f−2. Path: m = 1 = 2·2−3 |
| f < ηn, Theorem L | it counts edges N = n−1. A·m ≤ A(2f−3) < n−3A < n−1. No lower bound on n is used; a path has m = 1 and N ≥ A |
| q < ηn, Theorem F | it counts nodes. n > q/η = 2A·q > 10^400·q. q ≥ 1 for n ≥ 3. A star has q = 1 |
| middle | "at least ηn" of each, 0 < η < 1/2, n ≥ N(η): the negation of the two strict rows, so equality lands here |
| both small at once | impossible: f+q = n and η < 1/2 |

`joining()` in my program tests the two inequalities in exact integers at the largest f and q of each case.

## 2. Hidden demands

None found that touches the join.

* **Theorem L.** m ≥ 3 is not a demand (paths are set aside; no tree has m = 2). No degree bound: |∆| ≤ m+1 uses only the number of leaves. h ≥ h₀ follows from N ≥ A·m, and with it the existence of a long stretch.
* **Theorem F.** Only n ≥ D·q and q ≥ 1. The stars, the two-pile case and "many piles" are split inside the proof.
* **Middle case.** The conditions of its inputs (0 < η < 1/2; ξ ≤ 1/6; δ, c₀ < 1; e ≤ 1; losses ≤ ηn/200) are met by the constants of §9 for every small η. Smaller η only helps the comparisons with fixed numbers, such as (1+η/100+40δ)/(1−4ξ) ≤ 1+η/4 and (1+η/4)(1−0.9η) < 1.

*How far I read:* the middle case in full; the pages of Theorems L and F through, without re-deriving their steps; of the supplies, opening, contacts and reserve pages only the statements and places where "large" or η enters.

## 3. The size

[`work_one_size_A/size.py`](work_one_size_A/size.py) (one thread) was written from §2 and the table of §9 before I opened `tower_B.py`. Every small constant is held as its reciprocal; every step is rounded up.

| list | page (k tens over v) | mine | `tower_B.py`, run again |
|---|---|---|---|
| even, many hubs | 6 over 5624 | 6 over 5623.55 | 6 over 5623.55 |
| even, one hub | 10 over 5635 | 10 over 5635.29 | 10 over 5634.68 |
| saved node, many hubs | 13 over 5644 | 13 over 5644.32 | 13 over 5643.11 |
| saved node, one hub | 17 over 5655 | 17 over 5656.36 | 17 over 5654.55 |

* **19 is right.** 17 tens over 5656 is below a tower of 19 tens (17 tens over 10¹⁰), and above a tower of 18 tens (17 tens over 10). So 19 is the least whole tower this bound gives. No lower bound on N(η) is claimed or checked.
* My top numbers exceed the page's by about 1 in the last three lists. Both are upper bounds; mine charges log 2 each time a negligible term is added. It changes nothing.
* η = 1/4 gives 5, 9, 12, 16 tens, the heights of the middle case's table. The count of 16 exponentials also comes out of the program.
* The largest row is row 7 (Lemma Q) in every list.

**Are the rows enough for so small η?** Yes, as far as I checked. The rows are formulas in η, β, θ\*, not numbers fitted to η = 1/4.

| row | check, by hand |
|---|---|
| 2 | the fresh reader's list of the opening's wishes carries η where it is needed (ηn/(100g) and the like) and is symbolic |
| 3 | Chebyshev in Lemma 1 redone: n above about 10¹¹(D\*+1)²/η⁴ serves; the row asks 10¹²(D\*+1)²/(η⁴β²) |
| 5 | C₂κ = cλ^(K+2)/b² holds identically; the row makes the reserve term at most κ/τ |
| 7 | Lemma Q §3.4: the union over all m+1 rounds, m about ln(1/s)/s, is covered, as ln m is far below H^(1/12) |
| 8 | c(g) ≤ p₁^(g+1) with g ≥ 10¹⁸ puts it far above rows 1 and 6 and the H^(2/3) errors |

These are comparisons of formulas; no program tests the opening's wishes at this η.

**One optional remark, not on this page.** [reserve_B](../../../notes/proofs/reserve_B.md) §4 quotes the weaker floor 10⁻¹²⁰θ²⁴ for the means; row 6 uses 6·10⁻⁹θ²⁴. Even with the weaker floor, row 8 is far larger than what would be needed, so N(η) is unchanged.
