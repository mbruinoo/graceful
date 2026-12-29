# Brief: three steps from the spine, the last letter (29 Dec 2026)

**Target.** ALL trees with at most 3 edges per node within 3 steps of a spine: `src/cubic3/THREE_STEPS.md` without its exception for the full fork `k`. **State:** ten letters close (referee A is reading them; do not change those rows or programs: new files beside them, `src/cubic3/k/`). With `k`: 1,430 to 1,859 refused words per round, not falling.
**Missing step:** good rows with `k`. **Model: Sonnet**, the same session if it has room, else new. About 5 hours.

**Two readings by the helm; test both early.**
1. **Repair the beginning, not the ends.** In a round nearly all refused words share ONE beginning u (here `aceeekeeceeeekeeeeac…`; in `src/lobster/ALPHA4_2.md` `05eba08de…`). So the state after u holds too few places, and hundreds of endings fail for that one reason. Do not give rows to the endings. For u: list the places reached at each letter of u,
   find the letter where they become few, and search rows ending there (every row that covers the last 2 to 12 letters of u, from every place reachable before, to every place 0 to 8 not yet reached; also first stretches spelling all of u). A few such rows should remove the whole group. Do the same for the next worst beginning. Print per round: distinct beginnings, not words.
2. **The base is thin for `k`:** 107,876 requests of up to 5 letters undecided. `k` is 8 nodes, so 4 letters with two `k` are 20 to 30 nodes: search backwards, thousands of very short restarts, places 0 to 8; first the words with `k` next to `e`, `a`, `d`.
3. **Shrink the ten-letter table first** (`src/lobster/deg4/small/`, grow, do not cut): the walk then takes seconds and more rounds fit. The small ten-letter table is wanted in itself (it can be committed, and it is what Lean needs): commit it with a check command.
Then the walk to 0 refused, second program, all words to 22 nodes, 1,000 built trees, small table for eleven letters, the statement without its exception.
A beginning from which some place set can never be widened (complete search) is a finding: say what it forces. A tree without labelling outside the list: report at once.
**Ends the attempt if:** after ten rounds of point 1 the number of distinct beginnings does not fall: describe them.
Write into `THREE_STEPS.md` only if closed and referee A has reported; else `src/cubic3/K.md`. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; never print the token; never write Proved. A fifth is yours.
