# Referee A on BELOW_ROOT.md: Theorem 12 and the Corollary (31 Dec 2026)

Referee A (an AI; wrote none of the material). Brief: `notes/briefs/2026-12-31_below_root_referee.md`. Taken as given: weave_B (W), spread_B (S), Theorem V. The page's programs were not run.

## Verdict

| item | verdict |
|---|---|
| Lemma 14 (g copies) | **stands** |
| Lemma 15 (growing step) | **stands** |
| Theorem 12 | **stands with these words** (below; no argument changes) |
| Corollary, with the corrected line | **stands** |

Nothing was found that breaks.

## Words

1. **§6, shares.** "S_i has ... between R and 2R+20h edges" is not justified for x_i = 0: that first gift is an arc (at most 18h) and two pieces of the second part (at most 2h each), so the bound is 2R+22h. With 22h: F_i < Λ_i after the first gift still holds (λ_i ≥ 80R); N−F_i ≤ (m−i)(2R+22h) is still below (m−i)·80R; and c_i(R+11h) ≥ 78R−20h gives c_i > 77 at R ≥ 1000h. |Λ_i−F_i| ≤ R+10h is unchanged, as further gifts are at most 2R+20h.
2. **§4, s.** "Modulo w the number of edges outside the long part is a fixed number plus 2s" needs one sentence. W§7's reason (every plain stage has a multiple of w edges) is false here: the fan of width u, the growing steps and their sortings at widths ug < w do not have multiples of w, and K against K+1 changes the count. It is still true, because all these come before the s rows in the first part, and in the second part are chosen from sides relative to z₂ alone. So none depends on s or R.
3. **§4, second part.** Say that its sides are chosen relative to z₂; the parity argument of W§7 then puts the whole part on the right side.

## The attacks

**1. Lemma 15.** By hand: sums of the first stage (a even; a odd, with last two digits 11, 12, 20 going to 02, 20, 01), the two tables, D after each stage, both endings, balance at 3u, degrees of v (d−1 down), the last leaf's strand (top position of every odd row, back to position q+b beside v, so P⁻¹(q+b) in case X where θ = P), 2u+2 stages. All right.
By own program (`work_below_root/l15.py`, `go15.py`; numbers placed from the edges: places, balance, degrees, forest, old pieces not joined, at most one of v or a leaf in a piece, new pieces without them are arcs, the strands used are exactly the listed ones and distinct, leaf sides):
u = 27, 81: every d from 3 to beyond the threshold; u = 243: every d up to 40; also u = 3, 9; g = 1, and g = 3, 9 for g·u ≤ 729 (u ≤ 27 all d, u = 81 d ≤ 8).
**From where it is true:** for u ≥ 9 it holds whenever u ≥ 9(d−3). More exactly: case O with d odd up to about u; case O with d even needs u ≥ 9(d−3); case X needs d−3 < (u−1)/2, and first fails at d−3 = (u−1)/2, where P⁻¹(q+b) is v's own position (u = 9, d = 7; u = 27, d = 16; u = 81, d = 43). u ≥ 81Δ is far inside.

**2. Lemma 14.** D_large = g·D_small + q_g holds at the start and is kept, as F, A, A′ grow g-fold. α is moved by P in each stage, so the graph is g copies. Leaves at the front of a row (case X) are only nodes with no edge down; each has its g copies, at positions below bg. No harm.

**3. Supply.** w/u ≤ m/(4Δ²), B ≥ m/Δ ≥ 4Δw/u, both parts use w/u−1 branch nodes and at most (w/u−1)(Δ−2) leaves; so a kind with more than g nodes and enough leaves of side τ remain down to the last step, with z₂ away. At least about 3Δw/u branch nodes are left when u < w, and the count "leaves = 1+Σ(d−2)" holds for what is left, so W's Lemma 3 applies (with no branch node left it would give the centre z alone). No leaf left cannot happen. u = w: no growing steps, fine.

**4. Second part with branch nodes.** Its special pieces are one strand per leaf and d per branch node; no piece holds two special nodes; its row has w strands, so strands from above and from below balance after the first gifts. Sequences for x = 2, 1, 0 have the right numbers of arcs and caps (c = a+1, a = c, a = c+1). Every arc and cap is in exactly one sequence, so no cycle or separate component is left at row R. Exchange rows join only strands seen from above, of arcs; strands of pieces from below are only identified at row R. Parity: degrees sum to 1+Σ(2d−2), odd.

**5. Heights and constants.** Checked: V ≤ 161k² ≤ h/60; height ≤ h (also by program for k = 5..59); s < w in at most 2k+4 rows; arcs ≥ 0.487w, fewer than 0.14w longer than 8h, so 0.347w ≥ 2g ≤ 0.223w; arcs ≤ 18h; 240·1002.24 ≤ 240,600; 180 and 5970; 2·240,600·5970 < 2.9·10⁹. "At most 3Δg special strands" is right when read as before the step.

**6. Tracks.** The W§5.4 table gives the sums of P in every block (by hand: all sums are 9(T+T′) plus the table; by program for all 81 blocks of w = 729, `other.py`). Exchanges at one height or at neighbouring heights sit in different blocks in every stage. 4g ≤ w/5 traced positions are different. The row colour plays no part in an exchange and Lemma S takes any number ≥ K of stages, so nothing asks for an extra stage. Arcs begun in a period are not used again in it.

**7. Corollary.** Both cases right: λ ≥ n^(c/3) gives both conditions of Theorem 12 for large n (N/m ≤ longest ≤ n^(c/4)λ); otherwise m ≥ N·n^(−7c/12) and L ≥ (m+3)/2 ≥ n^(1−c). The corrected line stands: with no node of exactly two neighbours the stretches are the base edges, all of length ℓ, and "all but finitely many" is for each Δ. It gives graceful, not α.

## Own check of the upper parts

`work_below_root/upper.py`, `goup.py`: both upper parts built from the fan, with centre, three growing steps (g = 1, 3, 9, u = 27 to w = 729), rows 5.1 and 5.2 with copies, rows 5.3 with copies, strands brought by real plain stages (turned lines, W Lemma 2(b)). 4 seeds (first part 75 special nodes, 6.2 to 12.2 million edges; second part 14 special nodes): places without a gap, no cycle, sides, degrees, one special node per piece, arcs; the count from the rows 5.3 is ≡ 2s mod w. All right.
Narrower than the page: u = 27 is below 81Δ; arcs for rows 5.3 were taken at random (arc lengths not tested); s is small in two seeds, as larger s ran out of arcs at this width (162 asked, 141 there).

**Not done:** no whole tree (no long part, shares, exchanges or turning over by program).
