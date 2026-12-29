# Brief: reader B on THREE_STEPS (cubic trees within 3 steps of a spine, ten letters) (29 Dec 2026)

**Target.** `src/cubic3/THREE_STEPS.md` with referee A's report (`tools/meet/referee/three_steps_onA.md`, stands with repairs). **Missing step:** the clean proof in one file and B's own check; then the status may become Proved.
**Model: Sonnet**, a new session (neither the author of the page nor referee A): the argument is that of README §43.6, and A's program pass found no gap. About 4 hours.

1. Write `notes/proofs/cubic_three_steps_one_file_B.md`, readable without any other page: definitions; the statement in ordinary words (the class, the excluded full fork, the parity trees, the five small trees listed or pictured); the word description with the eleven letters;
   the ring join, turning round, cap and far leaf, each with its proof; the parity obstruction; the state and the dropping rule with its exact conditions proved; then "every word is accepted" as one machine lemma stated precisely, and the trees of at most 22 nodes as a second; then the conclusion.
   State what each finite check consists of, so that a reader could program it from the text alone.
2. **Your own check.** From your own text only, before opening any program of the author or of A: check every row from the definition (scratch store `cubic3/three_steps_rows_29dec.txt.xz`); your own walk over `eabcdfghij`; your own complete search of the trees of at most 22 nodes.
   Any word refused, or any row wrong, ends the unit: report at once.
3. **Machine first, then by hand.** Try the small letter sets by hand. Try to cut the table by growing from a small base (method: `src/lobster/deg4/small/`): a table small enough to commit is worth two hours; give it a one-command check. Say which computations remain machine-only.
   Another unit is working on the full fork and on a small table in `src/cubic3/k/`: use it if it is there and passes your own check.
4. **Compare with Question 6.2, part 1** (quoted on the page): only its degree-3 half, only this class; one sentence. Credit by line: the ring step (Younso 2611.01156), antichains (De Wulf et al. 2006), the parity criterion (Brinkmann et al. 2012).
5. A picture if the page's does not serve: what may hang on a spine node, and the excluded fork; script in `src/figs/`.
Another unit may add the eleventh letter: write the proof so that only the letter set, the table and the exception list would change.
Status line in your file: "Reader B's check: passed / not passed", with commands. Do not write Proved; the helm sets it.
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; rows in the scratch store (never print the token). A fifth is yours.
