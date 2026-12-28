# Brief: referee A on ALPHA4 (degree-4 lobsters, letters 012abcde) (28 Dec 2026)

**Target.** `src/lobster/ALPHA4.md` (row 362): lobsters with at most 4 edges per node whose spine nodes have at most one branch, or two of which one is a single leaf and the other has at most
2 leaves, have an α-labelling unless parity property or one of 201 listed trees. An infinite class with nodes of 4 edges: part of Option A. **Missing step:** nobody but its author has read it.
**Model: Sonnet**, a new session: the first referee pass looks for a gap or a counterexample by program. About 4 hours.

Write your list of expected weak places before reading the code. You may read the page, `DEG4.md` §1 to §3, §6 to §8 and the rows; **write your own programs from the text before opening `auto.cpp`, `indep.cpp`, `table.h`, `check_rows.py`.**
1. **The words.** Is every lobster of the class a word over `012abcde` for some spine (both ends leaves, short spines, a branch that may itself be taken as spine)? Count the trees of the class for 5 to 20 nodes by a
   definition of your own and compare with the words up to isomorphism.
2. **The joins.** Prove each join used (ring step; shared spine node; reversal; a first stretch with the cap; the far end leaf) in a few lines, α-property included. Test each on 1,000 random pairs of rows, whole labelling from the definition.
3. **Dropping larger sets.** Is a state (set of rows part-way, parity kind, number of nodes up to 28) complete, and is "smaller set, SAME parity kind, and which node counts" the rule really applied? Try to build a word dropped wrongly.
4. **Your own walk** on `abcde` and `012abcde` with plain programs: own rows reader, own join, own order of search. If memory is the wall, walk with a smaller sub-table that still accepts everything (try: fewer rows often do), and save THAT certificate; it is worth having.
5. **The parity family.** The obstruction by hand for every size, and that the walk excuses exactly the trees with the property, not more. Every excused word at 28 to 40 nodes in a sample of 2,000: no α-labelling by complete search where feasible, property holds from the definition for all.
6. **At most 27 nodes** rests on an Observation: how many programs, was it exhaustive for this class? Rerun for the class with your own solver as far as an hour allows; confirm the listed exceptions of the class have none, a second way.
7. 1,000 whole trees built by YOUR programs, 28 to 1,000 nodes, tested from the definition.
8. **Prior work, one hour.** LITERATURE.md first, then a web search (standard mode): α-labellings of lobsters or of trees with maximum degree 4; Brinkmann, Crevals, Mélot, Rylands, Steffen 2012 (their Question 6.2, quote it exactly, and whether anyone answered part of it);
   caterpillars with one path of 2 or more per spine node; antichain or transfer-matrix methods for labellings. Verify the reference De Wulf et al. 2006. List hits with links in the report.
Report in `tools/meet/referee/alpha4_onA.md`: verdict first (stands / stands with repairs / gap), then each point with what was checked and what was not; an exact list of what remains machine-only. Repairs of wording may be made in ALPHA4.md; a gap is described, not repaired.
**Ends if:** a counterexample or an unsafe drop is found: report at once. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. Never write Proved. A fifth is yours.
