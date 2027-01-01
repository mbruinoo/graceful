# Referee A on the reserve (1 Jan 2027 UTC)

**Verdict 1, Lemma R (§§2 to 4): passes. I found no gap.** The repair never runs out of choices with ρ = e₀ = 10⁻¹⁵⁰θ²⁴, and no step needs an error that shrinks with H. Four small repairs of the text (R1 to R4 below); none changes a constant.

**Verdict 2, Lemma P (§5): passes, for laws with L1 to L4.** One line of the proof takes a maximum where a sum is due (P1); the constant has room for it. L1 to L4 are what Folz's §§14.2 to 14.5 give, as I read them.

**Verdict 3, the list of §6: complete but for one harmless line** (S1: his §14.4). Nothing in his §§14 to 16 that I could find needs more than the page provides.

The two soft spots: **the count of spoiled values in step 5 is right**, and **the leaf ranges under the rule are right**; both by hand and by machine.

One AI reader, one pass; [brief](../../../notes/briefs/2027-01-01_reserve_referee.md), on [`reserve.md`](../../../notes/proofs/reserve.md). I read the contacts as a [fresh reader](contacts_fresh.md) before, and took Lemma Q from there. F. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§3, 4, 14 to 16: read only, nothing run or copied. Status until a reader B writes it: a written argument, passed by one referee with repairs. No mathematician has read it.

## To repair

| | where | what is wrong | repair |
|---|---|---|---|
| R1 | §2.3, (R3), "every other entry varies with them; y−x ≠ 0 separates x, y" | If the length x−a = ℓ is given, then x−a **and x−b = ℓ−g** do not vary; likewise y−b and y−a for the length b−y. These two coincidences are not excluded by the reasons named | they are never 0, because ℓ ≠ 0 and ℓ ≠ g (signed). Same for l₂ = g, l₁ = g when one length is given: l₁+l₂+l₃ = g with two lengths free |
| R2 | §4, step 1, "pairs with gap g as they are" | a *new* pair may have gap g and 0.04M < \|Z\| ≤ 0.05M. That is no prescription of §2.3 | say that the rule is used there all the same: (R1), (R2) hold up to \|Z\| ≤ 0.07M, and only the *other* entries must be designated. Or complete all new pairs directly |
| R3 | item 4, "in range" | for leaves the numbers must be in 1..M. With a parent on 0 every row has x = length, so (R3) refuses all of them | "in range (0..M for paths, 1..M for leaves)". In use local number 0 belongs to a site, so nothing is lost |
| R4 | §2.2, Loads, "16q²" | a value can come from both parts of the rule (\|t\| ≤ 0.07M and above): 17 values of t in my model, at most about 20 by hand | write 20q². The bound 10⁻⁶θ has a factor above 50 to spare |
| P1 | §5, "max(3/(2ωH), 1/(τH), 5/H)" | a window parent may be open *or* complete, and these chances add | the sum of all three is at most 7.5/(ωτH) ≤ 2B/H, which is the factor 2 per node the proof already pays. State it as the sum and drop "2^s cases" |
| P2 | §7, c(k), "H/10−O(k)" | the distances to two given numbers agree at their midpoint: k(k−1)/2 values | O(k²); k is fixed, so nothing moves |
| S1 | §6 | no row for §14.4: at least R/4 shifts allow each number; each has chance ≥ 1/(5H); the middle half of the shifts weighs > 1/3; ⌊τH⌋ for τH | a row "rounding of R and of τH: H large". The factor of §7 then is 3·5^k·γ/τ, up to (M/H)^(k−1); with γ = τ/10⁴ at most 0.19 |

## Lemma R, line by line

| § | result |
|---|---|
| 2.1 | (V1), (V2) right, by hand and machine. Ranges: centres of ranges 100K apart, half-widths at most 42K. 14442K < 0.00049M, and the centres of a, b, x, y are 0.001M or more apart, so columns cannot meet. Lengths too: 0.001, 0.002, 0.004 |
| 2.1, one port each | right. The packets give r·dᵢ for all i, r; the rows sπU′ give s·(±dᵢ), the same list. Port rows are valid rows for the same reason |
| **2.2, the offer for pairs** | **chance = load, exactly.** Given both ends idle the two offers are independent and multiply to p/p₀; p₀ is the chance of *both* idle, whether the ends lie in one packet or two. One integer may be an end of two pairs; its offers exclude each other. Checked in fractions, all outcomes |
| 2.2, splits, leaves | right. Number and length at one integer: 2pp′/idle ≥ pp′ |
| 2.2, b₀ | right: 84 integers with at most 7 uses each, 588 |
| 2.2, pair loads | right: any two columns are independent forms, 432θ/M |
| 2.3, (R1), (R2) | right at every edge of the ranges. **Leaves:** the largest case is the length 0.8M, with numbers 0.1005M and 0.9005M; a number given at an end of the range sends the other to 0.25M or 0.75M. Every new displacement is at most 0.4M, so it is prescribed |
| **2.3, (R3)** | **no coincidence is an identity**, given R1. At most 14 equations for paths (text 15), 4 for leaves (text 6), with coefficients 1 or 2 |
| 2.4, w | right. U_f put first: a value is an average over at least (K+1)^(k−1) different rows with one value of f. U_f put last: sums over f vanish. They commute because each group has fixed shifts |
| 3 | right. Every ordinary row has exactly h objects and load = chance, so the mean number of available objects is hW; uncovered ≤ (h+1)eH |
| 4, basic step | right. A designated use lies only in rows designated there, so a covered one names its row. ½·½q²·p₁⁵ against q for each bad entry |
| 4, step 1 | right with R2. After it every terminal comes from an ordinary row, so gap g and \|displacement\| ≤ 0.47M |
| **4, step 2** | **right.** Sum of all E = sum of lengths − sum of (b−a): even. An opened row adds 0 to every E before the exchange. Two odd: both change by the odd difference of the two lengths, for g odd or even. Flipped lengths are 0.01M to 0.04M, never ±g. T₂ ≤ 480T₁ counts both opened rows, all entries |
| 4, step 3 | right: 0.934³⁰ = 0.129, 0.53²⁴ = 2.4·10⁻⁷; f is monotone. T₃ ≤ 1.5·10⁴⁴m |
| 4, step 4 | right. All columns hold the same count, so each column borrows the same number s |
| **4, step 5** | **right, with the count of spoiled values.** See below |
| sizes | right: 4·10⁻¹⁰⁵θ²⁴M needed, 6·10⁻¹⁰⁵θ⁵M there (with the exact p₁), and θ ≤ 1/12 leaves another factor of 10²⁰ |

**Step 5 in detail.** Let u be the number being chosen.

* *Entries that contain u:* 3 columns L through its point; in each 2 of the y and, in two rows of the rotation, 3 entries each. So 24 (leaves 2·(2+2) = 8).
* *Used, bad or requested ports:* each entry settled now has slope ±1 in u, so each such port spoils at most 24 values.
* *Entries still to come:* a pair whose difference has u as its last number has at least one member with u in it. If that member also contains a later number w, the other must contain w too, to cancel it; so there are at most 24 partners. If not, the partner contains u or is settled already. Hence 24².
* *The coefficient of u in a difference may be 2* (neighbouring yᵢ). Still at most one value. No difference vanishes identically for s ≥ 3.

In all 24·(50(s+3)+T₀)+576, below 1300(T₃+3) for the bounds in use.

## Lemma P and the laws

* *Table:* right, for first and new numbers mixed. Final numbers lie in 0..M, so the free sums run over at most H values. An open pair of ends is one object, so its two ends cause no factor 2.
* *L1:* right: R = ⌈ωH⌉, own shifts independent of all z and of the exchange, which only changes z.
* *L2:* right: his factor lies in [1/2, 3/2] and multiplies a whole window; an open pair has chance at most ξ/(φ⌊τH⌋) with φ > 1/3.
* *L3:* right if the legal part of the middle third has at least H/5 places, that is δ small against an absolute constant. Worth a word.
* *L4:* right: the outside neighbours of an open path window are different nodes.

## Programs

[Folder](work_reserve_A/), from the text alone; about 10 seconds. What they show is an **Observation**.

| program | result |
|---|---|
| `rule.py` | (V1), (V2); 114255 completions, leaves and paths, at all ends of the ranges: sizes, ranges, prescriptions hold; the list of coincidences that do not vary (it gave R1) |
| `rotation.py` | step 5 carried out, 3 to 80 requests in each column, 27 runs, with a share 0.6 to 0.85 of the ports active: in each run exactly the requests come free. Every spoiled value counted: at most 0.031 of the text's count. Spoiled pairs never above 24², or 8² |
| `small.py` | pair offers in fractions (60 systems); step 2 on 4000 terminal sets, both parities of g, at most 67 pieces a row (text 75); Lemma P's table on 40 small laws, at most 0.30 of the bound |

*Not tested:* steps 1 to 5 in one run from 0.5M, ports as scarce as θ, Lemma Q together with the reserve.

## Not judged

The order of the finish in Folz's §16, his §14 itself beyond L1 to L4, and the joined page.
