# Brief: reader B on the full fork (all eleven letters) (29 Dec 2026)

**Target.** `src/cubic3/k/K.md` with referee A's report (`tools/meet/referee/three_steps_k_onA.md`, stands). **Missing step:** the clean proof in one file and B's own check; then the status may become Proved.
**Model: Sonnet**, a new session (neither the author of the page, referee A, nor reader B of the ten letters): the argument is that of the ten-letter theorem, already Proved. About 3 hours.

1. Write `notes/proofs/cubic_three_steps_eleven_B.md`: the ten-letter file `notes/proofs/cubic_three_steps_one_file_B.md` extended to eleven letters, as its own file, readable without any other page. Leave the ten-letter file unchanged.
   The statement has no full-fork condition: every tree with at most 3 edges per node and a leaf-to-leaf path with every node within 3 steps of it has an α-labelling, except five small trees (name them) and the parity trees. One such path is enough.
   Recheck each place where the letter set enters (words, turning, ring join, parity, the cap on node counts and the bound of 22 nodes, since `k` has 8 nodes); state the machine lemmas precisely enough to be programmed from the text alone.
2. **Your own check,** written from your own text before opening any program of the author or of referee A: every row of `src/cubic3/k/rows11.txt.xz` from the definition; your own walk over the eleven letters; your own complete search of the trees of at most 22 nodes; 1,000 whole trees built from the rows with many `k`.
   Any word refused, or any row wrong, ends the unit: report at once. Give a one-command check, no scratch store.
3. **Machine first, then by hand:** say which computations remain machine-only.
4. **Question 6.2, part 1:** only its degree-3 half, only this class; one sentence. Credit by line: the ring step (Younso 2611.01156), antichains (De Wulf et al. 2006), the parity criterion (Brinkmann et al. 2012).
5. A picture of the class (what may hang on a spine node) if the existing one excludes the fork; script in `src/figs/`.
Status line in your file: "Reader B's check: passed / not passed", with commands. Do not write Proved; the helm sets it.
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. A fifth is yours.
