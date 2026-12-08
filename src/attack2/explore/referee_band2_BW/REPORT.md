<!-- Helper hand-back, saved verbatim by the coordinator. -->

VERDICT: no fatal gap found. The statement is true on everything I tested, and the hand argument in REPORT.md §2–§4 is correct as far as I could rederive it. As a self-contained proof for a reader without the code it is not complete: three medium and several low gaps, listed below. None of them breaks the claim. Statements are marked D (derived), A (asserted without derivation) or W (wrong as written).

Setup note: src/attack2/explore/referee_band2_BW/ does not exist, so I had no definitions file. I used the task's definitions (graceful labelling, c at 0, peelable by removable leaves, removable iff the brackets passing over it are exactly the longer ones) and put everything in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/chk/. I edited nothing in the repo and committed nothing.

## 1. Independent checker (tests the statement, not the proof)

Files: chk.cpp, sweep.py and rules.py in that directory.
- **chk.cpp** is a forward DFS over leaf insertions starting from one edge. Each insertion is accepted only if the result is graceful, computed directly from the definition, not via Lemma IC. A state is pruned unless the tree is still a subtree of D. Two exact prunings are used: c's label only grows, so once c is present it sits at 0 and no gap-0 insertion is allowed; and c may be inserted late, as a leaf at gap 0. The search is exhaustive, with a visited-set, and does not reuse band2 code.
- **sweep.py** re-parses each witness. It checks that the tree is exactly D(β; s) with c at 0 and that the labelling is graceful. It then peels the witness to one edge by the removable-leaf definition, by exhaustive DFS rather than greedily.

Results, all witnesses verified:
- β=1, all multisets with k ≤ 6 and sizes ≤ 4: 209 of 209 are YES (4, 14, 34, 69, 125, 209 for k=1..6). Largest n is 32. This takes about 1 s.
- β=1, k ≤ 6, sizes ≤ 5: 461 of 461 YES.
- β=2, k ≤ 5, sizes ≤ 4: all YES.
- The k=7, sizes ≤ 6 sweep timed out, so I did not complete it.
- The checker can say NO. For β=0 it returns NO for (3,3), (3,4), (4,4), (1,1,1,1) and (1,3,3,3). Those fall outside the claim, and I did not cross-check them.

Together with REPORT.md's own sweeps, this independently supports the statement.

## 2. Statement-by-statement (§2–§4 and the §3 plan)

**Two-pointer lemma (§2)**
- Both feed cases, with their two gaps, receivers and r values, are D. I rederived them from Lemma IC: crossing sets are r+1..m+1, the new bracket crosses only the gap on its receiver's side, and relabelling gives the receivers.
- "r never decreases" is D.
- **W/A (low), r=1.** For r=1 the "old label R−1" and "old L+1" receivers are the new point, not an old vertex. README Lemma C states the r=1 exception; §2 does not. r=1 occurs when p=0, i.e. k=1 (one odd arm, or one even arm).
- **A (low).** The lemma says nothing about receiver existence, e.g. q ≥ p+1 so that R exists at the start.

**Band-star invariants (§2)**
- Gap p+1 is usable with r=p+1, L=c and R at top index p+1 (label 2p+1): D.
- "New points land strictly between the blocks, bottom labels never change, top vertices keep order": A. It is true and takes one line. The gap only ever moves over the point just inserted, never over an old vertex, so bottom labels stay and the gap stays ≥ p+1, so c stays at 0.
- **A (medium).** The state (b,t) and the rules H: b±1 and V: t±1 are never derived. Left of the gap read outward there are y new points, then bottom p, p−1, …. Right of the gap there are x new points, then top 1, 2, …. L is the r-th label on the left and R the r-th on the right. This gives b = p+1+y−r and t = r−x. Then H+ (gap g+1) gives y+1 with r fixed, H− (gap g) gives r+1 with y fixed, V− gives r fixed, and V+ gives r+1 and y+1. The ±1 rules follow, but nothing like this is written.
- **W (low).** "Outside the block the pointer points at c or a band leaf" is wrong. For b>p or t≤0 the pointer is on a new point, a leaf of an arm. It is c only at b=0, and b<0 is impossible.
- **A (low).** The safe order of excursions (H+H−, V−V+) matters because the reverse order could ask for a receiver that does not exist. This is not noted. The orders actually used are safe.

**Staircase plan (§3)**
- "Odd arms are turns with odd run, even arms are turns with run 2 or straights" is A. The reason is that an arm's feed count mod 2 equals the net movement of its pointer, excursions contribute even amounts, and a straight label is visited only between two steps of one run. Straight labels can therefore only hold even arms (or centre leaves). This is not stated, nor why runs are capped at 2.
- Rows used, columns used and p = max(rows, cols−1) are consistent with the start state (0, p+1). The cost formula (unfilled straights) + |1−δ+sr−sc| is D given the bookkeeping, since #C − #R = δ.
- **A (medium).** Why every row and column in range is visited, i.e. no skipping, and why any assignment of sizes of the right parity works. The second is fine: run 2 needs s ≥ 2, true for even arms.

**Parity case analysis on (O,E)**
- E=0: cost 1−δ ≤ 1 is D.
- **A (medium).** The "O≥1: free split, sr−sc any value of the right parity, cost ≤ 1" claims are asserted. I checked them by arithmetic. I coded the §3 rules: C positions are the odd ones, the last turn is even with run 0 for E odd and run 2 for E even, and cost is |1−δ+sr−sc|. I enumerated placements for all O, E ≤ 59. Every case has cost ≤ 1 except exactly O=0 with E ≡ 3 (mod 4), which is where the report puts the gadget. That is also true by a short inequality argument (nC, nR ≥ ⌊T/2⌋ plus the slack from O ≥ 1), but the report does not give it. It does not address that the last position's kind is forced when E is even; the check shows this still works.
- O=0: the forced split (sr−sc = ⌈⌉−⌊⌋, δ = x mod 2) and the costs 0, 1, 1 are D. I recomputed them. E ≡ 3 (mod 4) gives cost 2 without the gadget.

**Start gadget**
- Stated structure: first turn even with run 2, straight row 1 held by an even arm F, step V+ to t=p+2, feed G entirely by excursions, step V back.
- The E−1 plan is D. ok(0, E−1) holds for every E ≡ 3 (mod 4) up to 199 in my arithmetic model.
- **A (medium).** The gadget itself is only illustrated by the example (2,2,2) from walkbrute, which is a code result. Nothing shows that F gets 2 leaves from the V+/V− steps and the rest by excursions (fine, since s_F ≥ 2 is even), that top label p+2 exists, or that G at p+2 makes the count consistent. All three are true. The counting that "G costs nothing" is unstated.
- **A (low).** The last-turn overshoot and "straight inside the block" conditions are not written as inequalities.

**Excursions that add leftover leaves**
- Correct in kind, but A as written: the §4 request ("harmless, simulator asserts") is exactly what is missing.

**Small cases**
- All s_i=1 (O=k, E=0): covered, cost 1−δ ≤ 1. D.
- All even, with E ≡ 3 (mod 4) as the exception: covered above.
- Single odd arm with E>0 (O=1): covered by the O≥1 analysis, with my check showing it works. k=1 and k=2 are not treated separately.
- k=1: the plan degenerates to p=0, which is the r=1 case of the lemma. It is a double broom, a caterpillar, so it is trivially buildable by README §15 (iii) and Theorem G. This should be said in one line.
- The final tree being exactly D, with unfed block labels as centre leaves and extra centre leaves above p+1 for β ≥ 2, is A but easy. I confirmed β=2 by the checker for k ≤ 5.

## 3. Summary
- No counterexample to the statement: independent exhaustive/witness search over 461 arm multisets at β=1 and all of k ≤ 5, sizes ≤ 4 at β=2.
- Local lemmas (two-pointer, band-star state) are correct and rederived. The pointer-state invariant (b = p+1+y−r, t = r−x) and the "gap never crosses an old vertex" argument are missing from the text. Add them.
- The plan's parity and capacity analysis is correct, but the O≥1 capacity claims and the gadget need explicit written inequalities. I confirmed them only by arithmetic over O, E ≤ 59 (E up to 199 for the gadget).
- Fix the r=1 statement of the lemma and the "points at c or a band leaf" sentence.
- Status: the claim should not yet be marked **Proved** on the text alone. It can be marked as stated, with an **Observation** (my sweeps) and the argument as a detailed sketch. Once the gaps above are written out it would be provable, and I expect no mathematical obstacle.
