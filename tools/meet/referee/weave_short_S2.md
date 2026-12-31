# Referee S2: Theorem 9, the argument (WEAVE_SHORT.md §§1–5)

31 Dec 2026 · [brief](../../../notes/briefs/2026-12-31_weave_short_referees.md) · page [`WEAVE_SHORT.md`](../../../src/blurred/WEAVE_SHORT.md) on top of [`WEAVE.md`](../../../src/blurred/WEAVE.md) · programs [`forms.py`](work_weave_short/S2/forms.py), [`interval.py`](work_weave_short/S2/interval.py)

## Verdict

**The argument for Theorem 9 stands, once two places in §4 are corrected.** I found no set F for which the three stages cannot be made. Neither correction changes the construction.

1. **One step is false as written:** the interval length 3^(k−7) in §4. It must depend on F. The mend is one line (mine, below).
2. **One justification has a wrong sign:** the list of forms in "General position". The conclusion is right; the reason given is not the one needed. The mend is mine, by hand, and checked by program.

This rests on Lemma 10, items 1–4 (the machine part). I read that program and its use at the end, but did not write a second one; that is S1's part. I also take Theorem 8 as it stands after referee A2.

## Must be corrected

**C1. "Let all positions vary in intervals of length 3^(k−7) … the shares change by little (w large)."** Fails for large F. The interval is the fixed share 1/2187 of w, however large w is, and the three computed positions add up many of them: ℓ moves by Σ|deg−2|·w/2187, one U₁ by about (|X|+2|T₁|)·w/2187, one T₂ by more.

*Example:* one branch node of degree d in X, its d−1 leaves as single clusters in Y. In 400 random choices each, the computed leaf (wanted at 0.1w) lies

| d | between | outside [0, w) |
|---|---|---|
| 50 | 0.087 and 0.113 | never |
| 440 | 0.001 and 0.202 | never |
| 1000 | −0.13 and 0.33 | 31% |
| 3000 | −0.59 and 0.79 | 42% |

I give the first tested d that failed, not the smallest possible one. The writer's program has at most 31 cluster nodes and degree ≤ 6, so it could not show this.

*Mend (mine).* Use intervals of length 3^(k−c), with c = c(F) so large that 3^(−c)·(sum of the absolute values of all coefficients in (E), (E1), (E2), after inserting the computed ones) < 1/1000. The slack to be respected is about 0.01 (T₁ at 0.3 against 0.29; U₁ ≤ 0.8 against 0.81; |ρ| < 0.09 against 0.1). Then replace "seven highest digits" by "c highest digits" in Lemma 10′ and in "General position". Only finitely many F occur for a given κ, so one c serves all, and t → ∞ still gives any number of random windows. Nothing else uses the 7.

**C2. The sign in "General position".** At a marked digit y = x+1, so x+y−1 = 2x = **−x** (mod 3): digits 0, 1, 2 of x give 0, 2, 1 in (sum − q). So the mark of a sum s is *minus* the marked digits of s−q. Two sums are therefore compared by their difference, as the page says. But a sum x+y and an edge at x″ have the same mark when **x+y+x″** fits, not when x+y−x″ does. The page lists "differences of x+y and one position" and says that only differences of two cluster sums could be a multiple of (E). Neither covers the form that occurs, which has three coefficients of the *same* sign.

*Why it is still right (mine).* Could x+y+x″ be a multiple of (E) mod 3? Then (E) would have exactly three coefficients that are not 0 mod 3, all equal. Let the branch nodes have Σ(deg−2) = c; there are c+1 leaves, each with coefficient −1.
* Two leaves: one branch node, of degree 3, coefficient +1. Signs mixed, so no.
* Three leaves: one branch node of degree 4 (coefficient 2 = −1, so four coefficients), or two of degree 3 (five). No.
* Four or more leaves: at least four coefficients. No.

If x″ = x, the form is 2x+y, two coefficients: no. If x or y is a T or U, use that (E1), (E2) have at least five of these.
*The margin is small:* for one branch node of degree 4 or 5, (E) is four coefficients of one sign. A form with four equal signs would be in danger; none occurs.

Forms used in the proof but not on the page's list, all harmless:
* 2x⁺+x and x⁺+2x (a moved edge against the edge at one of its own ends);
* sums with two θ-values, θ₂⁻¹(t)+θ₂(u), for the left-over U₁ and T₂ in stage 2. The sentence "one of the two is always a T or U" has to be read as "belongs to";
* 2p, for the edges moved to −1, …, −β in stage 3, and 2t, for the edge moved to q in stage 1;
* y+y′ and y−y′ for the row-0 numbers in "Pieces".

*Check by program.* [`forms.py`](work_weave_short/S2/forms.py), written from the text, carries out all moves of the three stages with symbols. It compares every two marks (edges taken out, protected edges, all b_i) and every two row-0 numbers of "Pieces" (difference and sum), and tests each form against all 27 combinations of (E), (E1), (E2) mod 3. **2,262 cases, 39.8 million forms, none bad.** The cases are stars and single clusters with branch degree 3 to 11, and random sets of 1 to 5 clusters with degrees ≤ 9, either side as X. The numbers of moves came out even every time.

## The points of the brief

**Lemma 10′: independence.** Right.
* *Two free numbers in each step.* The start g₁ is independent of everything else, so each g_i, being g₁ plus a sum of steps, is uniform below the top digits. Each step also has a fresh intermediate number, since every way a → b has at least two steps. The third number is random or 1 1 … 1, up to a bounded number of lowest digits.
* *Marks of g_i and g_j.* Their difference is a run of steps. With the overlapping pairs, every run that is neither the whole nor a single step contains half of some pair. I checked this order for 1 to 39 steps. The whole run is g₁ itself, used once.
* *Partial sums.* Steps ≤ w/5 with total 0 can be ordered as claimed. At most two small pairs are open at a time, so g and h stay well inside [2w/3, 4w/3). From a = 3q+β the first intermediate at 1.3w is below 13w/9, and from a = q the first at 0.6w is above 5w/9.
* *All marks at the same time.* This works if the list for **every** use of Lemma 10 contains from the start the marks of all b_i, all intermediate numbers, all g_i, all edges taken out and all protected edges, and then grows by the edges chosen earlier. This is possible because those numbers are fixed before the first exchange. *The page should say so.*
* *Between stages.* The marks of different stages need not differ. What is shared are the positions, and these are covered by the program check above.

**A bounded number of changes.** Right. |T₁| and |U₂| depend on F only. Each way a → b has a bounded number of steps, and each use of Lemma 10 changes six edges. So the list, and with it the 4B+12 windows needed, is bounded while t grows.

**Counts and equations.** I derived (E1), (E2), (E) and the numbers of edges again; all agree. With |U₁| = |X|+|T₁|−1 exactly δ = Σ_Y dD of the U₁ and δ of the T₂ are left over. |T₁| ≥ β+|X|+5 and |U₂| ≥ |Y|+β+ends+5 are enough. U₁ lies between 0.3 and 0.8 because every x has share between 0.5 and 0.8. All places in §4 satisfy (E) in the four cases. T₂ is not too small when Y has nodes with dD = 0, since |T₂| ≥ |U₂|−|Y|.

**Pieces.** Right.
* Two strands meet only in U₁ and U₂. The nodes of Y have only cluster edges upwards, those of X have none, and stage 3 joins nothing.
* The row-0 numbers above all U₁ and U₂ are pairwise different and in different arcs. So these joins form a matching on the arcs: no cycle, and each joins two different arcs.
* An exchange takes out base edges only, so added edges (cluster edges, moved edges) are never touched, and the protected base edges stay. **§8, question 4:** no. For an upper neighbour x of a U₂, the edge x–p is either a protected base edge or an added edge, and the base edge of x in stage 1 is protected too.
* An added edge can never double an existing one at the end, since every sum occurs once.
* The number w−1, which does not exist in row 0, is not touched: its only base edge has mark 1 1 … 1, which is on the list.

**§1, the scale.** The order is right: κ_j → finitely many F → w → K, upper parts, B → Φ(κ_j). Lengths exactly at a bound are covered (short: ≤ κ_j, long: > Φ(κ_j)). One should add that Φ(κ) ≥ κ may be assumed. Clusters with up to 2Lκ edges only make F larger. *A part whose F is one leaf:* right, and both parts cannot be of this kind when L ≥ 3. *out(D) = 2:* right; the two long stretches lead to different clusters, and both may leave from one node.

**§5, Theorem 8 with clusters.** I went through W§5, W§6 and W§10 looking for uses of "one node in one row". There is none that matters.
* Lengths: strands of a cluster start in row 1 or 2. That is a bounded error, and its parity is right because the sides are right.
* W§10 needs one strand at each end of each long stretch, one piece for each special node, and enough arcs. Lemma 11 gives this. A piece with several strands was already allowed (branch nodes).
* Rows 3.1 and 3.2, and Lemma 3 of WEAVE.md, are not used any more; the rows 3.3 come after row 3, which is in balance.
* Turned-over part: its last row can be put on the side that fits by exchanging both sides for all of F₂. The parity count then holds: the degrees of *all* nodes of F₂, also those of degree 2, add up to 2|F₂|−1, so the number of odd ones is odd.

## Smaller points

* Lemma 11, "w large enough, depending on F": the size also depends on c(F) from C1.
* The program leaves out the small pairs of Lemma 10′. This is said on the page and does no harm.
* All tests of the writer have degree ≤ 6. A test with one branch node of degree 1000 or more would show C1, and would test the mend.

## What I did not do

No second program for Lemma 10 and no end-to-end build (S1). No check of prior work (S3). I did not look for a hand argument for Lemma 10.
