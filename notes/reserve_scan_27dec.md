# Finishing with a reserve: coarse scan (27 Dec 2026)

**Growth law (Observation, 60 to 1000 nodes, random trees).** Set r leaves aside, number the rest loosely once, then
finish exactly. The r at which one loose core in ten finishes is about **14, 22, 32, 50, 87** at 60, 120, 250, 500,
1000 nodes. That is about 0.9·n^(2/3) (0.9·√(n·log n) fits nearly as well). It is **not bounded and not log n**, and
it is **not a fixed share of n** (23% of the nodes at 60, 9% at 1000; a random tree has about 37% leaves).

![share of loose cores that finish, and the reserve needed against tree size](../figures/reserve_growth.png)

**Worst families.** Combs (the core is a path that the core rules cannot number; about a fifth to a third of the
nodes set aside, none at 1000), and spiders with √n legs of √n nodes (too few leaves; every reserve tried fails).
Both are limits of what was tried: neither is a proved obstruction. The brief's end condition (a fixed share for
all three kinds of reserve) is therefore not formally met.

**Verdict for the brief.** No proof attempt as an Opus unit. The brief asked for a bounded or log n reserve and the
scan found a power of n. A reserve that is a fixed share of the tree, which the counting fact below guarantees, is
more than enough in these runs, but turning that into a proof means a random-numbering argument for large n only
(the method of Montgomery, Pokrovskiy, Sudakov and of Adamaszek and others), not a route to all trees.

The idea on one small tree ([Reserve](../GLOSSARY.md#reserve)):

![leaves set aside, the rest numbered loosely, then each leaf married to a missing length](../figures/reserve_finish.png)

## Words

| word | plain meaning | example |
|---|---|---|
| reserve, r | the pieces set aside: r leaves, r pendant paths of 2 nodes, or one bare path of r nodes | five leaves |
| core | the rest of the tree | the other seven nodes |
| loose core | the core numbered with different numbers and different arc lengths, some of 1..n−1 unused | picture, top |
| free numbers, missing lengths | what the core did not use | r of each when the reserve is r leaves |
| finish | number the reserve with exactly the free numbers so its arcs have exactly the missing lengths | picture, bottom |
| uni, lf, lfm, lfg | four rules for the loose core: at random; longest arc first; longest first but leaving some middle lengths unused on purpose; lfm, plus a long length the core cannot take goes to a reserve leaf at once | |

## 1. Leaves as the reserve

**One core** (the measure that does not depend on how long one retries). Reserve at which 1 core in 10 finishes,
among cores passing the parity and pairing tests of section 3 (tables `rate_lfg.txt`, `rate.csv`):

| nodes | 60 | 120 | 250 | 500 | 1000 |
|---|---|---|---|---|---|
| random trees, lfg | 14 | 22 | 32 | 50 | 87 |
| random trees, lfm | 15 | 25 | 36 | 68 | none up to 190 (0 of 40) |
| spiders with legs of 3 nodes, lfm | 13 | 21 | 36 | 48 | at most 75 |
| combs (`0 1^k`), lfm | 15 | 25 | core rarely built | core rarely built | |
| random trees, lf | 21 | 51 | more than 104 | | |
| random trees, uni | never finished | | | | |

* **The rule for the core matters more than the reserve.** Longest first (lf) needs about 40% of n, that is,
  more leaves than there are. Leaving middle lengths unused on purpose (lfm) brings it to a power of n. Uniform
  random never finished: it leaves long lengths unused, which almost nothing can supply.
* lfm's failure at 1000 nodes was mostly one thing: a few lengths above 0.75·n skipped early in the core. lfg
  removes it.
* "1 in 10" is a lower bound on the share: a finisher that gives up counts as a failure (at 1000 nodes it gave up
  on about a third of cores).
* Combs: the core is a path, and the greedy rules cannot number it unless many lengths may be skipped, so it is
  rarely built (with lfg, none in millions of tries at 500 nodes with 95 leaves aside). The least reserve seen with
  retries is about a fifth to a third of n (48 at 250, 150 at 500, none up to 470 at 1000). This is a limit of the
  core rule, not of the finish.

**With retries** (lfm; 8 trees, 5 s of retries each; 4 trees at 1000; least reserve at which half the trees finish;
`scan.csv`). These depend on the time allowed; the small entries are just search by random restarts.

| nodes | 30 | 60 | 120 | 250 | 500 | 1000 |
|---|---|---|---|---|---|---|
| random | 3 | 3 | 23 | 38 | 60 | 120 |
| legs of 3 | 3 | 3 | 23 | 30 | 48 | 75 |
| comb | 3 | 14 | 23 | 48 | 150 | more than 470 |
| √n legs of √n nodes | 3 | 3 | all leaves fail | all fail | all fail | all fail |

**Spiders with legs of 2 nodes** (they have no α-labelling), leaves as the reserve, one core per tree
(`spider2_leaf.txt`): most or all of 20 finish with 15 to 20 leaves at 60 nodes, 30 at 120, 41 at 250, 83 at 500, so
they behave like random trees. Their pendant 2-paths are a much worse reserve: with retries the least was 6 and 14
at 30 and 60 nodes, and from 120 nodes on even nearly all of the paths failed.

The last row is the worst family: such a spider has only about √n leaves, fewer than the finish needs, and its
pendant 2-paths and single leg fail the same way. Its guaranteed reserve is many bare paths, which were not tested.

Van Bussel's class (leaves at the two ends of a path) behaves erratically (3 leaves suffice at most sizes because
longest-first is then nearly forced; more than 300 failed at 500). The towers of README §32 and paths have three
leaves or fewer, so only paths apply to them.

## 2. Paths as the reserve

* **Pendant paths of 2 nodes**, one core, lfm, random trees: 9, 13, 19 paths at 60, 120, 250 nodes (about √n).
  At 500 and 1000 nodes all runs failed (not diagnosed; lfg was not written for paths).
* **One bare path of k nodes** (pendant or inner) is a poor reserve. The free numbers have to be threaded in one
  order, and nearly every core leaves some missing length with no pair. It finished only through very many
  retries (paths and three-leg spiders up to 120 nodes, inner paths up to 60), and never at 250 nodes or more for
  the k tried. A longer path did not help.

## 3. What blocks a finish

1. **Parity** (proof). In a graceful labelling the lengths add up, mod 2, to the sum of degree × number. If every
   reserve node has odd degree (leaves), both sides are fixed by the core, so the core either passes or can never be
   finished. It kills about half of the cores (small trees: 9% to 46%). Pendant 2-paths contain even-degree nodes
   and escape it.
2. **Pairing** (proof; leaves). Each leaf arc has length |f − p| (f its number, p its parent's). So the sum of the
   missing lengths lies between the cheapest and the dearest pairing of the free numbers with the parents'
   numbers: sorted in the same order, and in opposite orders. With lf cores, whose missing lengths are short, this
   rejected half of the parity-good cores at 250 nodes; lfm and lfg cores almost never fail it.
3. **A length or number with no partner.** The main blocker in most runs that failed: some missing length d has no
   parent p with p+d or p−d free. In the cases examined it was a long length.

Nothing else was visible: the remaining failures are the finisher giving up.

## 4. The counting fact (classical), with a constant

A tree on n nodes has at least n/(4k) leaves or at least n/(4k) disjoint bare paths of k nodes (nodes of degree 2).
Proof: with ℓ leaves there are at most ℓ−2 nodes of degree 3 or more, so at least n−2ℓ+2 nodes of degree 2, lying in
at most 2ℓ−3 maximal bare paths; cutting those into pieces of k nodes gives at least (n−2ℓk+3k−1)/k pieces, which
is at least n/(2k) when ℓ < n/(4k). Checked on all trees on n ≤ 18 (`tables/unavoidable.txt`).
Note that the bare paths may be inner; the scan's 2-node paths were pendant.

## 5. Small trees, exhaustive (n ≤ 10, not 12)

"Does some core numbering finish" is automatically yes wherever the tree is graceful, so what was counted instead
is the share. All trees on n ≤ 10, every set of leaves: every set has a finishing core; among parity-good cores the
share that finishes falls from about half (1 leaf) to 15% (4 or 5 leaves set aside at 10 nodes) and rises again; the worst single
case is 0.24% (`tables/allcores_small.txt`).

## 6. Not done

Many inner bare paths as the reserve; lfg for path reserves; a core rule that can number a long path (combs);
n = 1000 for path reserves; reserve shares "half" and "quarter of the leaves" as separate columns (the threshold
tables replace them). No literature search beyond the brief's; no referee.

## 7. A sink on number 0 (added after the map of Younso 2612.01789)

**Observation: it did not lower the reserve needed** (random trees, lfg, one core, 100 trees per cell,
`tables/sink.txt`; [the map](large_trees_claim_map_27dec.md) describes the sink: a leaf under a node numbered 0 has
length equal to its own number). Cells where 1 core in 10 or so finishes, finished out of 100:

| nodes, leaves aside | 60, 15 | 120, 25 | 250, 36 | 500, 57 |
|---|---|---|---|---|
| no sink | 30 | 43 | 21 | 40 |
| the node with most reserve leaves on 0 | 18 | 53 | 29 | 44 |
| the same, with its leaves' values kept unused by the core | 4 | 25 | 15 | 35 |
| half the reserve planted at one node | 0 | 0 | 0 | 0 |
| planted, node on 0, values kept unused | 0 | 0 | 0 | 0 |

* A leaf on the 0 node can only take a number y that is both free and a missing length y, and a loose core leaves few
  such values. Keeping s values unused for it works, but those s leaves then add no freedom to the finish: what counts
  is the leaves spread elsewhere. With the reserve doubled so that the other half is large enough, planted trees do
  finish again (60 and 120 nodes, `designed-extra` and `plant-extra`).
* **Parity** does not explain the other failures: cores failing the parity test are thrown away before the finish
  and counted separately. The finish was already the matching of triples (leaf, free number, missing length).
* Not tested: a core built by Younso's random process, which is what their sink is designed for.

## Reproducing

`sh src/reserve/run.sh` (some hours on 4 cores). Program: `src/reserve/reserve.cpp` (cores, the tests of section 3,
and the finisher: exact cover on a random block of the unplaced pieces). Tables: `src/reserve/tables/`, also in the
scratch store as kind `stat`, run `reserve: src/reserve/run.sh` (one row per table line; `data.table` names the file).
Time limits are wall-clock, so counts move a little between runs.

## Expected, written before each measurement (and how it did)

* Parity kills about half of all loose cores when the reserve is leaves (the finish's parity is fixed by the core);
  not with pendant 2-paths or bare paths.
* A first-moment count says a core whose free numbers and missing lengths look random needs a reserve of order √n
  (expected number of finishes is at most about (2r²/(e²n))^r). So: least leaf reserve ≈ c·√(n·log n), neither
  bounded nor log n, but not a fixed share of n either. Same for 2-paths and bare paths.
* Longest-edge-first cores (missing lengths are the short ones) do better than uniform ones by a constant factor.

Second expectation, written before the one-core measurement (the least reserve found with retries depends on the
time allowed, so measure the chance that ONE loose core finishes): the reserve at which that chance passes 1/10
grows like a power of n between 1/2 and 1 (the pairing condition between parents and free numbers suggests about
n^(2/3) when the missing lengths are short), the same for random trees, legs-of-3 spiders and combs.

Third expectation, before the 1000-node one-core cells: the 1-in-10 reserve is 90 to 140 for random trees and 60 to
100 for legs-of-3 spiders (a power of n near 0.6), not a third of the leaves.

How they did: parity and "a power of n, not a fixed share" held. √(n·log n) and n^(2/3) are both still possible.
"lf cores do better than uniform by a constant factor" was too weak: uniform never finished, and lf is itself much
worse than lfm. The 1000-node expectation held (87 for random trees; at most 75 for legs of 3).

Fourth expectation, before the sink test (a node with several reserve leaves numbered 0, after the helm's note on
Younso 2612.01789): in random trees, where the largest such node has only a few leaves, the needed reserve drops by
under 15%; with half the reserve planted at one node it drops more, perhaps 30%; the growth stays a power of n.

Fifth expectation: a sink helps only if the core is told to leave the same s values unused as numbers and as
lengths; then the planted tree should behave about like the unplanted one (no large gain below it).

The sink expectations failed: no drop of 15% or 30%. The fifth held only in that the designed version is no gain.
