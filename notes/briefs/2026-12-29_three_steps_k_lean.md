# Brief: the eleven-letter theorem in Lean (29 Dec 2026)

**Target.** `notes/proofs/cubic_three_steps_eleven_B.md` (reader B passed): every tree with at most 3 edges per node and a leaf-to-leaf path with every node within 3 steps of it has an α-labelling exactly when it has no parity property and is not one of 5 small trees. No full-fork condition.
**Missing step:** `lean/ThreeSteps` proves the ten-letter version only. **Model: Sonnet**, a swap of table and letter list in a finished proof. About 2 hours.

1. Follow `lean/ThreeSteps/README.md`, section "Another letter list": new table from `src/cubic3/k/rows11.txt.xz`, letter list, the five exceptions, the `hanging` lemmas (`InClass.spine10`, `exists_letter`) for the wider class; `Run`, `Theorem`, `Cert`, `Final` take the new list's name.
2. Keep the class statement honest: remove `FullFork` from the statement; a person should need to read only `InClass`, `ParityProperty`, the listed trees and the final theorem. Keep the ten-letter result as a corollary if that is cheap.
3. Build clean, no `sorry`; report `#print axioms` for the final theorems, the run sizes and times; update the README there. Committed table under 5 MB.
4. Do not change the claims in the repository README, `THREE_STEPS.md` or the ten-letter file.
**Ends if:** a certificate refuses a state (report at once), or the run does not fit the machine (say the size).
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR.
