# Brief: the automaton for all 15 letters (28 Dec 2026)

**Same thread** as `2026-12-28_degree4_automaton.md` (target, credits, rules there); state: `src/lobster/ALPHA4.md`. **Model: Sonnet**, same session if it has room, else new. About 5 hours.
**Missing step:** letters `3` to `9` (two branches, neither a single leaf, or a leaf and a node with 3 leaves). The walk closes but 29,103 refused words remain and fall slowly.

**Why it falls slowly (helm's reading, check first).** Each refused word got a row of its own, which helps one word. And the refusals are mostly forced starts (`09`, `d7`, …) seen from one end, while about 80% are accepted from the other end.
1. **Both directions.** Let N' be N read backwards (the reversal of an automaton is an automaton). Accept a word if N or N' does: the state is a pair of sets, dropped when both parts contain those of an explored state. Count the refused words again: expected about 6,000.
   If the pairs are too many, use N' only for the words N refuses, restricted to their endings.
2. **First stretches for forced starts.** `RESETS4.md` §9 shows that from place 0 (the cap) every word gets into places 0 to 2 within 24 letters, so rows for starts exist, long ones. By symmetry the same rows, reversed, are the
   far ends. Are they in the table for both ends? Take the forced starts as a tree of words: for each, all first stretches to EVERY place 0 to 6 (not one place), grown until no start is open. This is where the search belongs.
3. **Rows that help many.** For the refused words, count the shared inner parts (state and next 2 to 5 letters) and ask for the arrival places missing there, most frequent first, with a cap per round; recount. Report refused words and states per round.
4. **Letters one at a time:** `0123abcde`, then add `4`, `5`, `7`, `6`, `8`, `9` in the order that stays smallest, each closed before the next. Any closed set is a result: keep the table of ALPHA4 up to date, second program included.
   Also try sets by where hard letters may stand (for example: any letters, but no two of `4` to `9` side by side); a class described in one plain sentence is worth more than a large odd one.
5. Fewer rows: drop rows that no accepted word needs; a small table is easier to referee and walks faster. Save the certificate for the smallest set.
A refused word with all rows proved impossible: complete search of the whole tree, second program, report at once.

**Ends the attempt if:** with both directions and point 2 done, three rounds in a row take off less than 10% of the refused words: name what they share. Do not change the rows or programs that ALPHA4.md now cites (a referee is reading them): new files beside them.
Report ONCE to the deputy, under 200 words. Never write Proved. A fifth is yours.
