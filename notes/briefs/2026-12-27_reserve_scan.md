# Brief: finishing with a reserve, a coarse scan (27 Dec 2026)

**Target.** The route to all trees (`notes/target.md`, last section): a direct attack on the small-piece step.
Twenty local inductions are recorded (leaf by swaps, bounded moves, peels, universal lines, towers, corner leaves,
re-hang, three levels: ledger rows 7–25, 36–38, 61, 73–96, 118, 125, 135–136, 157, 207–213, 329, 336; README §7–11,
§28–32, §38); README §32 has a Proved wall (no property carried by leaf or pair steps with v fixed and finitely many
bases reaches all trees), and rows 207, 213 leave the least repair after one leaf move between a constant and
C·log n. All of these keep exactness at every step. This unit tries the other kind: stay inexact until the end, then
finish exactly once. No attempt of ours of this kind was found (search of 27 Dec); outside: Montgomery, Pokrovskiy,
Sudakov (Ringel; §1–2 read), Adamaszek, Allen, Grosu, Hladký 1608.01577 (partly read; §5.1 suggests absorbing),
Dumas aiXiv 2612.03218 (reserve and absorbers; `notes/papers_read_7.md`, unchecked), Younso 2612.01789 leaf-density
case (being mapped today: `notes/briefs/2026-12-27_large_trees_claim_map.md`), Superdock Cor. 5.10, B. Liu, Younso
2611.01141 (leaves at one node; thresholds), `src/leg3` Theorem A, `src/repair` §7 ("a reserve"; its parity rule).

**The idea (GLOSSARY "Reserve", `figures/reserve_finish.png`).** Set part of the tree aside (the reserve R).
Give the rest (the core) a loose numbering: numbers in 0..n−1 all different, lengths all different. Finish: number R
so that the missing lengths appear exactly once on free numbers.
* R = leaves (spread over the tree, not at one node): the finish is a marriage problem, leaf with parent on p takes
  a missing length d if p+d or p−d is free; all leaves and lengths matched, numbers distinct (a 3-way matching in
  general; a plain bipartite matching once the free numbers are in bijection with choices: say which).
* R = pendant 2-paths, then long bare paths: the finish threads a path through free numbers; our placement theorems
  (README §42–44; Cattell 2007 for paths) say how free the ends are.
* Unavoidable side (classical counting, write it out with constants): a tree on n nodes has at least n/(4k) leaves
  or at least n/(4k) disjoint bare paths of k nodes. Check the constant by program on all trees to 18 nodes.

**Measure (scan coarse, then dense; write the expected result before reading each one).**
1. Leaves as reserve. For random trees and for the hard families of this notebook (spiders with equal legs,
   `0 1^k` caterpillars, Van Bussel's class, trees with no α-labelling, the towers of README §32) at n = 30, 60,
   120, 250, 500, 1000 and leaf share λ = all leaves, half of them, a quarter, 10, 3: core numbered by a fast
   randomised rule (try three: longest edge first; uniform random injective with distinct lengths; a rule that keeps
   the free numbers and missing lengths spread evenly), then an exact matching finish. Report the success rate as a
   table n × reserve size, and above all **how the least reserve that works grows with n** (constant, log n, share
   of n). Exhaustive at n ≤ 12: for every tree and every set of r leaves, does SOME core numbering finish? Least r.
2. The same with pendant 2-paths, and with one bare path of k nodes (pendant or inner) as the reserve: least k.
3. What blocks a finish when it fails: a parity or counting obstruction (state it as a lemma and test it), or
   nothing visible.
Tables to the scratch store (`tools/scratch`), with the rebuild command in the write-up.

**Missing lemma, exactly.** A rule for the core's loose numbering under which Hall's condition for the finish holds
for every tree with a reserve of the unavoidable size. The scan is to say whether that is plausible and for which
reserve; a proof attempt (Opus) follows only if the least reserve stays bounded or grows like log n.

**Ends the attempt if:** the least reserve that works is a fixed share of n for some family at every size tried
(name the family and the share), for all three kinds of reserve.

**Deliver.** `notes/reserve_scan_27dec.md` opening with the growth law found, a Words table, one or two pictures
in `figures/` (script in `src/figs/`), code in `src/reserve/` with one command. A fifth of the unit is yours.
One Sonnet session; report ONCE to the parent (the new helm). Branch `claude/youthful-keller-1aenwz` only; pull
before push; nothing to main; no PR. Never print the scratch token.
