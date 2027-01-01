# Brief: which rule for every size is still alive? (stocktake, then try to kill the best three)

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3: a property stronger than graceful that every tree has and that survives adding leaves (or some other step from smaller trees to larger ones). Model: Sonnet (reading our own notes, then small programs).

**Why a stocktake.** Steps 1 and 2 are answered. A size from Folz's text cannot meet a computer check ([map](../cutoff_map.md)). A loose numbering finished by a reserve needs a reserve that grows with the tree ([1 Jan](../../src/reserve/REPORT.md); already seen on [27 Dec](../reserve_scan_27dec.md), which the helm should have weighed before launching the second run). Both are methods for large trees only. What is left is an induction, and we have tried many; the list is spread over dozens of pages.

**Prior work: this is the job.** README §§7 and 33 to 48, `notes/target.md` (older options), `notes/odd_ideas.md`, the ledger `tools/meet/FINDINGS.md`, `src/catpos/`, `src/jump0/`, `src/climb*`, the building game (`EACH_ONCE`, `LADDER`), `notes/rainbow_26dec.md`, `notes/reserve_mod_k_30dec.md`, `LITERATURE.md` (stronger conjectures in print: every number at every node, inner labellings, k-gracious, rotatable, same-side).

**Do**
1. **One table.** Each candidate in one plain sentence; dead (smallest counterexample, link) or alive (checked to what size, link); how a leaf or branch would be added; the exact step that is missing. Group those that say the same thing.
2. **Common causes of death.** What killed most of them: parity, stars, the last few lengths, a special small tree? One paragraph. A new candidate has to get past these.
3. **The best three alive,** ranked by how close the missing step is, not by how far they are checked. Also allowed: a new one that the table suggests, and a *counting* form (every tree has at least so many labellings of some kind, a number that a leaf can only push up).
4. **Try to kill the three**: all trees to 12 or 13 nodes, then big awkward ones (equal legs, combs, binary, few busy nodes). Expected result written first. About a minute per run, in parallel parts.
5. For a survivor: try the step by hand on the smallest interesting tree and say exactly where it sticks.

**Ends the attempt if** nothing alive has a stated missing step; then say so, that is a result too. **Report** `notes/rules_stocktake.md`, result first, one picture of the best survivor on a real small tree beside its linear diagram.
