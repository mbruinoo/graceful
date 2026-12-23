# Brief: clear the referee backlog (author: "Backlog first, then A", 23 Dec 2026)

Serves: every target (these are the statements most likely to survive) and the short note. Rule in force
(CLAUDE.md, Proved): referee A attacks; reader B then writes the clean, corrected proof in one file, and it
counts only if B's own check passes.

## Session 1: Referee A (attack)

Try to break each; small cases by your own program, not the writer's. Verdict per item: NO GAP FOUND / GAP
REPAIRED (give the repair) / FALSE (smallest counterexample). Report in `tools/meet/referee/backlog_A.md`.

1. Parity rule for repairs: `src/repair/WRITEUP.md` §2 (ledger row 213).
2. Equal branches rule: `src/layout/WRITEUP.md` §1 (row 216). Also compare line by line with Koh, Rogers,
   Tan 1980 Thms 2 and 4 as recorded in `notes/papers_read_5.md` §1: is it a special case, the same, or wider?
3. One-cut criterion: `src/layout/WRITEUP.md` (row 216): is the "if and only if" argued or only observed?
4. The shorter proof of the balance identity (Lean worker, row 209; `lean/Graceful/Balance.lean`): write it
   out in words in five lines and check it.
5. `notes/note_root_positions/note.md`: Props. 5, 7, Lemma 6, Cor. 8 (not in Lean) and the end lemma with the
   19-node argument (`src/deg3/WRITEUP.md` §2; earlier referee `tools/meet/referee/three_C.md`).

Missing step this serves: none of these has a second reader. Ends when every item has a verdict.
A fifth of the unit: anything in these files you think is wrong or already in the literature.

## Session 2: Reader of the Lean statements

The proofs are machine-checked; nobody but the writer has checked that the Lean STATEMENTS say what the
English says. Read `lean/README.md`, `lean/Graceful/Defs.lean`, then the statements (not proofs) of the 26
listed theorems and of `Printed.lean`. For each: write the statement back in plain English and compare with
`notes/note_root_positions/note.md`, README §39 and §41, and the paper wording in `notes/papers_read_*.md`
and ledger rows 197, 204, 206, 208, 212, 215. Verdict per theorem: SAYS THE SAME / WEAKER (how) / STRONGER /
DIFFERENT. Look hard for vacuous hypotheses, off-by-one in nodes against edges (Flandrin, Fournier, Germa and
Rosa count edges; Cattell counts nodes), and definitions that make a theorem trivially true. Write your own
small-case test for at least Theorem J, Corollary V, the balance identity and the wide-node bound, from the
English, and compare with the worker's test program. Fix one label: row 215 shows the Flandrin, Fournier,
Germa original is correct, so the false statement in `Printed.lean` is Cattell's misquotation; say so there.
`lake build` must still pass after any edit. Report in `tools/meet/referee/lean_statements.md`.
Ends when every listed theorem has a verdict.

## After Session 1

Reader B (a third session) writes the clean proofs of the items that survive, one file, with its own check.

Scratch store authorised for all (tree names and counters only, nothing personal). Workers will be told what
became of their results.

## Session 3: Reader B (added after Referee A's report, ledger row 217)

Read `tools/meet/referee/backlog_A.md`. Write ONE file, `notes/proofs/backlog_23dec.md`, holding the clean,
corrected statement and full proof of each surviving item, in your own words, each followed by your own check
(a program you write from your statement, not A's or the writer's): (1) parity rule for repairs, in A's
stronger form, with the condition "p is not a leaf"; (2) equal branches in A's WIDER form (A's own argument:
you are its first independent reader, so attack it first); (3) the one-cut criterion with A's new "only if"
argument (again attack first); (4) the balance identity by the short proof; (5) the end lemma (n at least 2)
and the 19-node argument; Lemma 6, Props. 5 and 7 of the root positions note. If a proof does not go through
for you, say so and leave the item out: an item counts as Proved only if your check passes. Do not cite the
equal-branches rule as Classical: the Koh, Rogers, Tan comparison rests on garbled reading notes.
