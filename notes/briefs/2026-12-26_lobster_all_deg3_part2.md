# Brief: degree-3 lobsters, Part 2 (26 Dec 2026)

**Target** A. Continues `2026-12-26_lobster_all_deg3.md`; Part 1 is ledger row 292 (`src/lobster/DEG3.md`).

**Go-ahead**, in the worker's suggested order: (1) letters 0 to 3 with no 000: the statement of T for this class from the first size where it holds, blocks to 24 nodes, base only for words with hard endings, the parity argument for middles on letters 1 and 3 written out; (2) then 000 in the middle or at one end. Both-ends-long bare runs: state the corner as a function of the shorter end run, using the depth law a + b = p + q + 1 - k/2, as a conjecture with its evidence; do not chase it further.

**Missing step and end.** Missing: the block catalogue for letter 3 and its parity rule. Ends when (1) is written as a statement with step table and base, ready for a referee, or when a word ending is found that no block up to 30 nodes meets (report it).

**Two ideas to try within your own fifth** (from a skim of unrelated papers, 26 Dec): (a) *shift table*: for blocks with the same start and end state, tabulate how far each moves the spine end's place; if two blocks differ, stacked choices reach an interval of places (subset sums), which bears on the middle region p, q both at least 5, where referee A found blocks of at most 16 nodes settle none of 65 pairs. Expected: shifts are forced; one table settles it. (b) *minimal base*: the step is a set of rules "these smaller pairs give this pair"; chain backwards from the goal to find which base entries the induction really uses, instead of every word to 37 nodes.

**Prior hits.** Referee A on T (`tools/meet/referee/anyletters_A.md`, row 293: stands with repairs; 119 blocks of 17 to 19 nodes suffice where you keep 530); Younso preprint (hexagon 2611.01156v1: claims all lobsters with at most 3 edges per node graceful; look at its table and Lean files if reachable); literature section 13 of `notes/literature_inner_25dec.md` when present.

**Size.** One session, at most 2 helpers. Scratch store allowed (tree names and counters only, nothing personal; export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app). House rules as before.
