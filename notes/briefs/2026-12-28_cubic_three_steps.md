# Brief: beyond lobsters: trees with at most 3 edges per node, within 3 steps of a spine (28 Dec 2026)

**Target.** Question 6.2, part 1, of Brinkmann et al. 2012 for the next class: at most 3 edges per node, every node within **3** steps of a path (lobsters: 2). Expected: an α-labelling unless the parity property or a finite list. A first infinite class
beyond lobsters with every shape allowed; the larger finding the author asked for. **Missing step:** nobody has tried it. The method is that of README §43.6, Proved today.
**Model: Sonnet**, a new session: known method, new alphabet. About 5 hours.

**Hits.** Ours: README §43.3, §43.6; `notes/proofs/lobster_deg4_one_file_B.md` (definitions, ring join, turning round, states, covering rule: use as is); `src/lobster/ALPHA4.md`, `src/lobster/deg4/auto/` (programs, `loop.sh`); lessons in `RESETS4.md` §5, §8 (search backwards, thousands of
very short restarts). Nothing in our notes on this class. Literature (short web search, 28 Dec): Morgan, thesis: 3-distant trees with a perfect matching built in one way are graceful (`notes/literature_inner_25dec.md`); Brinkmann et al.: all trees with at most 3 edges per node to 36 nodes, exceptions
to the parity rule only below 15 nodes; nothing found that settles a full class of 3-distant trees. Whether all trees with at most 3 edges per node are graceful is open.

**The letters.** A spine node carries nothing or ONE branch (3 edges at most). A branch root has 0, 1 or 2 children, each a leaf, a node with 1 leaf, or a node with 2 leaves: 1 + 3 + 6 = 10 branches, so **11 letters**, the largest with 8 nodes. Four of them (bare, leaf, path of 2, fork) are the lobsters of §43.3. Only the ring join
applies (no spine node has room for two parts); try also joins at an edge inside a branch if you find one with a proof.
**Do** (expected numbers first).
1. **Small trees.** All trees of the class to about 20 nodes: which have no α-labelling and no parity property? Compare with the counts of Brinkmann et al. The words of the parity family: derive their pattern by hand, check by program.
2. **Coarse scan first:** 500 random words each at 30, 60, 100 nodes with a direct search: does anything resist? A family that resists (repeat its part, two sizes, complete search if feasible) is worth more than the rest of the brief: report at once.
3. **Rows** for all short words (to 3 letters completely where the search allows, places p, q from 0 to 6), then the walk. Close letter sets one at a time: lobster letters first (known to close), then add the single 3-step path, then others from small to large. Report sets kept and words refused per round.
4. For refused words ask for rows that serve many (missing arrival places, most frequent first), both reading directions if ends are the trouble.
5. For every closed letter set: a second program written from the text; 1,000 built trees to 1,000 nodes tested from the definition; the exceptions list by complete search; and the statement in one plain sentence.
**Ends the attempt if:** a family resists (name it), or after 15 rounds the refused words do not fall for any set beyond the lobster letters. **Partial results count:** any closed set with one 3-step branch is new.
Write-up `src/cubic3/THREE_STEPS.md` with a Words table and one picture; code beside it; rows in the scratch store under `cubic3/` (tree names and counters only; never print the token). Status words: Observation at most. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. A fifth is yours.
