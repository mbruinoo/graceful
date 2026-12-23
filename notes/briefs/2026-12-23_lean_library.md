# Brief: a Lean library of the classical statements, and proofs of the few we build on

Requested by the author, 23 Dec 2026 ("go through 1-3"). A side track: it does not serve target C directly
(`notes/target.md`); it protects everything else. One long unit; take the time it needs.

Missing thing it supplies: exact, machine-readable hypotheses for every classical statement the notebook uses,
each tested on all small trees, so a misprint, a misread scan or our own misquotation is caught.
Ends when: layers 1 to 3 below are built with `lake build` exiting 0, or a layer is shown to be blocked, with
the reason.

## Search done before launch (hits)

* `lean/` already builds (Lean 4.37.0-rc2, Mathlib 9f5e3ee; `lean/README.md`; rebuild instructions refereed in
  `tools/meet/referee/lean_rebuild.md`, ledger rows 169, 170). Existing: `GTCStatement.lean`, `Stack.lean`
  (`Graceful E N` on edge lists, labels are the nodes), `LeafInsert.lean` (a second, shorter `Graceful`),
  `Parity.lean`, `Nest.lean` and `LegsFirst.lean` (Mathlib). Two definitions of graceful coexist. Reuse or
  bridge; do not silently make a third.
* The clean statements and proofs to formalise are in `notes/note_root_positions/note.md` (α-labelling defined by
  positions whose sums over the edges are 0 to n−2; depth sets; joining rule; Theorem J in its wider form;
  Corollary V; balance identity; wide-node bound).
* What each paper states, with numbers and pages: ledger rows 181, 184, 187 to 190, 197, 204, 206;
  `notes/papers_read_*.md`; LITERATURE.md; README §39, §41. Kotzig 1973 is unread: its statements are known only
  through Cattell 2007 and must be marked so.
* Whether Mathlib or another public Lean project already has graceful labellings: NOT searched by the helm.
  Search first (Mathlib, Lean Zulip archives if reachable, GitHub) and say what you found. No novelty claim.

## Layer 1: definitions, once

In `lean/Graceful/Defs.lean` (Mathlib allowed): tree, graceful labelling, α-labelling (both the threshold form
and the note's position form, with a proved equivalence if feasible, else stated), the two classes, depth
(positive and negative, as Kotzig via Cattell Def. 5) and depth set, full ("complete depth set"), the
single-edge move (Kotzig 1984's σ-transformation), caterpillar, diameter. A decidable/computable version of each
so statements can be tested by `decide` or `#eval` on small trees. Bridges to the two existing `Graceful`s.
A plain-language "how to read the definitions" section in `lean/README.md`: this is the part a person must check.

## Layer 2: the classical library, stated, sourced, tested

`lean/Graceful/Classical/*.lean`: one `theorem … := by sorry` (or an axiom-free `def Statement : Prop`) per
classical result, with a doc comment giving author, year, theorem number, page, how we read it (original / OCR
scan / second-hand), and any place the printed wording had to be repaired. Aim for the 25 to 30 the notebook
uses, at least: Rosa 1967 (caterpillars have α-labellings; diameter 4; the parity condition as he states it);
Kotzig 1973 via Cattell (joining by an edge at equal depth; path-end depth sets); Rosa 1977 via Cattell (which
path nodes take 0); Koh–Tan–Rogers 1979 Thm 8; Huang–Kotzig–Rosa 1982 (Lemma 2.1, Thm 2.5, 3.2, 3.3, 4.1, 4.2,
5.4); Kotzig 1984 (Thm 5, Lemma 1, Thm 6, Thm 7, Conjecture 1 as a `def`); Rosa–Širáň 1995; Chen–Lu–Yeh 1997
Thm 1; Van Bussel 2004 (Thm 3 and class D′, Conjecture 6 as a `def`); Cattell 2007 (Thm 2, Thm 3); Brinkmann et
al. 2012 (Thm 1.1, Question 6.2.1 as a `def`); Shiue–Lu 2012 (Lemma 2.3, Thm 2.3, Cor 2.1);
Flandrin–Fournier–Germa 1983 via Cattell.
For each, a TEST: the computable form checked on every tree to as many nodes as is cheap (10 to 12; a separate
fast program in `lean/Graceful/test/` or Python is fine if `decide` is too slow, but say which), recorded in a
table `lean/Graceful/Classical/STATUS.md`: statement, source, tested to n, result. **Anything that fails as
printed is the most valuable output: report it at once**, with the smallest counterexample and your best
reading of what the paper must have meant.

## Layer 3: full proofs for what we build on

In this order, each `sorry`-free: the joining rule (edge at equal depth; both the α + α and the α + graceful
form); gluing at 0 (Huang–Kotzig–Rosa Lemma 2.1); the balance identity; then Theorem J (wider form) and, if time
allows, Corollary V and the wide-node bound, following `notes/note_root_positions/note.md`. If a proof in the
note does not formalise as written, say exactly where; that is a finding.

## Rules

Read CLAUDE.md first. Status words exactly; a statement with `sorry` is not Proved, and say in the README which
theorems are sorry-free and print `#print axioms` for each. Do not edit INTUITION.md or the README's
mathematics; update `lean/README.md`. No binaries, no `.lake/` committed. About a fifth of your time is yours
for any lead of your own. Keep large test tables in the scratch store (see CLAUDE.md, "Keep the tables").

Report with send_message to "@parent": after layer 1 (short), after layer 2 (the STATUS table's failures first),
and at the end. Avoid angle brackets and ampersands in messages.
