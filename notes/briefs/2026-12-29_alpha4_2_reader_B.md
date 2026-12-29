# Brief: reader B on the 4-edge lobsters, letters 0123abcde (29 Dec 2026)

**Target.** `src/lobster/ALPHA4_2.md` and `ALPHA4_3.md` with referee A's report (`tools/meet/referee/alpha4_2_onA.md`, stands). **Missing step:** the clean proof in one file and B's own check; then the status may become Proved.
**Model: Sonnet**, a new session (not an author of these pages, not referee A): the argument is that of README §43.6, and A found no gap. About 3 hours.

1. Write `notes/proofs/lobster_deg4_nine_letters_B.md`: the §43.6 proof file `notes/proofs/lobster_deg4_one_file_B.md` extended to the letters `0123abcde`, as its own file, readable without any other page; leave the old file unchanged.
   The statement as referee A gives it: the class in ordinary words; an α-labelling exactly when the tree has no parity property and is not one of **30 trees of 8 to 15 nodes** (listed or pictured). Recheck each place where the letter set enters (words, joins with `d` + `c` = `3`, parity, the bound of 27 nodes).
2. **Your own check,** written from your own text before opening any program of the authors or of referee A (A wrote his walk after reading the author's; yours should not): every row of `src/lobster/deg4/auto3/rows_0123abcde.txt.xz` from the definition; your own walk; your own complete search of the words to 27 nodes, giving the 30; 1,000 whole trees built from the rows.
   Do not quote a state count as fixed if it depends on threads. Any word refused or row wrong ends the unit: report at once. Give a one-command check.
3. **Machine first, then by hand:** say which computations remain machine-only.
4. **Question 6.2, part 1,** maximum degree 4, this class only: one sentence (from 16 nodes on). Credit by line: the ring step (Younso 2611.01156), the shared-node join (idea: sparklesviii23), antichains (De Wulf et al. 2006), the parity criterion (Brinkmann et al. 2012).
5. A picture of the 30 exceptions and of what may hang on a spine node; scripts in `src/figs/`.
Status line in your file: "Reader B's check: passed / not passed", with commands. Do not write Proved; the helm sets it.
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. A fifth is yours.
