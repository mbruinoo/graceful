# What can be switched off (24 Dec 2026)

**Result.** Two Railway services can go: the progress-bar page (`relay`) and the visualization page (`playground`).
Together they cost roughly $1.40 a month. The scratch store must stay: workers use it, and it has no backup.
Everything else on this list is tidying and saves no money, or almost none.

Nothing was switched off, deleted, archived or changed anywhere. The author decides from this list
([the brief](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/briefs/2026-12-24_decommission_review.md)).

## The list, ranked by saving, then by risk

| # | Item | Verdict | Saving | Risk | What breaks | How to bring it back |
|---|---|---|---|---|---|---|
| 1 | Railway `relay` (progress-bar page) | **switch off** | about $0.70 a month | low | the live page; the scripts that post to it | redeploy; code is [index.ts](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/index.ts) |
| 2 | Railway `playground` (visualization) | **switch off**, after the two steps in section 1 | about $0.70 a month | low | two links in [explain.html](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/explain.html) and in its artifact | redeploy; code is [play.ts](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/play.ts) |
| 3 | Two disabled scheduled tasks | delete if wanted | none | none | nothing; both are already off | create again |
| 4 | Drive: superseded index files, 21 unverified copies, 2 duplicate PDFs | trash | a few MB | low | nothing, if the "(verified)" copy is kept | Drive trash, for 30 days |
| 5 | Finished cloud sessions | archive | none seen | low | uncommitted files in a session are lost | unarchive; it starts on a fresh machine |
| 6 | Allowed hosts from one-off jobs | remove | none | low | downloads from that host | add the host again |
| 7 | Repository: raw referee output, 109 MB | compress and move, do not delete | about 109 MB per checkout | medium | the evidence is one step further away | git history |
| 8 | Scratch store bulk one-offs, about 90 MB | leave | none | – | – | – |
| – | Railway `scratch`, `Postgres` and the bucket `bulk` | **keep** | (costs about $6 a month) | high if removed | the shared tables | no backup exists |

## 1. Railway

The notebook uses one project, `progress-relay`. Costs are **my estimate**: measured memory and CPU from 22 to 24 Dec,
scaled to 30 days, at $10 per GB-month of memory, $20 per vCPU-month and $0.15 per GB-month of disk. I could not open
Railway's price page to confirm those rates.

| Service | What it is | Last deployed | Recent use (UTC) | Cost, 30 days |
|---|---|---|---|---|
| `relay` | progress-bar page | 18 Dec | last post from a job on 22 Dec; page last opened on 23 Dec (23 to 86 page loads a day on 19–23 Dec) | about $0.70 |
| `playground` | visualization page and the explainer | 18 Dec | 8 page loads since 19 Dec, all for the explainer; last on 22 Dec | about $0.70 |
| `scratch` | the scratch store's front door | 21 Dec | 290, 121, 32 and 6 successful calls on 21, 22, 23 and 24 Dec (some of the last 6 may be mine) | about $1.10 |
| `Postgres` | the scratch store's tables | 21 Dec | about 865,000 rows; 0.82 GB of a 5 GB disk | about $5.00 |
| `bulk` (bucket) | the scratch store's large files | – | 31 files, about 180 MB | shown as $0 |

**The relay page was opened more recently than "a while" suggests.** Page loads continued to 23 Dec, a day after the
last job posted; I cannot tell who opened it. Before switching it off:
* Retire the line in [STATE.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/STATE.md) that says every long job gets a watcher on the relay page.
* Expect [say.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/say.py), [watch.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/watch.py), [watch_zerobuild.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/watch_zerobuild.py),
  [relay_tail.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/relay_tail.py) and [replay_chain.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/replay_chain.py) to stop working.
  Leave them in place.
* The page keeps nothing on disk, so no history is lost. It has two variables, `VIEW_TOKEN` and `WRITE_TOKEN`; if the
  service is deleted, they must be set again to bring it back.

**The visualization is covered by artifacts, with one gap.** The artifact "The Graceful Tree Conjecture" is
line for line the same page as [explain.html](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/explain.html). The service's other page,
[play.html](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/relay/play.html) ("Tree on the floor"), has no artifact of that title. Two steps first:
1. Publish `play.html` as an artifact if it is still wanted. The "Graceful labelling bench" artifact is also a
   drag-and-drop page, and may already replace it; I did not compare the two.
2. Repoint the two "full playground" links in `explain.html`, then republish its artifact, which has the same links.
   [shrink_walk.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/shrink_walk.py) also prints an ending for a playground link; that is harmless.

**Remove the deployment rather than delete the service.** Railway's documentation says removing a deployment stops
further usage. I expect the service's settings and address to survive that, but did not confirm it.

**The scratch store is in active use: keep it.** [CLAUDE.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/CLAUDE.md) tells workers to put large tables there, and
the newest row is from 24 Dec. Railway lists **no backups and no backup schedule** for its database. Not asked for, but
worth a decision: turn on a backup, or accept that the tables would have to be rebuilt.

[STATE.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/STATE.md) says Railway has a spending cap ("soft $20 / hard $40"). Railway shows no limit set on this
workspace.

The account has five other Railway projects, none used by this notebook. This repository is public, so they are left
out here and reported to the helm directly.

## 2. Scheduled tasks

Two exist. Both are off.
* "GTC stems-with-hubs work unit": hourly, last ran 18 Dec, tied to the old helm session. Can be deleted.
* One that is not part of this project, last ran in October. The author's call.

## 3. Cloud sessions

**Keep**
* "Repository process efficiency" (the helm), and this review until it is read
* "Worker: one-edge moves among all graceful labellings with the root on 0" (working today)
* "Second reading: verify the Dynamic Survey (2025 copy and 29th edition)" (33 pages unread)
* "Coach: how the ten new terms of A373721 were found" (waiting for the author)
* "Tree on the floor: UI" (the author's drawing work)

**Look first, then archive**
* "Peel: why the end-dot demand rule works" asked whether to upload its chains, dead lines and killed rules. "Peel: the
  early game" asked whether to upload its large sets. The scratch store has rows of those kinds, but I did not check
  that they came from these sessions.
* "Lobsters: spine table plus leaf-count cones", "Peel: the induction step for PD" and "Peel: mining the scratch store"
  ended by asking for referees. Referee sessions with matching titles ran afterwards.
* "Graceful Tree Conjecture proof" (the old helm, last active 21 Dec). The author's call.
* Children of the old helm: Overlap grid; Construction-kit exercise; Fresh-eyes exercises 2 to 5; Explain-back exercise;
  Blind rules exercise; Visual proof: watch a rule build its tree (has a question to the author open since 7 Dec); GTC:
  search for a tree without a growth placement; GTC: composition rules; GTC: independent re-verification. Several of
  the 7 Dec exercises left scripts only in their own scratch folders, which archiving would lose.

**Finished, can be archived.** All are idle and marked completed or ready for review. I did not check them one by one
for uncommitted files.

* *24 Dec:* Reader B and Referee A: wider caterpillar theorem · Page-image reading: five new papers · Reader B: same-side
  caterpillar theorem
* *23 Dec:* Library check · Second reading: verify the papers (not the surveys) · Referee A: same-side caterpillar theorem ·
  Readable copy of every paper (PDF pass) · Independent referee of a correction note to a survey's author · Independent
  referee of an email to a paper's author · Impartial read of an email to a paper's author · Reader B and Referee A:
  caterpillar theorem · Cold reader: the short note on root positions · Cleanup: stale lines, credits, literature table, a
  start-here page · Reader B: clean proofs for the backlog · Reader: do the Lean statements say what the English says? ·
  Referee A: backlog · Lean: library of classical statements · Writer: clean proofs for the short note · Audit: what in
  this notebook's process is holding the research back? · Worker: same-size moves · Worker: the two-node statement ·
  Referee: three one-reader arguments
* *22 Dec, referees:* Referee A and Referee B: balance rule · Referees A and B, one pair each for: leafy lobster theorem;
  Theorem J and Corollary V; R for trees with at most 5 inner nodes; many short legs on one node; legs first, leaves last;
  statement R and the leaf lemma; the staircase bubble sort; any slot; rings with bushes; the ring rule out of the trap;
  two brackets per step; the zigzag trap; two stacks and the no-search class; cycle step and bound 5 · Referees C and D:
  growth of loops
* *22 Dec, workers:* Worker: supporting data file for OEIS A373721 · Worker: every allowed slot, at most 3 edges per
  node · Marked slot sets · Independent recount for OEIS A373721 · Two at once · Lean rebuild from an empty machine ·
  Exhaustive: any branch node on 0, and R · Lean: the nest and the legs-first order · From s inner nodes to s + 1 ·
  End-to-end builder · Statement A · Statement B · Glossary · Join R to the leg tools · Commit a fixed table for the spine
  theorem · Literature pass 9 · Attack W3 · The path-of-3 puzzle · Count the ready lines · Why the line in hand is in the
  big family · The hard shape · Close read: Younso's ring preprints · Cores for bushy branches · Mine the three-bracket
  escapes for a rule · Re-number, then add a leaf · One bracket at a time: the staircase step · Steps of leaf, pair or
  loop fold · PD: which hub works · Mine the PD lines at 19 and 20 nodes · Leafy trees: two stacks from every node ·
  Closed builds · Peel: a strong finder for PD on large trees
* *21 Dec:* Referees A and B, one pair each for: gluing lemma; clone lemma; path law; survival rule and throat lemma;
  sibling lemma and universal lines; fixed-end lemma; ports, gap evolution, Y-trees; band rules · Referees C and D: two-end
  form · Decision tree: the block alphabet · the "Peel" sessions on: thin trees and long bare legs; the F(2; a, b) family;
  induction by pieces; universal lines at 30, 50, 100 dots; a first leaf on a bare dot; the step for two spare leaves;
  defects and Younso's examples; the endgame at 50 dots; remaining double-star cases; build search for 50 to 100 dots;
  every leaf last; pairing rule for near-miss moves; repair rule for a one-band line; mine the two-leaf moves; last
  double-star family
* *20 Dec:* Editor: apply referee repairs · Referees A and B: graph arguments · Referees A and B: tree arguments ·
  Conjecture G: polyhedral route · Conjecture G: the Robin Hood lemma · Prove: graphical iff bracket vector · Open family
  case: tail 1 mod 3 · Ranked degrees versus charges · Leads 1, 2, 4 · Chain miner: line-aware orders, fixed vertex orders,
  greedy placement rules
* *18–19 Dec:* Unstick worker: peel with repair, multi-peel · Peel worker: stuck seeds, sorted gaps, double stars · Cedar,
  Birch, Alder (tree meet seats)

## 4. Allowed hosts

* **Remove with the services:** the `relay` address and its wildcard form (the wildcard looks unneeded either way), and
  the `playground` address.
* **Look like one-offs, can go:** `cs.nyu.edu`, `isabelle-prover.github.io`, `cs.stanford.edu`.
* **Can go when the literature reading ends:** `prideout.net`, `dml.cz`, `hexagonmath.org`, `mathworld.wolfram.com`.
* **Keep:** the `scratch` address, `arxiv.org`, `oeis.org`, `www.combinatorics.org`, and the four the Lean setup needs or
  appears to need (`releases.lean-lang.org`, `github.com`, `release-assets.githubusercontent.com`, `cache.mathlib.org`).

I judged this from mentions in the repository and the setup script, not from what each session visited.

## 5. Drive: the literature folder

**The index marks these "safe to delete".** The current index, "INDEX (24 Dec 2026, with batch 5) (verified).md", stays.
* "INDEX.md", "INDEX (verified).md", "INDEX addition - survey rows (24 Dec 2026).md"
* the Google Doc "Rosa 1967 - p. 351" in `figures`. **Open it first:** the index calls it empty, but Drive shows 87 KB.
  The right file is "Rosa 1967 - p. 351.png".

**21 unverified copies that have a "(verified)" twin.** Trash the one *without* "(verified)" in its title: Rosa 1967;
Kotzig 1973; Rosa 1977; Huang, Kotzig, Rosa 1982; Flandrin, Fournier, Germa 1983; Kotzig 1984; Rosa, Siran 1995; Chen, Lu,
Yeh 1997; Gallian 1998 (first edition); Van Bussel 2000; Van Bussel 2004; Cattell 2007; Shiue, Lu 2012; Brinkmann et al.
2012; Vietri 2012 (preprint); Superdock 2013; Ghosh 2013; Rosa 2021; Arnold, Vitor 2026; Shan, Zhong 2026; Liu 2026.

**Keep** "Gallian 2025 (28th edition).md" and "Gallian 2026 (29th edition).md": they have no verified twin yet.

**Two duplicate PDFs.** "1403.1564.pdf" (Superdock 2013) and "2605.14295.pdf" (Shan, Zhong 2026) each have a copy with a
full title. Keep the full-title copies. The index says they are identical; I compared sizes only.

**Stray uploads:** none found. Plain names such as "main.pdf" and "graceful.pdf" are sources the index lists. I did not
open "READ ME — what to drop here".

The Drive connector can trash the readable copies. It cannot trash the PDFs the author uploaded; only the author can.

## 6. Repository

The tracked files come to 373 MB, of which [src/attack2](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/attack2) is about 305 MB on disk.
* **Best candidate:** [referee_folds_brute](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/attack2/referee_folds_brute), 109 MB of a referee's raw output and
  scripts. Only [REFEREE_VERDICTS.json](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/attack2/REFEREE_VERDICTS.json) names it. Compress the output into the
  scratch store and leave the scripts and a short note, but only once that store has a backup. I did not test whether
  the scripts rebuild the output.
* **One large file:** [reached19.txt](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/attack2/explore/moves/reached19.txt), 28 MB. No other tracked file names it;
  [beam.cpp](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/attack2/explore/moves/beam.cpp) looks like the program that writes such a list. Could be compressed.
* **Never meant to be committed:** three compiled Python files, two in `tools/meet/smoke/__pycache__` and one in
  `tools/relay/__pycache__`. Safe to delete.
* **Named by no other file:** `web/edits.html`, `web/moves.html`, `web/pairs.html`, `web/slidegraph_build.py`,
  `tools/meet/brief_moves_smoke.md`. Small; the three pages match titles of the author's artifacts. Keep.
* **Keep:** `explore/confF` (52 MB), `explore/leafy` and `explore/gridpieces` (11 MB each), which the README refers to, and
  [the 75-node search animation](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/figs/search_75_vertices.gif) (14 MB), which two notes refer to.
* **Four older branches.** `claude/gtc-composition-rules`, `claude/gtc-counterexample-hunt` and
  `claude/gtc-independent-verification` have no commit that is missing here, so they can be deleted.
  `claude/gallant-cray-edbmih` has 14 commits that this branch lacks, and [notes/INDEX.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/INDEX.md) links to it:
  keep.

Deleting a file makes a checkout smaller but not the history. Negative results are kept, so nothing here is
recommended for outright deletion except the compiled files.

## 7. Scratch store: one-off large files

* `helm/smoketest.bin`, 70 MB: a test file with no value.
* Four pieces of the scan of Chen, Lu, Yeh 1997 (`papers/cly1997_…`), about 20 MB together. The paper is in Drive with a
  verified readable copy.

Leave them. The store has no delete route ([index.ts](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/scratch/index.ts)), the bill shows $0 for file storage, and
180 MB is far below its 150 GB limit. If a delete route is ever added, start with these.

## What I could not see

* Railway's own cost per service, and web logs older than seven days.
* Who opened the relay page.
* Uncommitted files inside other sessions.
* Railway environments other than production.
