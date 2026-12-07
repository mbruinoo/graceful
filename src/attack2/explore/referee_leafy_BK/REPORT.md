<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BK: report on src/attack2/explore/leafy/REPORT.md (statements marked "Proved, awaiting referees")

VERDICT
Every statement is correct apart from two edge-case gaps, and both have one-line wording fixes. Neither affects the main results.
- **ST, as worded, is false when v is the vertex that receives the new leaf.** Smallest counterexample: n = 4, in the report's own worked example. Hypothesis to add: "v is not the receiver". All downstream uses are unaffected.
- **The twin lemma clause "every previously removable leaf is still removable" fails at m = 1 (n = 2).** This also breaks the proof of Theorem G, but not its conclusion, for the single-edge seed. Hypothesis to add: "m ≥ 2".

Several proof steps are compressed, and one claim is asserted without a step. I filled each in by hand (details below). No other gaps, off-by-ones or missed cases were found.

1. LEMMA IC: NO GAP FOUND. Two wording notes.
I re-derived it. Write C for the set of brackets crossing gap g, and N for the lengths in {1..m} not in C. The new placement is graceful iff N ∪ (C+1) ∪ {r} = {1..m+1} with no repeats.
- If C is non-empty, min C can only be supplied by r. If x is in C and x < m, then x+1 must be in C, or it is counted twice. So C = {r..m}.
- Conversely, C = {r..m} gives the count directly.
- C is empty only at g = 0 and g = m+1, because the tree is connected, so every interior gap is crossed.
- The new other endpoint g−r or g+r (new labels) is old g−r or old g+r−1. The two choices never coincide, since 2r ≠ 1.

Note (a): step 2 of the proof derives the "if" direction from LR read backwards. LR assumes the bigger placement is already graceful, so the "if" direction needs the direct count above. One sentence would fix it.

Part (i): exact. Gap 0 only receives at old m; gap m+1 only at old 0.

Part (ii): an all-crossing gap g is the α condition with k = g−1. The receivers are exactly the two ends of bracket 1. Checked.

Part (iii), every gap usable iff nested chain: correct (upper-interval crossing sets iff each bracket's gap set lies inside the next one's).
- End insertions keep a chain, because the new bracket [0, m+1] contains everything. The proof does not say this.
- Step 6 needs m ≥ 2, and that removal keeps the chain (removal at an end preserves containment). Both are implicit.
- The count 2^(m−1) also needs injectivity. For m ≥ 2, the last insertion is read off from which end of bracket m lies outside bracket m−1. This is implicit too.

Caterpillar invariant, step 7: correct. Write the path as (…, x, y) with {x, y} = {label 0, label m} and y a leaf. Adding at y extends the path. Adding at x replaces y. Either way the new edge is the new longest bracket.

Step 8: correct but terse. Repeatedly add at the penultimate end to give v_i its leaves, then add v_{i+1}. Adding at the leaf end advances the spine.

Note (b): "every leaf in these placements is removable" is stated but has no step. Proof: a leaf v is an endpoint of bracket r and of no other bracket. Every longer bracket contains bracket r, so it passes strictly over v. Every shorter bracket lies inside [a_r, b_r] and avoids v, so it does not pass over v. Checked by machine.

Worked example: the table is correct. Side remark: (gap 0, old 3) and (gap 1, old 3) give the identical placement, and so do (gap 2, old 1) and (gap 3, old 1). Twins are interchangeable. So the 6 catalogue insertions give 4 distinct placements. This is not an error.

2. ST: GAP. The statement must exclude the case where v is the receiving vertex.
Counterexample: the IC worked example, edges 1–2, 1–3, 0–3.
- v = 2 is a removable leaf with r = 1.
- Insert at gap 2 (the α gap), hanging on old 2, so s = 1.
- The new bracket ends at v, so it does not pass strictly over v, and r < s is false. ST therefore predicts that v stays removable.
- But v now has degree 2: the result is [(2,3),(1,3),(1,4),(0,4)].

In general ST fails exactly when v is the receiver and r ≥ s. Counts of such cases: 125,622 at n = 12, and 6,862 in total for n ≤ 10. With "v ≠ receiver (v stays a leaf)" added, I found zero failures for n ≤ 12 (8,721,686 cases at n = 12). The proof's bookkeeping assumes v stays a leaf.

Downstream impact:
- End-insertion corollary: none. It excludes labels 0 and m, which are the receivers.
- Twin lemma: none for m ≥ 2. The receiver u is a leaf only when the tree is K2.

3. GP: NO GAP FOUND. Wording notes only.
The bookkeeping is right: for r ≥ s the new bracket must not cross unless s = r; for r < s it must cross.
- The statement does not say which new gap is "the gap" when the old gap is the insertion gap itself. That gap splits into two. Both stay usable, with lengths s and s+1, and there s = r, so the statement holds under either reading. My code checks both halves.
- r may change: to r+1 when s ≤ r. "Stays usable" does not promise the same r.

End-insertion corollary: correct.
- The new bracket [0, m+1] passes strictly over every old vertex except the receiver.
- The length r of each usable interior gap is preserved, and the old receivers persist.
- But "with the same receiving vertex" should read "old receivers persist". A new receiver can appear: the new end vertex. This happens in 8,470 cases for n ≤ 10. Smallest: edges 0–1, 0–2, then a top insertion; old gap 2 had receiver set {0}, and the new set is {0, 3}.

4. TWIN LEMMA: GAP AT m = 1. Add the hypothesis m ≥ 2.
- The insertion part holds for all m. The crossing set is over(ℓ) ∪ {r} = {r..m}, so s = r and the receiver g+r−1 is u.
- "Both twins removable" holds for all m.
- At m = 1 (edge 0–1, ℓ = 0, u = 1), u was itself a removable leaf. After the twin it is the centre of a path of three vertices, so "every previously removable leaf is still removable" fails.
- For m ≥ 2, u is not a leaf, and the ST argument goes through. The new bracket passes strictly over exactly the same old vertices as ℓ's bracket. Distinct removable leaves have distinct lengths, so r_v ≠ r.

Checked: 1,037,722 twin cases at n = 12, zero failures with m > 1. The only failure for n ≤ 12 is the m = 1 case.

5. RECEIVERS (item 4): NO GAP FOUND.
- Label 0 and label m receive by (i).
- A neighbour of a removable leaf receives by the twin insertion. That part is valid even at m = 1.
- Verified on every placement, not only buildable ones, for n ≤ 12: zero failures.

All four rows of the sharpness table were recomputed. Each placement is graceful and buildable, the vertex is in the stated class, and it cannot receive.
- My code found the same smallest n for every class: 4, 5, 6, 6.
- For the NB class at n = 6 it lists a different first example, [(1,2),(3,5),(1,4),(1,5),(0,5)] with vertex 1. The report's example is also valid.

Percentages for the non-guaranteed classes among buildable placements at n = 13:
- removable leaf: 14.4%
- other leaf: 16.1%
- neighbour of 0 or m: 49.3%
- other internal vertex: 37.0%

So "14–49%" is confirmed. The per-class counts for n = 4…12 match recv.out exactly.

6. THEOREM G: CONCLUSION HOLDS. The proof has a gap for the single-edge seed (m = 1). Add "m ≥ 2" or treat K2 separately.
- Twin gaps are always interior: gap ℓ+1 or ℓ, both in 1..m. So z stays at label 0.
- The twin lemma (m ≥ 2) keeps every removable leaf, so the twins can be added in any amounts.
- The caterpillar is then grown by alternating end insertions. Put z's leaves and v1 on top, attached to label 0. Then v1's leaves and v2 at gap 0, attached to the top, and so on. Every inserted leaf is removable, so the result is buildable.

For the K2 seed with extra leaves at both ends: after the first twin, the other end vertex has no removable leaf neighbour, so "add the twins first" cannot proceed. The conclusion still holds, because the resulting trees are caterpillars and covered by 1(iii).

Wording: "The family is beyond caterpillars: W(P) does not always lie on one path" is a non sequitur. K alone (no extras) can already be a non-caterpillar, e.g. the graft example's seed. The W-off-path count itself is right: 2 buildable placements at n = 9 and 10 at n = 10, none for n ≤ 8.

Graft example: every step reproduces exactly (edges, removable leaves, W, buildable, not a caterpillar). The ends.out figure is confirmed: 1,493 of 1,842 rooted trees at n = 11 sit at an end of some buildable placement. 1,842 is the number of rooted trees on 11 vertices.

CHECKS RUN
All code is mine and new, in /home/user/graceful/src/attack2/explore/referee_leafy_BK/. None of the helper's code is reused.

Files:
- bk_lib.py: enumeration, brute-force insertion and deletion, LR, catalogue, α, chain, canonical forms.
- check_ic.py, check_G.py, check_examples.py, check_ends.py.
- bk_check.cpp and bk_count.cpp.

Outputs: check_ic_10.out, check_G_10.out, bk_check_12_14.out. The compiled binaries bk_check and bk_count are in the directory and should not be committed. Nothing was committed.

1. `python3 check_ic.py 10` (35 s): every placement for n ≤ 10. IC is checked against brute force over every (gap, old vertex) pair; also (i), (ii) α both ways, (iii) chain iff all gaps usable, chain count, chains equal the end-insertion closure, chain trees equal all caterpillars, every chain leaf removable, ST, GP (split gap included), the END corollary, twins, receivers, and LR against brute deletion.
   - Placements: 1, 2, 4, 12, 40, 164, 752, 4,020, 23,576.
   - Chains: 2^(m−1). Caterpillar classes: 1, 1, 2, 3, 6, 10, 20, 36, 72.
   - Failures: only `ST-receiver` (6,862) and `twin-others(v=u)` (2, at n = 2).
2. `./bk_check 12 14` (78 s): the same lemma checks in C++ for every placement with n ≤ 12 (1,112,032 at n = 12), plus buildable placements by forward closure for n ≤ 14.
   - IC, α, chain, GP (46,781,066 cases at n = 12), receivers: 0 failures.
   - ST failures occur only when v is the receiver.
   - Twin failures occur only at m = 1.
   - Buildable placements: 4, 10, 26, 76, 224, 694, 2,148, 6,826, 21,580, 69,270, 221,404 for n = 4…14. This matches the report and recv.out.
3. `./bk_count 13`: 8,733,628 placements at n = 13, as in the report.
4. `python3 check_G.py 10 7`:
   - Buildable sets from closure agree with greedy removal for n ≤ 9.
   - Receiver classes match.
   - W off a path first appears at n = 9.
   - Theorem G: 10,081 cases (seeds n ≤ 7; extra leaves 0–2 per vertex of W; every caterpillar at z; targets n ≤ 10). Every target tree is in the buildable set. The proof's literal procedure builds the right tree in all cases except 284 with a K2 seed.
5. `python3 check_examples.py`: the IC table, the four receiver rows and every graft-example step, with buildability by exhaustive removal search (no diamond lemma).
6. `python3 check_ends.py 11`: 1,842 rooted trees and 1,493 at an end, as in the report.

Not rechecked: items 6–7 (leafy-family scans and dead ends), which were outside my brief, and the n = 13 ST/GP case counts in the report's checks section. My counting convention differs (I include receiver cases), so those totals are not directly comparable.
