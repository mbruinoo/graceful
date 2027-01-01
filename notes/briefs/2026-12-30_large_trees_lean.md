# Brief: check the Lean proof that every sufficiently large tree is graceful (30 Dec 2026)

**Not launched (30 Dec 08:28):** the auto mode permission check refused the deputy's session launch (reason given: "Undermining Oversight"). Nothing was run. Needs the author's approval given where the launch happens.

**Model:** Sonnet (building, comparing, reading). **Time:** three hours, most of it the build. **File:** `notes/large_trees_lean_30dec.md`; a row in `LITERATURE.md`.

**Why.** Our map of 27 Dec ([`large_trees_claim_map_27dec.md`](../large_trees_claim_map_27dec.md)) found one of the four cases of Younso's claim complete on paper and left the other three open. The same weekend a Lean 4 proof of all four was posted:
[walidelkersh/large-trees-graceful](https://github.com/walidelkersh/large-trees-graceful) (Apache 2.0, about 156,000 lines). The helm looked at it by key words on 30 Dec: no `sorry`, no `native_decide`, no added axiom, no macros seen; not built. If it stands, what is left of the
conjecture is: give the size a number, then all trees below it. That would change our target.

1. **Read the statement first.** `Graceful` and `MainStatement` in `LargeTrees/Reduction.lean` against our `lean/GTCStatement.lean`. Prove the two definitions equivalent in a small file of our own, if that is short.
2. **Build it in a throwaway folder** outside our repository, nothing of ours reachable from it, no credentials in the environment. Look at `lakefile.toml` and `test/` before running anything. Then the axioms, `leanchecker`, and Lean's `comparator` against a statement file **we** write
   (as in `lean/STATEMENTS.md`). Say exactly what ran and what did not (time, memory). If it cannot be built here, say which limit stopped it.
3. **Where does the size stop being a number?** The proof takes a sequence of growing counterexamples. List every step that only gives "from some size on" (compactness, limits, choice), case by case, and say for each: could it be given a number by the known method, and roughly how large. This is the part worth most to us.
   No attempt to do it: a list.
4. Copy no code into our repository.

**Status rule:** ours stays "claimed, computer-checked by its author" until 1 and 2 are done here; then "computer-checked, also by us", with the preprint and the formaliser credited. It is not our result in any case.

## Second proof to check (added 1 Jan 2027): DONE the same day, by the helm, with the author's go ([record](../folz_lean_check_1jan.md))

Folz, [Altifina-Dev/graceful-tree-lean](https://github.com/Altifina-Dev/graceful-tree-lean), 21 Dec 2026, Lean 4.24.0, 1,142 modules, no licence shown (so nothing of it is copied). Same steps 1 to 3, in its own throwaway folder; if time allows only one, **take this one first**: a written paper of 52 pages goes with it. Statements read by the helm on 1 Jan: `Cut.Quantitative` in `Cut/Reduction.lean`, `Realizes` in `Cut/Invariant.lean` say what the paper says; the definition of the edge length (`G57/Rainbow.lean`) and of leaves was not opened. Report also Proposition 1.4 (`Cut.Count.balanced_chains`) and Corollary 1.2 (`Cut.alpha_small_leaves`), which contain results of ours. For step 3: A₀ and c there are said to be absolute; can a number be read off?
