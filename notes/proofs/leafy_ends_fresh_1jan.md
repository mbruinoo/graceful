# Theorem Q (leaves at every end): fresh reader, 1 Jan 2027

**Verdict: holds with these words.** I followed §§1–6 of [`leafy_ends_B.md`](leafy_ends_B.md) line by line and found no step that breaks. No argument is replaced; one case was missing from the list in Lemma 7 and is closed by the page's own method. I set no status word. *(The reader is an AI model. Given: `weave_B.md`, `pendant_B.md` §§0–6. §7 was not read for a verdict. I did not run the page's programs, but I had read its §9, which says what they found.)*

## Words added to the page (marked *fresh reader*)

1. **§1, τ is not in the table.** τ = 867201534 is neither one of the five rows nor an inverse or mirror image of one, yet Lemma 1 and the default rule speak of permutations "from the table". Harmless: it has the sums 4, …, 12 once each, and that is all Lemma 1 uses.
2. **§3, Lemma 7, a missing pair.** Condition 3 allows two missing sums a_l, a_l′ with near marks. Their two edges r then have nearly equal given marks, and the list does not compare them. It can be closed: one exchange meets "r ≠ A" while the other is clean; J_l and J_l′ are never neighbours, so this is possible. Lemma 12 never produces this case (only the edge at q, at most one in a stage, has constant marks).
3. **§3, when the rule really gives "clean".** After a clean cell with equal marks the rule may ask for Lemma 6 instead. Where r ≡ A is needed exactly (given numbers only), or before a demand, one more cell below is used. t/50 cells are still enough.
4. **§3, the carry of G.** "Clean" does not speak of κ_G. With B+H = A+4 in the lower cell it is 0, as the demand s ≠ G needs.

A simplification, also noted there: for all other pairs cleanness is not needed. By Lemma 3 the marks are always the forms of (E) plus known constants.

## What was pressed

**1. Lemmas 2–6.** Lemmas 2, 3 and the inequalities by hand. By program, from the splits alone: Lemma 4, all 177,147 cases, with the page's choice in each; Lemma 5, 37,179 cases; Lemma 6, all page choices, both halves. None wrong.

**2. Lemma 7.**
* *(N)* by hand; r = 2 is no exception (4 J's, 4 spacers).
* *The list of pairs.* All pairs of the 2R·6 = 24r edges, as forms mod 3, for r = 2 to 8. Equal forms occur exactly where the page says: y, m; s and the next B (the last exchange and the first included, as the last G is β); r and its A used as another H. Pairs with only given numbers: a–b, b–b, and a–a, which is item 2 above. Against F: only the given a's and b's.
* *Clean together,* neighbours and cyclic neighbours: by hand, with the carry c. Right; shared z's and w's get the same digit 4 (or 4+c).
* *Given numbers.* The a_l, b_l depend on the random choices of §5 only. Those are made first, so they may be treated as fixed.
* *The page's own rule, run* with 6,000 and 15,000 cells, r = 2 and 3, a's far and a's near: all marks different; the closest two edges differ in 240 and 627 cells.

**3. Lemma 12.** By hand:
* ladders and their ends at U, at T, at q and at new names; the count "too many = too few" in both rows, stage 0 included;
* condition 3 for every kind of pair, with the computed U (each form keeps a T or another U of its row);
* the ways of special nodes: the digit 4 in Γ_M, renaming, Γ_(i′) for two nodes, partners in the fan (4 against 8 in Γ_M);
* the ways of the U's, and the pieces by counting tops.

*Own builder with exact numbers of 116 to 145 digits,* T and U at 0.395–0.445w and steps ≤ 0.02w (nearly the page's sizes): **5 of 5 windows right**, 9 to 20 rows, excesses −1, 0, 1, 2, up to 428,000 edges exchanged. In each stage all edges taken out have different marks, and sums and ends are exact. 2,467 to 7,492 pieces per window were followed whole: trees, right degrees and strands, at most one special node. *Control:* one exchange left out is refused. *Not as on the page:* at each cell a random allowed choice in place of the rule (so that 80 to 100 cells are enough).

**4. Lemmas 8–11 and §6.** (∗), Lemma 9 and its telescoping, and the "room" in Lemma 11 by hand. By program: 6,000 random sets of nodes, with sides and with lost leaves (0 to 1,000 per node), counted up from the numbers themselves: split points, X_M = 0 and last balance right. §6, items 1–9, by hand against W§§6–9: the cut (each part has excess −1), the count mod w (2w+2 edges in a row 5.3, w odd), the sides (odd degree sum 2V−1, lost leaves included), N′ ≥ 3K_m, and lost leaves never in row M. Right.

## Not done

No whole tree was built with Lemma 12 (w is too large), and lost leaves were not put into the window program, only into the count for Lemma 8. The prior-work lines were not checked.

## Programs

In [`check_leafy_ends_fresh/`](check_leafy_ends_fresh/), no code of the page:
`python3 small_fresh.py` (1 s) · `forms_fresh.py` (1 s) · `rows_fresh.py` · `window_fresh.py rule 1 6000` (10 s) · `window_fresh.py win 1 90 1:5 -1:2 -1:3` (1 min; `skip` for `win` is the control) · `win 2 80 2:9 -1:2 -1:3 -1:13` and `win 3 80 1:10 1:11 0:4 -1:2 -1:3 -1:16` (2–3 min each) · `win 4 100 1:6 -1:2 -1:4 0:3` · `win 5 90 1:5 -1:2 -1:3`.
