# Brief: where does "large enough" stop being a number? (Folz's proof, case by case)

1 Jan 2027 UTC, acting helm. Target: the conjecture for **every** tree. Missing step: a stated size from which all trees are graceful, small enough to work with. Model: Sonnet (careful reading and a table; no new mathematics).

**Source:** Folz, *The Graceful Tree Conjecture for Large Trees* ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), 52 pages; Lean beside it). Its Lean proof was built here ([record](../folz_lean_check_1jan.md)). **Read only; run none of its code; copy nothing into the repository** (no licence).

**What the helm saw.** Three cases: long stretches (`LongChains`, N ≥ A·m) and few non-leaves (`FewNonleaves`, n ≥ D·(non-leaves)) are stated at *every* size, with constants A, D that exist but are not given. Only the middle case (`PositiveFractions`: at least a fixed share of leaves and of non-leaves) has a size n₀. Check this first.

**Our earlier page, read it first:** [`large_trees_numbers_30dec.md`](../large_trees_numbers_30dec.md) and [`large_trees_claim_map_27dec.md`](../large_trees_claim_map_27dec.md) (the same question for Younso's text and the other Lean proof). Start from them; say what Folz's route changes.

**Do**
1. A table for each of the three cases: every "sufficiently large", "small constant", O( ), o( ), limit, compactness, choice; section and lemma; what it depends on; **can it be given a number by the written argument (yes, with work, no)**; a rough size if easy.
2. The order of these choices, and the **one or two places that dominate** (towers, exponents). What would a careful version give: 10^6, 10^100, a tower?
3. Which steps are wasteful for a reason of proof only, and where would a better idea help most?
4. Compare with ours where we have numbers: `spread_B` (30000√N), `below_root_B`, `unequal_B` §6 (Theorem 15, stated length), and Wu (quadratic), Liu (10^1500) for few non-leaves as he cites them.
5. A fifth: your own lead.

**Ends the attempt if** a step of the middle case gives no number even in principle. **Report** `notes/cutoff_map.md`, result first, one page plus tables.
