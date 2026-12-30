# Brief: every claim in one Lean file (30 Dec 2026)

**Model:** Sonnet. **Time:** two hours. **Files:** `lean/Statements.lean`, `lean/statements.json`, `lean/STATEMENTS.md`. The author asked for this one.

**Why.** A mathematician should be able to check *what* we claim by reading one short file, and a program should check that our Lean proofs prove exactly that. The way of working is that of [constantterm/gln](https://github.com/constantterm/gln)
(`Challenge.lean` and `comparator.json`); the program is Lean's [comparator](https://github.com/leanprover/comparator) (check its name, licence and version yourself; run it only in this container). Write our own files; copy nothing.

1. **Part A, proved in Lean already.** Inventory `lean/`: for each theorem that stands for a README result, its Lean statement restated in `Statements.lean` from Mathlib alone (`SimpleGraph`, `IsTree`, one definition of graceful, the one in `GTCStatement.lean`;
   α-labelling), proof `sorry`. First choice: README 43.6 and 43.7 (lobsters; as theorems about trees), Theorem J, diameter 4. Where our Lean theorem speaks of lists of edges, not of `SimpleGraph`, say so; bridge it if `Graceful/Bridge.lean` makes that cheap.
2. **Part B, stated only.** The results Proved on paper, with no Lean proof: README 45 (k = 6, 7), README 46 (both theorems), and the main theorem of 43.10. Marked in the file: *statement only, proved on paper, link*. Test each definition: `decide` or `example`
   on a small tree that has the property and one that has not (for k-gracious the length is taken with its sign, first colour minus second).
3. **Run the comparison** for part A. Allowed axioms: `propext`, `Quot.sound`, `Classical.choice`. Files that use `native_decide` (43.6, 43.7) need one more; list them apart, do not hide it, and say what it means to trust it.
4. `STATEMENTS.md`: one table (plain sentence, Lean name, README section, checked by Lean or on paper, axioms), at most a page, readable by someone who has never used Lean.
5. If Lean or Mathlib cannot be fetched here, say which host is blocked and deliver the files uncompiled and marked so.

**Known loose end:** the definitions of `ThreeSteps` have not been read by a person or a second session; read them against README 43.7 and report any mismatch first.

**Ends** when part A is compared (or shown not to be possible, with the reason). Statuses are not changed by the worker.
