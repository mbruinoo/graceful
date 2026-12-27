# Brief: one command for every Proved check, and the deposit bundle (27 Dec 2026)

From `notes/process_notes.md` (recommendation 1) and the cold read of the note (`tools/meet/referee/note_placement_cold.md` §"to deposit"; row 335). Serves the short note: an outside reader must be able to rerun what the note rests on.

1. `tools/check_all.sh` with `quick` and `full` modes: runs every check command listed in `notes/note_placement/RESULTS.md` (and the checks of README §42 that have no single command yet: gather them), prints for each theorem the counts the README and the note quote, and fails loudly on any difference. Quick mode under 10 minutes in total. Run it here and commit the output summary (not raw logs) as `notes/note_placement/CHECKS.md`: passed / failed / not run (why), with times.
2. The deposit bundle: for the nine scratch-store files named in the note's §8, write `notes/note_placement/DEPOSIT.md`: file, size, SHA-256, what it is, which check reads it, whether a script can remake it (and the command). Make every check accept a local directory (environment variable) in place of the store, so that a reader with the deposited files needs no store access. Do not upload anything anywhere: where to deposit is the author's decision.
3. Fix any wrong command you find in the note or RESULTS.md and list the fixes.

One Sonnet session; no new mathematics; change no theorem text. Scratch store read-only for this unit. Report ONCE to the parent. Branch `claude/youthful-keller-1aenwz` only; pull before push; binaries and raw logs are not committed.
