# Brief: 4-edge lobsters, the last six letters, with the method that works elsewhere (28 Dec 2026)

**Target.** The **Conjecture** of `src/lobster/DEG4.md` in full. **State:** `src/lobster/ALPHA4_2.md` (`0123abcde` closes; letters `4` to `9`, two branches neither a single leaf, open; `0123abcde5` stood at about 400 to 500 refused words after 13 rounds).
**Missing step:** enough good short rows for the new letters. **Model: Sonnet**, a new session (the previous one's context is full). About 6 hours.

**What works in the sister unit** (`src/cubic3/`, brief `2026-12-28_cubic_three_steps.md`, same automaton; read its `grow.sh`, `fix.cpp`, `solve.h` first). There seven letters were added one after another, each closing in 2 to 4 rounds with 1 to 15 refused words at the start. The recipe: when a letter is added, FIRST search **every** word of up to
4 letters that contains it, from and to every place 0 to 6 (1.3 million rows for one letter in under half an hour, 4 cores, thousands of very short restarts); only then walk; then repair the few refused words by blocks on their last letters. The lobster units went the other way: few general rows, then thousands of repairs, and stalled. (Helm's reading; check it on letter `5`.)
**And** `src/lobster/deg4/small/` (14,096 rows for `012abcde`): a small base makes the walk take a second. Shrink after each closed letter, so the walk stays fast.

**Do** (expected numbers first).
1. Letter `5` on `0123abcde`: how complete are the rows for words of up to 4 letters containing `5`, both joins counted (ring; shared node: `4` = `a`+`a`, `5` = `a`+`b`, …)? Complete them, walk, count. Expected: under 50 refused.
2. Then `4`, `6`, `7`, `8`, `9`, in the order that stays easiest. After each: second program (`indep.cpp`), shrink, note in the page.
3. A forced start (`09`, `d7`, …: no first stretch of that length exists) needs all first stretches one or two letters longer: complete those too, including as far ends (`toB.py`).
4. At all 15: the exceptions (expected: exactly the 201), words to 27 nodes, 2,500 built trees, the small table committed, statement in one plain sentence, draft of the referee brief (not launched).
A word or a state from which nothing can finish, proved by complete search: check the whole tree; a tree without α-labelling outside the list and the parity family is a counterexample to the Conjecture: report at once.
**Ends the attempt if:** for one letter, with its words of up to 4 letters complete, ten rounds do not bring the refused words under 50: name what they share and go on with the other letters without it.
Every closed set is a result. Write-up `src/lobster/ALPHA4_3.md`; code in `src/lobster/deg4/auto3/`; rows in the scratch store (never print the token). Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. Never write Proved. A fifth is yours.
