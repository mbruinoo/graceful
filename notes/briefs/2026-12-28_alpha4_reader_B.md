# Brief: reader B on ALPHA4 (degree-4 lobsters, letters 012abcde) (28 Dec 2026)

**Target.** `src/lobster/ALPHA4.md` with referee A's report (`tools/meet/referee/alpha4_onA.md`, stands). **Missing step:** the clean proof in one file and B's own check; then the status may become Proved.
**Model: Sonnet**, a new session (neither the author of the page nor referee A): the argument is short, and A's program pass found no gap. About 4 hours.

1. Write `notes/proofs/lobster_deg4_one_file_B.md`, readable without any other page: definitions, the statement in ordinary words (class; parity property written out; the 24 trees listed or pictured, not the 201), the word description, the joins with
   their proofs, the parity obstruction, the state and the dropping rule with its exact conditions (n' at least n; parity kind) proved, then "every word is accepted" as one machine lemma stated precisely, then the conclusion. Colours, places and counts defined once.
   State what the lemma's finite check consists of, so that a reader could program it from the text alone.
2. **Your own check.** From your own text only, before opening any program of the author or of A: check every row of A's 1,943,698-row file from the definition; your own walk for `012abcde`; the words to 27 nodes and the 24 trees by a complete search of your own.
   Any word refused, or any row wrong, ends the unit: report at once.
3. **Machine first, then by hand.** Can part be done by hand? Try the smallest: `abcde` with branches of one kind only, or bare and single-leaf nodes. Can the table be cut (greedy: drop the rows the walk never needs; try at most 10, 8 letters, or only rows ending on places 0 to 3)? The
   smallest table that still accepts everything is worth an hour: a table of thousands could be printed or read by a proof assistant. Say which computations remain machine-only.
4. **Compare with Question 6.2, part 1** (quoted in A's report): one sentence on what is answered, no more. Credit by line: the ring step (Younso 2611.01156), the shared-node join (idea: sparklesviii23), antichains (De Wulf et al. 2006), the parity criterion (Brinkmann et al. 2012).
5. A picture: the class drawn (what may hang on a spine node), and the 24 exceptions on one sheet; scripts in `src/figs/`.
Another unit is extending this to all 15 letters: write the proof so that only the letter set, the table and the exception list would change.
Status line in your file: "Reader B's check: passed / not passed", with commands. Do not write Proved; the helm sets it.
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; rows in the scratch store (never print the token). A fifth is yours.
