# Referee A: Theorems 13 and 14 of `src/blurred/UNEQUAL.md` (1 Jan 2027 UTC)

AI referee; wrote none of the material. Brief: [unequal_referee](../../../notes/briefs/2027-01-01_unequal_referee.md). `below_root_B`, `spread_B`, `weave_B` taken as given. The page's programs were not run. Own programs and outputs: [`work_unequal/`](work_unequal/).

## Verdicts

| claim | verdict |
|---|---|
| **Theorem 14** (the wall) | **stands** (small wording) |
| **Theorem 13 (A)** | **stands with these words** |
| **Theorem 13 (B)** | **breaks at §1.1 item 2 with §1.2 "the height is at most h′"**, as written, for Q much larger than ln N. One-line change below; with it, stands |
| **General form, end of §1.6** | same break, same change |

## Theorem 14

1. *In rows.* The fan, rows 5.1 (also with leaves in front), 5.2, 5.3, 5.4, growing steps, tracks and the turned-over part all keep consecutive blocks, neighbouring rows and stage-by-stage places. Nodes that do not pass: special nodes, turning places, both-up or both-down places of joins: O(w), against about Rw nodes. §2.3 is right.
2. *(I), (II), addition.* Checked by hand: right, including nodes of row r with 3, 2, 0 edges up. Own program [`rows.cpp`](work_unequal/rows.cpp), random graphs in rows with degrees at most 3, rows of 1 to 14, S small: (I) 25,793,177 rows, (II) 9,278,005, addition 14,659,805 instances, **0 wrong** ([output](work_unequal/rows.out)). (II) needs every node above row r to have an edge, true in a tree.
3. *§2.2.* D at least 8000a, a at least 1000b² give the constants used (1.001Da; 4(N+1) below D²/1900; 0.05Da; 0.037D; G at most 21D; 68D). The core is connected with diameter at most b, so lies in b+1 consecutive rows, with no gaps; it may contain the first or last row, then that side has nothing to count. A component of the rows up to r₁ is a piece of one leg and its ends are leaves or r₁-nodes with one edge up. σ either way: right. No r₁ and r₂: nothing above the core. Turning over keeps "in rows" and passing.
   * Word: if r₁ = r₂ the row r₁ is counted in neither step. Add its at most 0.037D.
4. *Example.* ℓ = (ln N)^C, b about 2ℓ log₂D, a = 4000(ℓ log₂D)², D exponential in a power of the depth: all conditions hold for large N, every C.
* Words in §2.3: "by Theorem 12 if ℓ ≥ C√(a ln N)" omits ℓ ≥ C(ln N)³; "by Theorem 13 (A) if D ≤ √(N/C)" omits the length condition (and m is about 2D). "Have even η ≥" reads as parity; say "have η even as large as".

## Theorem 13 (B): the break

§1.1 takes u at least 4Δ²Q·w/m, the same for both parts, and §1.2 says the height is at most h′ = C₃Δ²(k³+kQ) "by the count of B§4.4". B§4.4 uses m·u/w ≤ 13.1Δ². Here m·u/w is about 12Δ²Q. So a part can have about Δ²Q **full rows of one kind**, each after its own sorting of about 40k² stages: height about **Δ²Q·k²**, not Δ²Q·k.

*Case.* Δ = 3, Q = (ln N)², m about √N, a long stretch in the middle, each side with about m/4 branch nodes of one kind (all own leaves the same). Each part then has about 9Q full rows. A branch node placed in the first of them has a piece of about 360·Q·k² edges. A short stretch there may have only C·9·(k³ + Q ln N) edges, about 2·9C(ln N)³. With k proportional to ln N the piece is of order (ln N)⁴: longer than the stretch, so M is negative. Row counts for this case: [`facts.py`](work_unequal/facts.py), [output](work_unequal/facts.out) (height/h′ grows without bound: 2,210 at ln N = 100, 438,000 at ln N = 10⁴). It is a failure of the proof at large N, not a tree shown to lack a labelling.

*Still right as written* if Q ≤ ln N (take h′ = CΔ²(ln N)³). §3 takes Q = (ln N)², so it rests on the broken range.

*Change that repairs it (mine; for reader B to check):* choose u **for each part from its own branch nodes B_j**: u_j = smallest power of 3 at least 81Δ and at least 4Δ²w/B_j (u_j = w if that is larger). Then full rows B_j·u_j/w ≤ 13Δ², and u_j ≤ C Δ²Q because B_j ≥ m/Q. The height is O(Δ²(k³+kQ)) as claimed, the supply B_j ≥ 4Δ²w/u_j holds by definition, and if u_j = w then B_j ≤ 4Δ². I see nothing else that uses a common u. In the same case the program gives 60 full rows. (This also repairs the sentence "B_j ≥ m/Q ≥ 4Δ²w/u", false when u was cut down to w.)

*Rest of (B):* in a part (leaves) = 1+Σ(d−2), so leaves of the majority side suffice for its own growing steps; only H crosses, so every short stretch has both ends in one part. Right.

## Theorem 13 (A): words

* **Caps in (A) are not at most 2h.** The exchange round in T₂ joins fan arcs (longest fan arc 2w−2), so a cap can be about 4w. §1.2 rightly says every cap is at most 18ĥ, but §1.5 keeps B's numbers. Read: claim |Λ_i−F_i| ≤ **R+18ĥ** (not 10ĥ), a further gift at most **2R+36ĥ**, first gifts below the family's length by 2R+36ĥ, each strand at most **R+19ĥ**. R ≥ 10⁶ĥ absorbs all of it: |e_i| ≤ 0.505R, 190n′, 174n′, 86n′ stand. ("Joins arcs of at most 2w each": 2w plus the sorting.)
* §1.3, T₂: "between row V and row R−K−2V" counted from row R means from K+2V. The ranges have room.

## What was checked and stands

* §1.2 (A): w/9 exchanges at once by B§6.3, sums right; 4w/9 ≤ q−2Δ since w ≥ 2000m ≥ 2000Δ; 2w/9 fresh arcs, at most w/1000 needed; centre arcs at most 12Δ+4 (built for w = 81, 243, 729, Δ 3 to 27; for Δ = 3 longest 8, for Δ = 27 longest 104); at most Δ+2kΔ² rows of kinds, so height O(Δ²k³); rows 5.3 still find short arcs.
* §1.3: all three ranges leave open rows with M ≥ 400V, pairwise different periods; p ≤ 99; c_S ≤ 0.01R.
* §§1.4, 1.5: room 4.5m lenders; first gifts for p = 0 in both parts balance the families; strand count and 4n+16 ≤ 20n′ arcs; parity; tracks 10m ≤ w/200.
* §1.6: every arc and cap in one order.
* Constants: C₃ and C₄ can be fixed before C (after the change in (B)); no circle; small m (m ≥ 3, w ≥ 6000) and Δ near m cause nothing.

§3: not checked (lead; it uses (B) with Q = (ln N)²). §4: not checked (leads).
