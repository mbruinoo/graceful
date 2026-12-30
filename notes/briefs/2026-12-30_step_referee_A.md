# Brief: referee A on "for every k, k-gracious trees is a finite check" (30 Dec 2026; Sonnet, ordered by the acting helm)

Attack [`src/gracious/STEP.md`](../../src/gracious/STEP.md), step by step. It is the notebook's most important open check. Sonnet: a first referee pass with programs; a second, stronger reader follows.

* Read the definitions in `notes/papers_read_9_gracious.md` and check that STEP's definition is the paper's.
* Attack 2a (the counting, both cases, and the greedy bounds), 2b (**test the lemma by program** for small k: compute the lattice Z^{2k}/Λ yourself for k up to at least 12, δ = 1 and 2), 2c (**test by program**, signs included: length = s(u)(x(u) − x(a)); and try to build trees that break it: weights all congruent mod a divisor of k, k even and composite, stars of stars, caterpillars, subdivided trees), 2d, 2e (is the lattice right after conditioning; is the covariance bound uniform over all trees).
* Also Step 1, and whether the two steps really give a finite check (the smallest counterexample argument).
* Where you can, run the statement itself: large random trees with fewer than k leaves at every node, small k, find the labelling.
* Check programs are your own (do not read `src/gracious/check/` before writing), under `tools/meet/referee/work_step_A/`.

Write `tools/meet/referee/step_A.md` (check it does not exist): stands / stands with a small repair / does not stand, with reasons. Edit nothing else. At most 4 threads, no single wait over 3 minutes. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions.
Report ONCE to the deputy session with send_message, under 100 words.
