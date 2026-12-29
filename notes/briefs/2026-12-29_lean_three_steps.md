# Brief: Lean, third unit: three steps from the spine (29 Dec 2026)

**Target.** README §43.7 in Lean as a sentence about trees, no `sorry`: at most 3 edges per node, a leaf-to-leaf path with every node within 3 steps and no full two-level fork on it: an α-labelling iff not the parity property and not isomorphic to one of five trees.
**State.** `lean/Lobster4/` (rows 368, 369): the same proof for §43.6, letter list a parameter up to table and walks. Proof to follow: `notes/proofs/cubic_three_steps_one_file_B.md`; table `src/cubic3/k/rows10.txt.xz` (11,610 rows, 246,200 states; the §43.6 long certificate had 160,859).
**Missing step.** Branches one level deeper (`Br` recursive, or a tree type), then everything downstream; only the ring join is needed. New folder `lean/ThreeSteps/` (or a general `lean/Spine/` that both use, if that is no more work); do not break `Lobster4`. **Take the letter list as a parameter**: the eleventh letter `k` may follow (`src/cubic3/K.md`) and should then cost a table swap.
**Model: Sonnet**, the session that did row 369 if it has room, else new. About 5 hours. **Ends the attempt if:** the deeper branches need a rewrite of more than half the files: leave a plan with the lemmas numbered.
On the page: axioms, build time, what a person must read, what is not in Lean. A fifth is yours.
Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR.
