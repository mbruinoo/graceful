# Brief: referee A on "the middle from 32 places on" (26 Dec 2026)

**Target** A. **Missing step.** [`notes/proofs/lobster_middle_low.md`](../proofs/lobster_middle_low.md) lowers the 1,000 of README §43.2 (Proved) to 32 (21 and 16 if both spine ends are on one side). It cites the Proved file for everything unchanged and writes out only what changes. One writer, no second reader yet. Attack the changes; do not redo the old proof.

**Weak places, worst first.**
1. **End statement L (new, §6): the light window near the end.** Nobody but the writer has seen it. Are its hypotheses exactly what (S2) of §3 gives? In particular: the range db = 0, −1, …, 1 − b(R); "all later windows are light"; ends of the word without a window (C1). Does the program throw away as "no such word" only what these hypotheses forbid?
2. **The least sizes in both tables.** p, q ≥ 32, a(F) ≥ 33 − da − a(R), b(F) ≥ 33 − db − b(R). With F this short: can letters read "just before W" (at most 6) and "after the beginning of w" collide in a way that makes a layout wrong? The text says overlapping readings are harmless because true sizes are never negative. Try to break that sentence on short words (130 to 140 nodes, distance exactly 32).
3. **Both programs are changed copies by the same hand.** `endA_low.cpp` (from referee A's `endA.cpp`) and `check_low.cpp` (from reader B's `check.cpp`). Diff them against the originals. If a common misreading is possible, it sits in the few changed lines. Best answer: your own third program for a sample of start cases, or for all of L with R up to 12.
4. **§3, the one stop condition.** "Usable" now means b(w_i) ≥ q + 1, window exists, 19 nodes follow. Check that i\* ≥ 22, that nothing is lost between (S1) and (S2), and that in (S1) no window after i\* is heavy.
5. **Lemma A** (b(L) ≤ 9): it uses part (b) of the proof of Lemma 2 for the letters strictly between i and i\*. Test it by brute force on words.
6. **§5, room lemma.** The case D D′ by hand, the five other sums in `room_low.py` (add them up with your own few lines), and the order of the pieces with the new numbers (24 against 19). C = 31 is reached by the linear program, so there is no slack: 32 is the first value that works.
7. **§1.** q = p + 1 from distance 21: the jump table has long pieces with at least p − 4 and A − p − 6 nodes on side 0, and at most 13 letters read. Confirm these three numbers from the table.
8. **The join.** Is every pair at distance 32 or more covered by a named argument? Run `sh src/lobster/low/run.sh DIR` and then with `TESTS=1`.

**Ends when:** stands / stands with repairs (list lines) / gap (smallest case). Write `tools/meet/referee/lobster_middle_low_A.md`, verdict first.

**Prior hits.** `notes/proofs/lobster_middle_26dec.md` (all of it, 330 lines); `tools/meet/referee/lobster_middle_A.md`, `lobster_middle_onB.md`; ledger rows 300 to 307.

**Your own lead (a fifth of the unit).** §8 has a first program for the strip from 5 to 31 with p and q fixed. A better reading order, or readings that keep only counts, could close it.

**Size.** One session, no helpers. Scratch store allowed (tree names and counters only, nothing personal; `export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`); the tables are there as `lobster/lob_middle_low32.tar.xz`. Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs; never write Proved. Report once, at the end, with send_message to the parent.
