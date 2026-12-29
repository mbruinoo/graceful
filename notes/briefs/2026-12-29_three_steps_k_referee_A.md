# Brief: referee A on the full fork (all cubic trees within 3 steps of a spine) (29 Dec 2026)

**Target.** `src/cubic3/k/K.md`: every tree with at most 3 edges per node and a leaf-to-leaf path with every node within 3 steps of it has an α-labelling except the five small lobsters and the parity trees.
This removes the one exception of README §43.7 (no full two-level fork on the spine). **Missing step:** nobody but its author has read it.
**Model: Sonnet**, a new session. About 3 hours. What is new against the ten-letter theorem (Proved, `notes/proofs/cubic_three_steps_one_file_B.md`, `tools/meet/referee/three_steps_onA.md`): one letter `k` (8 nodes) and a new table, `src/cubic3/k/rows11.txt.xz` (17,610 rows).

Write your list of expected weak places first. **Write your own programs from the text before opening any program in `src/cubic3/`** (the ten-letter referee's programs in `tools/meet/referee/work_three_steps_A/` are likewise not to be opened until yours have run).
1. **What `k` changes.** Words and node counts with eleven letters; turning round and the ring join for `k`; the parity family (does `k` add or remove a parity tree?); the threshold 22 for small trees (is it still right when the letter has 8 nodes? the state caps the count at 22).
2. **Every row** of `rows11.txt.xz` from the definition, your own reader.
3. **Your own walk** over all eleven letters, with the dropping rule checked against the proof file; the empty set followed. Turn the parity excuse off and see that only parity words are refused.
4. **Small trees:** your own complete search of every tree of the class to 22 nodes, or as far as two hours allow, saying how far; confirm the exceptions are exactly the five and the parity trees.
5. 1,000 whole trees built by your program, weighted to words with many `k`, 23 to 1,000 nodes, tested from the definition.
6. Wording: does the page's statement (no full-fork condition) say exactly what is proved, including which spine? Question 6.2.1: the degree-3 half only, for this class. A short prior-work search (30 minutes).
Report in `tools/meet/referee/three_steps_k_onA.md`: verdict first (stands / stands with repairs / gap), then each point with what was checked and what was not; what remains machine-only. Repairs of wording may be made in K.md; a gap is described, not repaired.
**Ends if:** a counterexample or an unsafe drop: report at once. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never write Proved. A fifth is yours.
