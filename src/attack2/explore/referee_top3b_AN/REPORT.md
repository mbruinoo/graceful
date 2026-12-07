<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AN report on L6, L8 and fattening for top blocks

**Verdicts**
- **(1) L6 and L8 for every m ≥ 0: no gap.** AL's interval tables are correct line by line. I found no correction beyond the already-noted L8 slack fix (see "Corrections needed").
- **(2) Fattening for top blocks: no gap.** I found no counterexample. One precision point on the hypotheses is below, and the splits remark is unverified.
- Both verdicts rest on the written argument. I re-did the L6/L8 bookkeeping by hand and checked it symbolically; the program checks (listed below) only back it up.

**Claim 1. L6 and L8, argument checked for every m ≥ 0**

I re-derived each leg's x1, x2, x3, L2 = x1−x2 and L3 = |x2−x3| from the formulas in `top3b/REPORT.md`. I then compared them with AL's runs in `referee_top3b_AL/REPORT.md`.
- **Labels.** AL's label runs for L6 and L8 are exactly right, run by run. This includes the interleaved range [5m+15, 7m+15] for L6. It also includes [5m+18, 7m+20] for L8, where B.x1 sits at even offsets, A.x1 at odd offsets from 21 on, and S1.x3 = 5m+19 sits between them.
- **Lengths.** The L3 values are right.
  - L6: A gives m+6..3m+4 and B gives m+7..3m+7, both step 2. Together they are [m+6, 3m+5] ∪ {3m+7}. Note 3m+6 is absent here and comes from S2's L2.
  - L8: B gives m+4..3m+6, step 2. The other parity class is S3 (m+1), S6 (m+3), S2 (m+5), S1 (m+7), then A's m+9..3m+7, then S5's 3m+9. S4 gives m+2.
  - The L2 values and the L1 sets also match AL's tables.
- **Tiling for all m.** I encoded the claimed run lists for L6/L8 labels and L6/L8 lengths in sympy with symbolic m. For each list I checked three things:
  - each run starts exactly where the previous one ends plus 1, as an identity in m;
  - each run's size m + c has non-negative coefficients, so no run has negative size for m ≥ 0;
  - the list starts at m+1 and ends at m+3k.
  
  All four lists pass. Runs are only ever empty (size 0 at m = 0), never reversed, so the tilings and the disjointness are genuine for every m ≥ 0.
- **Source assignment.** A separate program checks that each run equals the set its source legs actually produce, for every m ≤ 150. This covers the A and B families, the step-2 interleavings, and the singles' L1, L2 and L3 sets. Zero mismatches.
- **Order condition.**
  - It needs x1 > x2 in every leg, so that L1 − L2 = x2 > 0. This holds in all legs. AL does not state it but uses it.
  - L2 − L3 slacks, by hand:

    | Family | Piece | Slack |
    |---|---|---|
    | L6 | A | m+6+3i |
    | L6 | B | 3i (i ≥ 1) |
    | L6 | S1..S5 | 2, 2m+2, m+4, 2m+8, 4m+12 |
    | L8 | B | m+6+3i |
    | L8 | A | 3i+4 |
    | L8 | S1..S6 | 2m+3, 2m+7, 2m+10, 2m+6, 4, 4m+16 |

    All are positive for m ≥ 0.
- **Small and degenerate m.**
  - At m = 0, A is empty and every run of size m+c with c = 0 is empty. All adjacencies still hold.
  - For example, at m = 0 L6's L3 set is {1, 2, 3, 4, 6 (A∪B run empty), 7, ...}, i.e. m+1..m+5, then 3m+7 = 7 from B.
  - L8 at m = 0 has the B pair giving 4 and 6, the chain 1, 3, 5, 7, S4's 2 and S5's 9.
  - Checked symbolically and numerically.

**Claim 2. Fattening: statement, proof, tests**

*Statement as I understand it.* Let (x1, x2, x3), one per leg, form a top block of G legs at offset μ ≥ 0, G ≥ 1. Take any integer h ≥ 0 and set w = 2h+1. Use δ(x) = −x−h for x ≤ 0 and δ(x) = h+1−x for x > 0, the Theorem 13 map on [−h, h]. Then the legs (w·x1+i, w·x2+δ(i), w·x3+δ(δ(i))), for each leg and each i ∈ [−h, h], form a top block of wG legs at offset wμ+h.

*Proof.* Theorem 13's proof carries over unchanged, and I checked each step.
- **Labels.** For a fixed vertex with label ℓ, the copies take the window [wℓ−h, wℓ+h], since δ permutes [−h, h]. For ℓ ∈ [μ+1, μ+3G] these windows tile [wμ+h+1, wμ+3wG+h], using w − h = h+1.
- **Lengths.**
  - The first length of a copy is w·x1+i, with window [w·x1−h, w·x1+h].
  - Later steps have |w·c − sτ(E)|. Here τ(x) = x − δ(x) is a bijection of [−h, h] (2x+h on x ≤ 0, 2x−h−1 on x > 0), and the parent offset E runs over all of [−h, h].
  - The sign of each step is preserved because w·c ≥ w > 2h ≥ |τ|, so the window is exactly [wc−h, wc+h].
  - These windows tile for the original lengths c ∈ [μ+1, μ+3G].
- **Order.** Consecutive lengths c > c′ give windows with wc − h ≥ wc′ + w − h = wc′ + h + 1 > wc′ + h. So the decrease is strict, with margin w − 2h = 1.

*Hypotheses to state.* The lemma needs μ ≥ 0, h ≥ 0 integer, and the base to be a genuine top block. It does not need G ≥ 3, and no other condition is used.

*Consequences. The lemma itself is fine; these two depend on other claims.*
- **k = (2m+1)G** is the lemma at μ = 0, h = m. It depends on offset-0 bases for every G ≥ 3 (Corollary 20.12). I tested G = 1 and 3..8 only. I did not re-prove 20.12.
- **Composite case.** If 2m+1 = w(2μ+1) then wμ+h = m, so every line at offset μ is multiplied by w. This is correct.

*What I did not verify.* "Splits T0 carry over as wT0+h" is unverified, since no definition of a split was in scope. It is unused here.

*Tests.* 1,401 fattened blocks, 0 failures.
- All blocks at (μ, G) with μ ≤ 3, G ≤ 4 by exhaustive enumeration (60 sampled where more than 60 exist), with h ≤ 8.
  - Counts found: μ = 0 has 1, 0, 4, 47 blocks for G = 1..4. μ = 1 has 0, 0, 4, 14. μ = 2 and 3 have none for G ≤ 4.
  - So exhaustive search also confirms there is no 2-leg block at offset 0.
- L4, L6 and L8 at μ ≤ 8 with h ≤ 12.
- The stored offset-0 bases G = 1 and 3..8 with h ≤ 59.
- Control: checking a fattened block at the wrong offset correctly fails.

**Corrections needed (all minor, none affects validity)**
1. **bookkeep.py is not a proof, and should not be cited as one.** Item 4 and the L6/L8 paragraph of `top3b/REPORT.md` should cite AL's interval tables as the argument.
2. **L8 order slack.** A's slack is 3i+4, not m+5+3i. This is already noted in the coordinator corrections and is confirmed.
3. **Hypothesis the argument uses silently.** Every leg has x1 > x2, so L1 − L2 = x2. The signs of x2 − x3 per piece are used in the L3 formulas. Both hold, but are worth one sentence.
4. **Empty runs at m = 0.** State that all runs have size m+c with c ≥ 0, so they are only ever empty and never reversed.
5. **Fattening.**
   - State that h ≥ 0, μ ≥ 0 and G ≥ 1 suffice.
   - State that "k = (2m+1)G for G ≥ 3" needs Corollary 20.12, which I did not re-prove.
   - "Splits carry over" should be marked unverified or dropped.

**Program checks**

All scripts are in `/home/user/graceful/src/attack2/explore/referee_top3b_AN/`: `ref.py`, `src_assign.py`, `fat.py`. I wrote them independently of top3b and ran them with `python3 -B`.
- **L6, L8.** Rebuilt from the formulas in the report and checked from the definition (labels tile, lengths tile, strict decrease) for every m = 0..400, with 0 failures. This is less than AL's m ≤ 1500, but the verdict rests on the argument, not the range.
- **Symbolic tiling.** The four run lists tile symbolically, as above.
- **Source assignment.** 0 mismatches for m ≤ 150.
- **Fattening.** As above.

I removed every `__pycache__` (my scripts ran with `-B`) and built no binaries. I committed nothing and edited no existing file.
