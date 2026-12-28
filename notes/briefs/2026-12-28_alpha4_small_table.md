# Brief: a table small enough to publish for README §43.6 (28 Dec 2026)

**Target.** README §43.6 rests on 1,943,698 labelled stretches in a private store. Aim: a table that can be committed here (under 5 MB packed; far better, a few thousand rows), and with it a check that runs in minutes from the repository alone. **Missing step:** reader B only tried cuts by length and place.
**Model: Sonnet**, a new session. About 3 hours. Hits: `notes/proofs/lobster_deg4_one_file_B.md` §5 to §7 (the check, what was tried); README §43.3 (Younso's 6,104 rows went to 1,031 there; see how); `src/lobster/ALPHA4.md`.
1. **Grow, do not cut.** Start from an empty or very small table (all rows to 3 letters, or §43.3's), walk, and at each refused word add from the big table ONE row that finishes the most refused words; repeat to closure. Then drop rows by trial: a row leaves if the walk still closes. Expected first: how many rows?
   Many (word, place) pairs have more places than needed: try keeping only exits on 0 to 2 and one state for bare runs (`RESETS4.md` §9).
2. The same table must also serve the words to 27 nodes; if it leaves more of them unlabelled than the 269 of the proof file, store those trees' labellings directly.
3. Report the best size, states of the walk, time and memory. If it fits: commit the table, reader B's row check and walk pointed at it, one command, and a paragraph for §7 of the proof file ("smaller table"), leaving the proof as it stands.
4. If it is under about 20,000 rows: say what a proof assistant would need (states, steps), without starting on it.
**Ends the attempt if:** the best table after an honest try stays above 300,000 rows: give the curve of rows against words refused.
Do not change the frozen files. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never print the token; never write Proved. A fifth is yours.
