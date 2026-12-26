# Brief: reader B on "the middle from 32 places on" (26 Dec 2026)

**Target** A. **Missing step.** [`notes/proofs/lobster_middle_low.md`](../proofs/lobster_middle_low.md) (Statement M32, one writer) lowers the 1,000 of README §43.2 (Proved) to 32. [Referee A](../../tools/meet/referee/lobster_middle_low_A.md): **stands with repairs**, all to the text. It counts only when you write the clean, corrected proof in one file and your own check passes.

**Task.** Write `notes/proofs/lobster_middle_low_B_26dec.md`: statement, what is used from the [Middle theorem](../proofs/lobster_middle_26dec.md) (Proved) and from [Statement T](../proofs/lobster_anyletters_26dec.md) (Proved), then the changed parts in full. A reader should not have to compare two files line by line: copy a definition or a step from the old proof when the new one leans on it (window, light, heavy, good, the two readings, the nine no-room inequalities). Make every repair of the report's §1.

**Replace computation by argument where it is small.** In this order; stop when the gain is gone.
1. *The five printed sums of §5.* D D′ is already by hand. A A′ and A B′ have short arguments in the report (§5); check them and look for the same for A D′, B B′, B D′. If one resists, print the sum and say so.
2. *Lemma A* is by hand and sharp; keep it so. The report names the only three stretches with b(L) ≥ 8.
3. *The jump table* (3,463 layouts, at most 13 letters): is there one layout for each way the count jumps, chosen by the letters next to the jump?
4. *The end tables.* The four-piece statement asks y for 20 nodes. Which sizes of R does it settle by hand, for H (b(R) ≤ 8 if (S1) stopped the search) and for L? Every size settled so leaves the table. Do not try to do the whole table by hand.

Say plainly what stays machine-only.

**Your own check**, in `notes/proofs/check_lobster_middle_low/`. For the end tables there are now two searches and one checker: `endA_low.cpp`, `check_low.cpp` (writer, changed copies) and [`endown.cpp`](../../tools/meet/referee/work_lobster_middle_low_A/endown.cpp) (referee A, written from the text, no shared code). Write a checker of your own, not a changed copy, that reads the writer's tables (scratch store, `lobster/lob_middle_low32.tar.xz`) and tests every layout and every "no such word". Make it also test that the letters read in F from both ends never meet (the report has the numbers). Then build whole labellings at distance exactly 32 and test them from the definition; aim some at the two steps the writer's tests did not meet: a reading without room, and table H reached through (S1).

**Ends when:** file written and check passes (report: proof complete), or a step fails (which, smallest case).

**Prior hits.** The report; ledger rows 300 to 307 and 317; `src/lobster/low/`; [`check_lobster_middle/`](../proofs/check_lobster_middle/).

**Your own lead (a fifth of the unit).** The report's §6: 32 comes only from three stretches of 7 letters. Without them the room lemma gives 25, and both end tables already close at distance 26 (referee A's program only). Settle the three stretches and 26 is an unrefereed second statement; keep it apart from M32. Or the strip from 5 to 31 (§8 of the writer's file).

**Size.** One session, no helpers. Scratch store allowed (tree names and counters only, nothing personal; `export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`). Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs; never write Proved. Report once, at the end, with send_message to the parent.
