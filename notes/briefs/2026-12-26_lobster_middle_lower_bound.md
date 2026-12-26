# Brief: lower the 1,000 in the Middle theorem (26 Dec 2026)

**Target** A. **Missing step.** README 43.2 (Proved) needs both spine ends at least 1,000 places from every extreme. Two unrefereed leads say less: 250 (referee A, row 305) and 125 (reader B, row 306: the same end table passes; 69,552 labellings at distance 125, 0 wrong). The last referee saw 175 failures of condition 4 at distance 125, all with R larger than section 6 allows (row 307). Samples at 40 to 100 nodes show no bound at all outside the corners (rows 297, 301). Statement T covers min(p,q) ≤ 4.

**Task.** Push the bound as low as the method allows and write it as a statement with a proof in the house format: a new file `notes/proofs/lobster_middle_low.md` that cites `notes/proofs/lobster_middle_26dec.md` for everything unchanged and writes out only what changes. Aim: the strip between 5 and the new bound as thin as possible; ideally meet T, so that with the corners and the parity exclusions the picture is complete for irregular words. Also take the regular stretches of 6 to 9 letters (11 windows) if it comes cheaply. Where a computation is small, replace it with a written argument, and say which remain machine-only. Two separate programs for every computation the statement rests on.

**Ends when:** a statement with the lowest bound you can argue in full, ready for referee A; or the reason the method stops at some bound (smallest failing case).

**Gear (trial agreed with the author, 26 Dec).** Report ONCE, at the end, with send_message to the parent: no interim notes unless a Proved result is found faulty. When you are done, write the referee brief yourself as `notes/briefs/2026-12-26_lobster_middle_low_referee_A.md` (weak places first) so the helm can launch it without a further round.

**Prior hits.** Rows 300 to 307; `tools/meet/referee/lobster_middle_A.md`, `lobster_middle_onB.md`; `src/lobster/middle/MIDDLE.md`.

**Size.** One session, at most 2 helpers. Scratch store allowed (tree names and counters only, nothing personal; export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app). Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs; never write Proved.
