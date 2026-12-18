# State of the work (18 Dec 2026, about 03:15 UTC)

One page so that a fresh context can pick up. Detail lives in the files named at the end; search them, do not read them whole.

## Goal
A proof route for the Graceful Tree Conjecture by induction on a property stronger than graceful. Current candidate
(**H5**, LOG 153): every (tree, vertex) pair that can carry label 0 at all carries it in a placement of the class **G**,
generated from one bracket by three steps: *leaf* (add a leaf away from the 0 vertex, Lemma IC), *branch* (insert a whole
component of T−v at the 0 vertex), *peel* (flip, shift, hang a new leaf at 0 on the old top vertex).
Status: **Observation**, all trees n ≤ 12, by two independent programs (backwards `zero/h5.py`, forwards `h5search/h5s.cpp`).

## The bridge statement and its unproved piece
v a bridge (two neighbours) between halves A (small) and B (large). If A+v has a labelling with v a leaf at 0 in which every
bracket crosses one gap (g labels left of it), and B has a graceful labelling with its root on label g−1 (or |B|−g), then
T has a graceful labelling with 0 on v: open the gap by |B| and drop B in as a solid block. Hand-checked, unrefereed
(LOG 155, 165). Found for 36 of 40 random bridges at 75/100 vertices; the 4 failures are all "A+v has no such labelling".
**Unproved piece:** that B can always put its root on the required label (it has never been the obstacle in any case checked).
Other shapes for small/leafy cases: *dilation* (multiply a small graceful tree's labels by d, hang leaves on the rest;
d=2 "doubling", d=3 for the 6+1 two-star) and dilation + one leaf. Coverage of deep bridges: 7/7, 15/15, 48/48, 120/123,
327/335, 864/884 at n = 7..12 (`zero/bridge5.out`).

## What failed today (kept)
* "0 stays on v through an L/D/P/T build whenever v can carry 0": **Fails** at 3-leg spider centres, S(14,6,1) n=22 (L+D),
  S(17,7,1) n=26 (all four moves) (LOG 167). All eight failing spiders have a three-step certificate (LOG 169).
* Last leaf of length ≤ 3: **Fails** at the 10-legs-of-2 spider, n=21. Branch on consecutive labels: **Fails** at n=7.
* Withdrawn readings: "0 on a leaf is harder / peel beats time" (seed luck, LOG 170); "all bridges but one two-star
  covered at n ≤ 10" (truncated list, LOG 165).

## Running now
* `leaflast/spider3all.py` → `leaflast/spider3all.out`: three-step certificate, legs shortest first, all 710 three-leg
  spiders n ≤ 30. When done: read the TOTAL line, log, add to patterns, commit. (379 done, all "increasing order".)
* No helpers are out. All four of today's helper reports are read, logged and committed: `notes/reusable_lemmas.md`,
  `lean/Parity.lean`, `explore/zerobuild/REPORT.md`, `explore/h5search/REPORT.md`.

## Next three steps
1. Give `h5search/h5s.cpp` and `zerobuild/zb.cpp` the sweep speed-up (LOG 166) and run them under `tools/race.py`
   (4 seeds); redo 50, 75, 100 vertices. Old "undecided" counts at those sizes say little.
2. Write the bridge statement up with a picture (`notes/`), then attack the unproved piece: which labels can the root of a
   large tree carry? (Anick 2016 calls this k-ubiquity; his Theorem 2 gives the known obstruction, high degree.)
3. README: add today's Observations and attributions (Anick 2016 for parity, two-stars, 0-ubiquity to 17 vertices;
   Broersma–Hoede 1999 and Koh–Rogers–Tan 1980 for doubling; Koh–Tan–Rogers 1979 for B; Dumas Lemma 6.1 for P); update
   `web/evidence.json` if numbers are added. Also provable by hand: spider leg pattern, always-legal steps (LOG 171).

## Author preferences not in CLAUDE.md
* Wants to watch work live: every long job gets a watcher on the relay page; real-time drawing, not replay; a meaningful
  progress bar. Relay: tools/relay/ (secrets in `~/.relay/env`, never committed or printed). Hide-finished toggle exists.
* "Findings" over "proof progress"; short replies with numbered plain lists; say plainly when I was wrong.
* No new rules in CLAUDE.md ("more workbench space, not a rule"); treat suggestions as suggestions; push back when I disagree.
* Memory outside the context: `notes/patterns.md` (tally of recurring patterns, incl. failed runs), `tools/runsdb.py`
  (runs.db), `tools/smalldb.py` (small.db, every labelling ≤ 12 vertices). Hosted database only if these outgrow files.
* Railway spend ≤ $10/month, hard cap $20; the author still needs to set the usage limit there.
* Budget: keep 20% of weekly usage in reserve (soft 80 / 85 / hard 90%); runs used this week: 4 of cap 100; the hourly
  scheduled task is disabled until the author steps away. Outside posting on hold; I post or send nothing myself.
* Parked: Huang–Kotzig–Rosa 1982 (unobtainable); Stanton–Zarnke 1973 and Wang–Yang–Hsu–Cheng 2015 unread;
  INTUITION.md additions wait for the author's wording; uploaded PDFs are not committed.

## Where to search
* `src/attack2/stems/LOG.md` — numbered entries; today's are (142)–(171). Search by number or keyword.
* `notes/patterns.md` — 18 recurring patterns with tallies; the search gif.
* `notes/reusable_lemmas.md`, `notes/papers_read_8.md`, `notes/hand7.md`, `notes/hand8.md`.
* `src/attack2/explore/` — `zero/` (exhaustive scripts), `leaflast/` (CP-SAT), `doubling/`, `zerolive/` (live searcher),
  `zerobuild/`, `h5search/`, `reuse/`. `lean/README.md` lists the Lean files.
* `web/coordination.html` (artifact https://claude.ai/artifact/4emo6PZrLS31257vrsNiVK) is behind: last unit 73.
