# What other people's ways of working could teach ours (26 December 2026)

From the survey [`public_work_survey_26dec.md`](public_work_survey_26dec.md). Mostly read as page summaries; none
of the projects' tests or builds was run by us.

## Seen

* A small checker that never searches, run by one command, printing its counts:
  [sparklesviii, degree four](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/graph-theory/bermond-degree-four).
  (Our `notes/proofs/check_*` folders already do this; we have no one command for all of them that we know of.)
* One ledger table with separate columns for written argument, exact computation and Lean, so the kind of evidence
  shows per result: [sparklesviii](https://github.com/sparklesviii23/solved-conjectures).
* One command that re-runs every headline claim, with a quick mode and a full mode:
  [tearsofphoenix](https://github.com/tearsofphoenix/graceful-trees).
* A continuous-integration job that builds Lean and runs the Python audit on each push:
  [Jin-cpu](https://github.com/Jin-cpu/graceful-diameter-6-trees-lean4/blob/main/.github/workflows/verify.yml).
  (Its counts disagree between sections: generate numbers, do not retype them.)
* One file holding every statement a reader must trust: [Uyar](https://zenodo.org/records/24765082).
* Lean statement in the library's own terms (graph, tree, lobster), apart from the certificate machinery, with a
  table file → result: [Younso](https://zenodo.org/records/23932907).
* Audit of the axioms of every declaration plus a replay through the Lean kernel, and saying what was only run
  locally: [Uyar](https://zenodo.org/records/24765082).
* An index from every numbered result to its Lean declaration, checked by script; checksums; a mode that checks the
  article against the statements without building Lean:
  [Dumas](https://github.com/udoj/almost-all-trees-are-graceful).
* Pin the statement first, compile proofs against it: [open-math-agents](https://github.com/lefttosolve2/open-math-agents).
* Call a result a claim until build, statement comparison, axiom audit and replay pass:
  [Svyable/500](https://github.com/Svyable/500).
* Say what is not formalised: [constwuys06-web](https://github.com/constwuys06-web/graceful-leaf-extensions).
* A table "what each earlier result already gives / what this adds", saying outright what is not new:
  [Zhu](https://zenodo.org/records/24082641).
* Predictions written and hashed before computing: [Moriyama](https://zenodo.org/records/24083955),
  [sem-lobsters](https://github.com/thefullnacho/sem-lobsters).
* Cited references marked "not read; unverified" in the source:
  [atlas-lean](https://github.com/facebookresearch/atlas-lean/pull/51200).
* `CITATION.cff`, a licence file and a DOI, so others can use and credit the work:
  [tearsofphoenix](https://github.com/tearsofphoenix/graceful-trees).

## Top five recommendations

1. **One command that re-runs every Proved computer check**, quick and full, printing the counts the README quotes
   ([example](https://github.com/tearsofphoenix/graceful-trees)).
2. **A front table of results**: statement, status word, proof file, check command, kind of evidence (hand, program,
   Lean), nearest earlier result. It would have shown the missing credit in §43.3
   ([ledger columns](https://github.com/sparklesviii23/solved-conjectures), [prior-work table](https://zenodo.org/records/24082641)).
3. **Run the checks and the Lean build automatically on each push**
   ([workflow](https://github.com/Jin-cpu/graceful-diameter-6-trees-lean4/blob/main/.github/workflows/verify.yml)).
4. **State the §42–44 theorems in Lean before proving anything about them**, in one file, in mathlib's graph terms,
   beside the [published statement of the conjecture](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Wikipedia/GracefulLabeling.lean)
   ([why](https://zenodo.org/records/24765082)).
5. **Make it citable and checkable from outside**: `CITATION.cff` is there; a deposit with a DOI and checksums
   would date the results. The deposits above show how fast this field is being posted to. The author's call.

## Added 30 December 2026: statements in one file, proofs elsewhere

[constantterm/gln](https://github.com/constantterm/gln) keeps every claimed statement in one file (`Challenge.lean`, proofs left as `sorry`) and lists the theorem names and the three allowed axioms in `comparator.json`; a separate program, the
comparator, checks that the proofs prove exactly those statements. So a reader has to trust and read only the statement file. For us: `lean/GTCStatement.lean` does this for the conjecture alone. A small `lean/Statements.lean` with each theorem
that the note would cite, checked the same way, would let a mathematician check our claims without reading our proofs. (Recommendation 4 above, with a tool for it.)

## Releasing results: what OpenAI's collection shows (2 Jan 2027, for the author's decision)

Read: the [README of openai/math](https://github.com/openai/math), nothing else (two commentaries could not be opened). Theirs: 821 manuscripts, by their words "raw research data, rather than polished academic papers"; no status word per result in the README; about 42% of the main results in Lean; credit left to the community; corrections as new versions, the old ones kept.

Worth copying: old versions stay readable; plain words about what is not checked. Ours already: a status word and the readers' reports beside each result. Lacking here: a human mathematician's reading, a Lean proof of any of the large-tree results, and one short paper with one claim. Suggestion: release one result, not the notebook.

**The author's pointer, 2 Jan 2027 (8:23 PM, 1 Jan, his time):** a single public post with everything behind it "isn't far off from how I might want to share info about the GTC once solved". The example was a post about computed drug candidates: one plain claim; what it means; counts of what was checked; what is inside; then, in replies, the links (repository, 20-page paper, Zenodo record) and a separate note for experts with "failure boundaries". For us that means having ready by then: the one-sentence claim, a short paper, a Zenodo record, a picture or GIF, a page that anyone can try, a list of what was and was not checked and by whom. The words of the post are his.
