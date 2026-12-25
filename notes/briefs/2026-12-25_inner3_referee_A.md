# Brief: referee A on INNER3.md (Conjecture H from A′-26 by a direct cut)

**Target served.** Option A, caterpillar line, Conjecture H. **State.** `src/catpos/INNER3.md` (row 267): an
outline that H, as worded ("there is an N"), follows from A′-26 (stands under referee A, reader B running) and N
(Proved) by one direct cut with eight layouts. **Missing step:** nobody has read it; the constants are not derived
line by line; K = 80 is an estimate; the block lemma has one program; layout U is complete only for t = 0, 1.

**Your job: attack.** (1) §§2 to 4 line by line. The writer names the weakest points as the constant K and the sum
argument for layout I. For each claim: holds, holds with this repair, or the smallest counterexample. Say plainly
whether the text is a proof for large n or an outline, and list exactly which lines are missing for it to be one.
(2) Your own program, no shared code (the writer's programs all share `three/block.cpp` and the 25-node tables):
the block lemma over all surroundings in the form the argument needs; layout U for t = 2 to 17 as far as is cheap.
(3) Follow the direct cut literally on adversarial families at 120 to 3,000 nodes (poor first two thirds and rich
last third; nearly all-leafed; many side switches; v in the first or last few steps; leaves of the first and last
step); remember the 8/25 version failed only above a thousand nodes. Build and test labellings from the definition.
(4) The 42 middle pairs near n/5 of THREE.md, one by one. (5) Verdict.

**Ends the attempt if:** a family persisting with n that no layout of the eight reaches at slope 0.26 (complete
search), or a line of §§2 to 4 that is false with no local repair.
**Search done.** `INNER2.md`, `THREE.md`, `INNER3.md`, `SLOPE.md`, `inner_A.md`, `slope_A.md`, rows 255 to 267.
No novelty claim. **Own lead.** A fifth (a better constant, so that the start drops from about 112,000 towards
the 90 to 120 the tests suggest). **Size.** One usage window, at most 3 subagents; at the limit stop and report.
Output `tools/meet/referee/inner3_A.md`, programs `inner3_A/`. Scratch store allowed (tree names and counters
only, nothing personal). No sum masks or packed words above 64.
