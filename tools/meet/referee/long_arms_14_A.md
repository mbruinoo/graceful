# Referee A on page fourteen, the lopsided junction (29 Dec 2026)

**Verdict: stands, with a small repair** (a slip of w in one row; the statement in §0 is unaffected). No counterexample.
This is about the rough (length) statement of §§0-3. The step to real node counts is not written, and I did not check it.

**Repair (§3, "B first, S above").** S's free root is at q = |B| + 2w − z, not |B| + w − z (x = |P| + w − t with
|P| = |B|, t = z − w). So the row is [|B| − S + 3.4 w, |B| − 8.6 w], not from |B| − S + 2.4 w. 3.4 is inside the
stated window (up to +4 w). `named.py` already uses 3.4.

**By hand.** §1: ranges, directions of the moves and depths left are right; three pieces cover the middle when
s ≥ 7M + 8w + 3σ, which Y ≥ 4S + 100w gives. §2: the four rows and three overlaps follow from the hypotheses (worst
case D = Y − 2S − 24w leaves b2/b3 overlapping by 2.8 w). §3: in the new row each of the five boundaries has its own
edge; the second edge of a three-piece P moves down, with room; the F edge keeps its boundary with F above;
(a)-(d) hold. The union leaves only the two windows.

**Own program** (`long_arms_14_A/ref14.py`, `main.py`; written from the text, not from `rows.py`): each cut edge is
given its boundary, the free end is solved for, then everything is checked at N's margin w/3 + w/20 in exact fractions.

| run | places asked | missed |
|---|---|---|
| extreme sizes: S = 16 to 100,000 w, Y = 4S + 100w and up, D at both ends | 95,818 | 0 |
| the same, N's parent stretch w/4 | 95,621 | 0 |
| 300 random sizes | 625,853 | 0 |
| every z in steps of w/20, S = 16w, Y = 164w, two values of D | 15,246 | 0 |
| control: no new row | 78,274 | 71,459 |
| control: no "B first, S above" | 78,274 | 2,892 |
| controls: D < S; D > Y − S; Y too small | 4,835; 2,482; 2,371 | 419; 365; 538 |

**S ≥ 16 w and real nodes.** Consistent with page eight's model for parent ratio 4 (margins w/3 + w/20 on N, 1.38 w on
S and B, 5.38 w ≤ 5.6 w inside X and Y). A shorter parent stretch of N is fine, so w can be read as a quarter of B's
parent stretch and the ratio as "at least 4". For the node-count step: the tightest slack is in "S first, B below",
0.4 w left against 0.383 w needed, that is w/60; large w covers rounding, but it must be said.

**§5.** By hand: the example is outside §43.8 (the junction above has no stretch beating a branch by 22) and outside the
three theorems of §43.10 and its top node, whichever junction is taken as top (one of them always sees 1 to 18 or an
end stretch of 320 nodes). The certificate was not rebuilt. Other sections of the README were not checked.

**Own lead** (`lead.py`, three sizes). The windows actually missed by the named rows are about (−6.6 w, +2.4 w) about
|B| − S and, about |B|, (−8.6 w, +12 w) except two places near +1 w and +3 w. Letting S's root in the new row go up to
3.6 w (the most R_B's free end allows) takes the first to (−6.0 w, +2.4 w). Small; it does not close either gap.
