# Brief: referee A on inner nodes of lobsters (27 Dec 2026)

**Target.** Option A (`notes/target.md`): the nodes of a lobster usable as joints (row 345).
**Under test.** `notes/proofs/lobster_every_node_27dec.md` (one writer; Conjecture, with the argument). It rests on
Statement D, `notes/proofs/lobster_deg3_27dec.md` (**Proved**, not under test; check that it is quoted correctly).
**Hits** (our notes): `inner_25dec.md` §2 (Stacking Lemma, caterpillars), `new_trees_B_26dec.md` Lemma 1 (joining),
`notes/literature_inner_25dec.md` §13 (nothing of this kind for lobsters recorded; Luiz, Campos, Richter 2019 unread).

**Model: Sonnet.** The first referee pass hunts for counterexamples by program; say if the argument is too subtle for
you to judge, and where (the helm then decides on Opus).

**Task.** Write your own programs from the statements and definitions **before** opening `check_lobster_every/`.
1. Cut lemma (§2, at most three bad cuts): attack it on **all** words up to the largest length you can, not samples.
2. Theorem 1: test at its exact boundaries (73 nodes each side, t = 71 and t = R − 72, R at least 143) and just below.
3. Theorem 2: test at the smallest sizes its statement allows (1,200 each side, t = 1,800), and separately for v a
   leaf, a node of a leg and a node of a forked (letter 3) branch.
4. Look for a word whose tools fail that the definition of *stiff side* does not exclude.
5. Re-derive the size bounds of §5 (row a, piece Y is exactly tight) and the Corollaries.
6. Say which steps are machine-only.

**Ends** with one verdict: **stands**, **stands with repairs** (list them), or **falls** with the smallest
counterexample. Write `tools/meet/referee/lobster_every_node_A.md`, verdict first, with what you read, what you did not,
and what is not independent; programs in `tools/meet/referee/work_every_node_A/`. Do not edit the write-up.
One Sonnet session; report ONCE to the deputy (session id in the launch message). Branch
`claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; binaries and raw logs not committed.
