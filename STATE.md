# State of the work (23 Dec 2026, evening)

One page so that a fresh context can pick up; new here, read [START_HERE.md](START_HERE.md) first. The Graceful Tree Conjecture is open.
Results and statuses: README, and the [ledger](tools/meet/FINDINGS.md) (last row used here: 222).

**Target** ([`notes/target.md`](notes/target.md)). Order set by the author: C, then B, then A.
* C (every tree a few moves from a caterpillar): ended by its stop condition (rows 207, 210, 213). No order and no bounded repair holds.
* B (shells and slot sets): first unit, the piece layout, ended on its own condition (row 216). One cut serves a falling share of trees.
* **A (at most 3 edges per node: the slots Conjecture, README §41) is current.** First unit: every place of every node of a caterpillar
  ([brief](notes/briefs/2026-12-23_caterpillar_positions.md), `src/catpos`); interim result in row 220, not finished.

**Settled on 22 and 23 December.** **Proved**: Theorem J and Corollary V, also in the wider forms (rows 172, 173, 222); balance rule and wide-node rule (rows 183,
185, 186); balance identity by a short proof, end lemma, the 19-node tree, balance against parity at maximum degree 3 (row 219,
[clean proofs](notes/proofs/backlog_23dec.md)). Much of this is in Lean (rows 209, 211, 218; [`lean/README.md`](lean/README.md)).
The reading list for Theorem J is finished (row 221); it was not found in the papers read ([LITERATURE.md](LITERATURE.md)).

**Open statements in play.** Slots Conjecture (§41). Way back by a disjoint exchange, from 11 nodes on: **Conjecture**, implies the Graceful Tree Conjecture from there on (row 210).
W3 and R* (§38) and HUB3 (rows 121, 126): **Observations** that imply the Graceful Tree Conjecture; none has an induction step.

**Fails, do not restart.** "Every slot balance allows, from 19 nodes on" (rows 183, 185); balance deciding two-node requests (row 198); all 14 downhill orders in
`src/rehang` and all 22 in `src/jump0` (rows 200, 207); a fixed bound on repairs (row 213); Kotzig's connectedness conjecture restricted to α-labellings (row 200).

**Not refereed, or one referee only.** `src/two` (what is beyond the Classical shell rule), `src/skel`, `src/home`, `src/pair`, `src/rehang`, `src/jump0`; the counting form of the
parity rule, the wider equal-branches rule and the "only if" of the one-cut criterion (row 219); the scarcest shape of `src/exhaust` (row 195).

**In hand.** The short note [`notes/note_root_positions`](notes/note_root_positions/note.md) is updated and with a cold reader (row 222). The OEIS A373721 package is
finished (row 194); the author submits. Outside posting and letters are the author's.

---

# Older state (18 Dec 2026, about 03:15 UTC): kept, superseded by the page above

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
* Spider run finished: 710 of 710 three-leg spiders n ≤ 30 have the three-step certificate in increasing leg order (LOG 172).
* No helpers are out. All four of today's helper reports are read, logged and committed: `notes/reusable_lemmas.md`,
  `lean/Parity.lean`, `explore/zerobuild/REPORT.md`, `explore/h5search/REPORT.md`.

## Next steps (revised 18 Dec after LOG 172-173 and a review note from the efficiency session)
1. **Spiders, one leg at a time** is the live thread: zigzag on the shortest leg, insert each longer leg whole at 0.
   710/710 three-leg spiders n ≤ 30; all 4-7-leg spiders n ≤ 12..14; greedy (nothing revised) 12/12 at 40 vertices;
   solver too slow on the last leg at 100 (undecided). Wanted: a hand rule for one insert. A helper is on it
   (`leaflast/legrule/REPORT.md` when done). Solid-block inserts only cover super-increasing legs (LOG 173).
   General spiders graceful is, from memory, open (3 legs HKR 1982; ≤4 legs Panpa–Poomsa-ard 2016; near-equal legs
   Bahls–Lake–Wertheim 2010) -- check Gallian's survey before saying so anywhere.
   Known now (LOG 177): Rhys 2026 preprint proves ≤6 legs by alpha-offset composition = our block/bridge construction
   (credit him); his equal-arm labelling comes apart leg by leg (two-block inserts). Stopping rule agreed with the
   author: about two sessions for a surviving property, else write up and stop.
   **Wall called 18 Dec under the stopping rule: write-up in `notes/spider_legs.md` (LOG 172-179). No surviving
   Later 18 Dec (LOG 180): equal legs built one block per leg, hand argument `notes/equal_legs_proof.md` (one referee, no gap;
   second referee needed for Proved); stuck-vs-extendable pictures `notes/img/stuck_pairs.svg` for the author to look at.
   Relayed by the efficiency session, NOT yet confirmed by the author in chat: split README into plain intro + NOTEBOOK.md.
   invariant. Do not restart the big block+stray runs.** Open if resumed: hand proof that the equal-arm labelling
   peels leg by leg; an invariant separating stuck from extendable placements.
2. If a rule survives: prove it, then widen the branch from a path to a path with leaves.
3. Dropped: 50/75/100 reruns of the three-step searcher (seed race: 3 of 20 at 50), bridge coverage tables; the bridge
   statement gets a brief write-up only (its ingredients are Rosa's alpha-labellings and Anick's k-ubiquity).
4. README attribution pass still owed (Anick 2016; Broersma–Hoede 1999; Koh–Rogers–Tan 1980; Koh–Tan–Rogers 1979; Dumas 6.1).

## Author preferences not in CLAUDE.md
* Wants to watch work live: (the relay page and the playground were put to sleep on 24 Dec 2026 at the author's request; do not post to the relay; the play page is now an artifact) real-time drawing, not replay; a meaningful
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

## Helm session, 22 Dec 2026 (late): what is not yet written elsewhere (partly superseded by the top of this file)
Results and statuses are in `tools/meet/FINDINGS.md` (rows 166–193; next is 194) and README §38–§41.
* **OEIS A373721.** Not submitted; the author submits. Terms a(15)–a(24) have two full counts; a(25) = 53 has one.
  A worker (session `session_01MUVKBCENJHPka7mXD3o6az`) is finishing the evidence package in `oeis/A373721/`
  (fresh search: done to 22, then 23, 24, 25). Wait for its report before giving the author final text.
  Still to do: read OEIS's guidance on AI-assisted contributions. Agreed with the author: the submission says the
  programs were written by Claude and the terms confirmed by two independent programs; the author writes the
  comment (and perhaps later a short illustrated note) in his own words after a walk-through (one tree by hand:
  path a-b-c-d-e with f on d, c cannot be 0; then the family); I check accuracy only. A dedication is left out.
* **Correspondence (the author's own, I send nothing).** He thanked the author who sent Chen–Lu–Yeh 1997. He wrote
  to the corresponding author of Arnold–Vitor 2026 about the ten terms and asked to be put in touch with the
  entry's author; reply pending. Whether the entry's author and the paper's first author are one person is
  probable, not confirmed. Use only contact routes a person has published for that purpose.
* **Library requests pending (the author's):** Huang–Kotzig–Rosa 1982 (Util. Math. 21C, 31–48) and Kotzig 1984
  (vol. 44, 197–219; title to confirm on arrival). Kotzig 1984 is the last check on Theorem J's "not found".
* **Papers read today from the author's Drive** (ledger rows 181, 184, 187–190): Chen–Lu–Yeh 1997, Brinkmann et
  al. 2012, Rosa–Širáň 1995, Van Bussel 2004, Shiue–Lu 2012, Rosa 1967. Liu 2026 is uploaded, unread.
  Optional next: Shiue–Fu 2006 (Discrete Math. 306, 3290–3296).
* **Open thought before the next worker.** Three lines today (statement-A step, marked slot sets, the degree-3
  attempt) stopped at the same wall: tracking one node is never enough, and no fixed number of tracked nodes
  closes the induction by gluing. Decide whether that is the lesson (a different kind of move, e.g. leaf inserts
  in the middle, or the Shiue–Lu shortest-edges matrix picture) before sending another worker.
* **Unrefereed, worth one reader each:** the "exactly one labelling" argument for the scarcest shape
  (`src/exhaust`); the end lemma and the 19-node explanation (`src/deg3`); referee B's "balance allows nothing =
  parity property" for at most 3 edges per node (`slots_B` Part 3); the nested-shells rule (`src/two`).
* Older lines above that are now stale: "Huang–Kotzig–Rosa 1982 (unobtainable)" (requested); Railway cap is now
  soft $20 / hard $40; workers may be started without asking; families and exhaustive checks are allowed again.
* 23 Dec: Kotzig 1984 arrived and is read (ledger row 197): no joining, depth or parity material; Theorem J's
  "not found" stands. Huang–Kotzig–Rosa 1982 is still the one scan pending.
* 23 Dec: Huang–Kotzig–Rosa 1982 arrived and is read (ledger row 204). Theorem J and Corollary V are not in it. No library scan is pending. Possible further fetch: Rosa, "Labelling snakes", Ars Combin. 3 (1977) 67–74 (which path nodes take 0).

* 23 Dec 2026, evening: targets C and B(first unit) ended (rows 213, 216). Backlog refereed under the new Proved rule (rows 217–219): clean proofs in `notes/proofs/backlog_23dec.md`. Lean library done and its statements read (rows 209, 211, 218); Cattell 2007 Thm 2 fails at the centres of the paths of 5 and 9 nodes. Read today: Kotzig 1984, Huang–Kotzig–Rosa 1982, Cattell 2007, Rosa 1977, Flandrin–Fournier–Germa 1983. Unread and decisive for the short note: Kotzig 1973. Next: target A, by a route other than the double requests of `src/deg3`.
