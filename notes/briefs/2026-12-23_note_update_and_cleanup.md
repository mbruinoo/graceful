# Briefs: bring the short note up to date; clean the house once

*Helm, 23 Dec 2026. Agreed with the author the same day ("agreed with all of these. yes, proceed this way").
Both serve every target: the note is what survives; the cleanup makes each later unit cheaper to start.*

## A. Note update (to the writer of `notes/note_root_positions/note.md`), then stop touching it

Fold in, and nothing else:
1. Machine-checked status: which statements are in `lean/Graceful` (row 209; statements read independently,
   row 218). Say in one line what machine-checked does and does not cover.
2. Proved under the new rule: balance identity (short proof), end lemma (n at least 2), Props. 5 and 7 (rows
   217, 219; clean proofs in `notes/proofs/backlog_23dec.md`). Use the short proof of the balance identity.
3. Literature, now complete for the list: Kotzig 1973 (row 221), Kotzig 1984 (197), Huang–Kotzig–Rosa 1982
   (204), Rosa 1977 (212), Flandrin–Fournier–Germa 1983 (215), Cattell 2007 (206). Credit the joining rule to
   Kotzig 1973 Lemma 5 (p. 273), depth and depth set to p. 269, the end node of a path to his Thm 4; say the
   degree-weighted count appears inside his proofs for paths and circuits (pp. 276, 281) as the seed of the
   balance identity. State exactly: "not found in these six papers", not "new".
4. The two corrections to Cattell 2007 Thm 2 (centres of the paths of 5 and 9 nodes; rows 208, 218), with the
   enumeration, as a short remark; the 1983 original is correct with n counted in edges.
5. Answer `question_621.md` if rows since then settle it; else leave it.
Do not add the caterpillar unit (row 220): it is not finished. Then apply `CHANGES.md` only if the cleanup
session has not (coordinate by reading the branch). Ends when the note builds its own checks and a cold
reader (a separate session the helm starts) has gone through it.

## B. Cleanup (one fresh session, one pass)

Missing step it serves: a worker starting cold reads stale claims. Do, in this order, committing per item:
1. Apply `notes/note_root_positions/CHANGES.md` to README, LITERATURE.md, `src/e2e`, `src/slots`.
2. README lines contradicted by today's ledger rows 195 to 221: §41 "not refereed" lines; row 207's "about
   10 edges whatever the size" wherever repeated (corrected by row 213); "Local repair conjecture"; any
   "Cattell Thm 2" use that needs the 5- and 9-node exceptions; "shell lemma" and "piece layout" need the
   credit Koh, Rogers, Tan 1980 Thm 5 with Cor. 7a; joining rule credit Kotzig 1973 Lemma 5. Add to §3 one
   line: Kotzig's connectedness conjecture restricted to α-labellings Fails at 8 nodes (row 199/200).
3. LITERATURE.md: rows for every paper read on 22 and 23 Dec (ledger rows 181 to 221) with what was read in
   full, and Golomb 1972 (coined "graceful"; reference [5] of Rosa 1977).
4. STATE.md opening and `notes/INDEX.md`: current.
5. The six write-ups the audit lists (`notes/audit_23dec.md`) whose summaries predate their referee reports:
   add a dated correction line at the top; do not rewrite.
6. A one-page `START_HERE.md`: what the notebook is, the declared target and where it stands, the ten files
   worth reading first, the status words, where the tables are. Under 400 words.
7. Mirror today's corrections in ledger rows by NEW dated note lines only; never edit old rows.
Rules: negative results are kept, not deleted. INTUITION.md is not edited. Nothing public-facing is written
(FRONT_PAGE.draft.md belongs to the UI session). Every number must come from a command or a ledger row.
Ends when `python3 src/figs/check_glossary.py --toc` passes and each item above is done or listed as skipped
with a reason. A fifth of the unit: anything else stale that you trip over.
