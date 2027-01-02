# The declared target

**Target from 2 Jan 2027, 01:45 UTC: Van Bussel's conjecture for the nodes that are not leaves, in every large tree** (each can carry 0, apart from his exceptions). A finding of its own, stronger than "all large trees are graceful"; it does not close the gap below the size. Three cases below.

**Leaves are not part of the target, because they would be the whole conjecture** (corrected 2 Jan 2027). Take any tree T′, of any size, and a node p of it; hang a long bare path at p. The new tree is large, and by the leaf rule (README §15) the far end v of the path can carry 0 exactly when p can carry 0 in T′. So "every named *leaf* of a large tree, apart from the exceptions" says the same as "every named node of every tree, apart from the exceptions", and with it that every tree is graceful. ![a tree with p on 0, and the same tree with a path hung at p and its far end on 0](../figures/leaf_is_everything.png)


| case | state |
|---|---|
| many leaves and many other nodes | **Proved** for nodes that are no leaves ([Theorem M](proofs/theoremM_B.md), README §63). With Theorem N: every large tree with at least ηn nodes that are no leaves |
| few leaves | **Proved** for nodes that are no leaves ([Theorem N](proofs/theoremN_B.md), README §62), at most 10^−8832·n leaves |
| few nodes that are not leaves | one pile, next to it: **Proved** ([Theorem Z](proofs/theoremZ_B.md)). Distance 2 and more: [partly](zero_few_nonleaves.md), no referee yet; [further](zero_distance_finish.md) when v has a leaf two edges away; open otherwise. Two piles, fixed rest: [partly](zero_many_piles.md), no referee yet. Many piles: **Proved** ([Theorem MP](proofs/theoremG_B.md), README §64). Left then: giant piles. Three or more: [argument, repaired](zero_three_piles.md) (Theorem T′), linear size for every number of piles, [referee A](briefs/2027-01-02_three_piles_referee.md) next; the [first version](zero_giant_piles.md) did [not stand](../tools/meet/referee/theoremT_A.md). Two: [argument](zero_two_piles.md) for a fixed rest (Theorem TP), only D(a,b) excepted; [referee A](../tools/meet/referee/theoremTP_A.md) passes it with nine mends; the linear size is missing in some rows ([brief](briefs/2027-01-02_two_piles_linear.md)). One: **Proved** at a linear size next to the pile, and further away with enough helper branches ([Theorem OP](proofs/theoremOP_B.md), README §65); the others: no exception in 14,784 cases at distance 2 and 3, and on bare ways to 53 edges ([Observation](zero_one_pile_rest.md)), no argument yet ([brief](briefs/2027-01-02_one_pile_long_way.md)) |

For every size, the line that would prove the conjecture: [glue](spare_leaf.md) still stands, plant fails at 18 nodes, so a step for a root with one neighbour is missing. No unit on it until there is an idea that survives two stars with 6 to 10 leaves.

**1 Jan 2027, 13:43 UTC: step 1 is done.** Every tree with at least n₀ nodes is graceful, n₀ below a tower of 19 tens (**Proved**, [page](proofs/one_size.md), README §58). What is left is every tree from 36 nodes to there, or to 10^550000 if Long's claim holds.

**1 Jan 2027, 12:32 UTC: step 1 is claimed by someone else.** C. D. Long, [every tree with n ≥ 10^550000 is graceful](https://hexagonmath.org/2612.09063v4) (unrefereed; [found today](explicit_size_search_1jan.md)). So one written size for all trees is no longer a goal for its own sake. We finish the third case already running, as an independent and refereed route, [read Long's proof](long_bound_map.md) for the step that avoids our exponentials, and then put the effort where nobody has a claim: the trees from 36 nodes up to the cutoff.

## Current target (1 Jan 2027)

*The author, 1 Jan 2027, on the helm's list of options: "I want to maintain the overall directive of proving (or, disproving) the Graceful Tree Conjecture. Wherever you think the best path toward that is, follow it."*

Large trees are, as far as we can check, done by Folz (21 Dec 2026; his Lean proof built here, [record](folz_lean_check_1jan.md)), with no size stated. So what is left is **every tree below an unknown size.** The path, in this order:

1. **The size.** Where does "large enough" stop being a number, and which step makes it huge? **Answered 1 Jan: far too large for any computer check** ([map](cutoff_map.md)). [Can the tower be taken out?](no_gap_in_degrees.md): it comes from the order in which constants are chosen, not from a kind of node that cannot be placed (one reader, no lemma). [An opening for all degrees](opening_all_degrees.md): a complete argument by hand that one of the two sources of the tower is not needed. [Referee A](../tools/meet/referee/opening_A.md): no gap in the lemma itself, but as stated it does not fit the rest of the proof (parity first). [Version 2](proofs/opening_v2.md): its [referee](../tools/meet/referee/opening_v2_A.md) found no gap in the lemma; the lemma is **Proved** ([page](proofs/opening_B.md) §§2 to 6); the fit, parity included, has no circle once ω is fixed in advance. Next, [the supplies](proofs/supplies.md): they no longer depend on the cutoff; [referee A](../tools/meet/referee/supplies_A.md) passed them with small repairs; **Proved** ([page](proofs/supplies_B.md); the fit into Folz apart). [The contacts](proofs/contacts.md): [referee A](../tools/meet/referee/contacts_A.md) passed them with five repairs, no circle; [clean proof by reader B](proofs/contacts_B.md), no gap for a [fresh reader](../tools/meet/referee/contacts_fresh.md): Lemma Q **Proved**, Lemma C given the rest. [The reserve](proofs/reserve.md), two sentences about Folz that the proof leans on, is written out with explicit constants and **Proved** ([page](proofs/reserve_B.md)). **The middle case: Proved** ([page](proofs/middle_case_B.md), README §55), N(η) at most 16 exponentials. **Now: one written size for all trees**, by numbers for [long stretches](proofs/long_stretches_number_B.md) (**Proved**, N ≥ 10^5610·m, README §56) and [nearly all leaves](briefs/2027-01-01_few_nonleaves_number.md). Parity: in the same page, §10. If all four stand, the middle case has a tower of fixed height (estimate: ten to twenty exponentials). A [second program](opening_second_program.md) built version 1 on real trees of 10⁵ and 10⁶ nodes with small constants: no failure of substance.
2. **The method at real sizes.** From how many nodes on does placing most of the tree and finishing with a reserve work in practice, and what fails first? **Answered 1 Jan for simple rules:** numbering most of the tree fails first ([report](../src/reserve/REPORT.md)).
3. **A rule for every size** (the induction): a property every tree has that survives adding leaves, now with what 1 and 2 show; a fixed reserve was the first candidate and **fails**: the reserve needed grows with the tree ([report](../src/reserve/REPORT.md)). The [stocktake](rules_stocktake.md) of every rule we have tried leaves two with a stated missing step (R*, Conjecture B). [Where adding one leaf gets stuck](exceptions.md): two leaves at once clear every such case but one family at 12 to 15 nodes, from *some* labelling of the smaller tree; an induction needs it from the one it is given. Which two leaves always go back: **none found** ([§6](exceptions.md)), so this road is closed for now. [Fresh eyes](fresh_eyes.md) (**Proved**, [page](proofs/fixed_rules_B.md)): a small step that accepts every labelling by a fixed rule is only a shift, a large one exists (stretch by an odd number) but needs repeated branches. [Large rules](large_rules.md): leave a hole for an unknown tree; every tree of 5 to 14 nodes has such a cut for some root (Observation). [Two holes](two_holes.md): two large unknown parts cannot both have evenly spaced holes ([**Proved**](proofs/holes_B.md)), so cuts of this kind cannot be repeated. [Coarse tree](coarse_tree.md): equal easy pieces repeat with no growing condition (the core is Koh, Rogers and Tan 1980), but most large trees have no such cut. The candidates R* and Conjecture B stand. **Open again, 1 Jan:** the counting rule, "some leaf can be deleted without the number of labellings going up", with a partner for every labelling as the step to look for: **no small step** ([result](partners.md)), the distance grows with the tree. The set of all (spare number, spare length) pairs of a tree: **Fails**, it does not decide how two trees join ([result](waiting_pairs.md)). *At most one new leaf at v makes v a possible 0* (Observation to 24 nodes): the same as "a node next to a leaf can be 0", a part of Van Bussel's Conjecture 6; no step ([result](one_leaf.md)). **Live, 1 Jan:** [the path has the fewest graceful labellings](shift_order.md) of all trees with n nodes (**Conjecture**, README §59; all trees of 7 to 17), with trees of one size compared by Csikvári's shift. The average version is **Proved** ([page](proofs/path_mean_B.md)); next, [the j longest lengths](longest_lengths.md).
4. **Disproof:** kept in view. By Folz a counterexample cannot be large, by computer it has at least 36 nodes; so look where labellings are rarest for their size.

*Set aside:* more theorems for large trees; which large trees have an α-labelling (ours and worth a paper, but not on this path). The older options below stand as history.


*Decided by the author, 23 Dec 2026: **start with C, then B, then A.** C ended 23 Dec 2026 (ledger rows 210, 213: no order, no bounded repair; it left the piece layout). B's first unit (the piece layout) ended 23 Dec 2026 on its own end condition (row 216: no rule; one cut serves a falling share). Whether B as a whole is ended, and how to enter A given the wall in `src/deg3`, is put to the author. First unit of B was `notes/briefs/2026-12-23_piece_layout.md`. Move to B
when C meets its "ends the attempt" condition below (the helm says so in the ledger and tells the author), and
to A likewise after B.*

Every unit must serve one target, name its missing step, and say what would end the attempt.

## Option C (first; ended 23 Dec 2026): every tree is a few moves from a caterpillar

* **Hypothesis.** For every tree T and every node v that can carry 0, some graceful labelling of T with v on 0
  is reached from a graceful labelling of a caterpillar (or a spider centred at v) by at most k(n) moves, each
  move taking one edge to another position of the same length. No gap condition, no degree limit.
* **Step.** One move back: from a labelling of the simpler tree T2 in which the old and the new position of one
  edge have the same length, to a labelling of T.
* **Missing lemma, exactly.** For every T outside the easy families there is a T2, one move simpler in a fixed
  order, with a labelling satisfying that equal-length condition (and the further conditions later moves need).
* **Evidence (unrefereed, ledger row 202).** At 7 to 12 nodes, all trees: at most 3 moves; about 48 percent of
  T2's labellings lead back. A greedy walk Fails (3 percent at 20 nodes).
* **Ends the attempt if:** the number of moves needed, or the number of conditions carried, grows with n in a
  way no rule tracks (as it did inside α-labellings: 2 at 12 nodes, 12 at 30), or no order survives 16 nodes.
* **Score.** Share of random trees at 30 to 200 nodes built by rule, without search.

## Option B (second): all trees by shells and slot sets

* **Hypothesis.** Every tree is assembled by the joining rule from pieces whose roots take every slot they need
  (Theorem J, Corollary V, README §39), with one piece at the root allowed to have no gap (shell lemma,
  `src/two`, unrefereed; the rule itself is Classical, Koh, Rogers and Tan 1980, Theorem 5 with Corollary 7a).
* **Missing lemma.** A supply statement: enough pieces are full. Today's units (`src/pair`, `src/rehang`) show
  the shrinking inductions for it stall on rigid labellings.
* **Ends the attempt if:** the builder's rate at 200 nodes does not move by rule.

## Option A (third; current target): at most 3 edges per node, as a declared goal

* The slots Conjecture (README §41), which would answer Brinkmann et al. Question 6.2.1 from some size on.
  A published open problem in its own right; no written route from it to all trees.

* **First unit (23 Dec 2026), a route that does not shrink trees:** every position of every node of a
  caterpillar, `notes/briefs/2026-12-23_caterpillar_positions.md`.

## Either way

The short note for specialists (depth sets, Theorem J, Corollary V, balance and wide-node rules, the 19-node
example, the slots Conjecture) is being drafted in `notes/note_root_positions/`; it does not depend on the choice.

## The route to all trees, and the score (agreed with the author, 27 Dec 2026)

Two halves, as in the four colour theorem: (1) a list of things a smallest non-graceful tree cannot contain (first
entry: the Minimal counterexample statement of README §44, a class-C caterpillar of at least (3N+2)/5 nodes cut off
by one edge); (2) a proof that every tree contains something on the list. Small pendant pieces are unavoidable, large
ones are not, so the score of every unit is **how small a piece it lets us cut off or attach**. Three threads run
under this: every node of a lobster on chosen numbers (Option A); the small-piece step attacked directly; a referee
read of the public claims that all large trees are graceful. Briefs in `notes/briefs/2026-12-27_*`.
