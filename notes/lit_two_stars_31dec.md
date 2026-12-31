# Prior work for the exact theorem with two big stars (31 Dec 2026)

**Not found** outside the unrefereed all-large-trees claims (Gnang; Younso). In what was searched, every exact graceful result with two
leaf-heavy nodes on an arbitrary tree asks for leaves at least **linear** in the core; [our theorem](proofs/two_stars_B_31dec.md)
asks for n^(1−c), under degree and cherry conditions. Dumas's claim does not contain it.
[Brief](briefs/2026-12-31_two_stars_search.md). 20 searches; no outside code run; a partial search.
"read" = statement read in the source's own text (not its proof); "fetched" = statement as reported by the page-reading tool;
"earlier notes" = taken from our reading notes, not reopened today.

## Nearest results first

| source | statement in one line | contains ours? | read |
|---|---|---|---|
| [Younso, 2612.01813v1](https://hexagonmath.org/2612.01813v1) | two nodes with at least 16000·n new leaves each on any n-node core: graceful (all leaf counts: about 2^35·n² edges) | no: leaves linear in the core | fetched; earlier read in full; AI-written, unchecked |
| [Liu, 2612.24069](https://arxiv.org/abs/2612.24069), Thm 1.3, 1.6 | two nodes with ≥ 1680n+2549 leaves each: graceful; any leaf vector once edges ≥ 10^1500·n | no: same | [earlier notes](papers_read_6_liu.md) |
| [Younso, 2611.01141v1](https://hexagonmath.org/2611.01141v1) | any core, graceful once edges ≥ 3,955,201·n^7 | no | fetched |
| [Superdock, 1403.1564](https://arxiv.org/abs/1403.1564), Lemma 5.4 | enough leaves at one fixed node: graceful, no bound | no | [LITERATURE](../LITERATURE.md) |
| [Dumas, aiXiv 2612.03218](papers_read_7.md), Thm 8.1 | n/a pendant paths of 2 edges, n/a nodes of degree ≥ 8, few edges at high-degree nodes: 0-rotatable | no: needs linearly many pendant 2-edge paths (ours needs none) and m_k ≤ n/D, which two stars of n^(1−c) leaves do meet, so the two overlap | earlier notes |
| [Younso, 2612.01789v4](https://hexagonmath.org/2612.01789v4); [Gnang, 2202.03178](https://arxiv.org/abs/2202.03178) | every large tree is graceful | **yes, if right**; see [claim map](large_trees_claim_map_27dec.md) | earlier notes |

## (1) Many leaves, decompositions

| source | what it gives | graceful? | read |
|---|---|---|---|
| [Allen, Böttcher, Clemens, Taraz, 1906.11558](https://arxiv.org/abs/1906.11558) | perfect packing of degenerate graphs, max degree o(n/log n), linearly many leaves, into quasirandom graphs; Ringel for almost all trees | no: a packing, not cyclic lengths on a line | abstract, fetched |
| [Keevash, Staden, 2004.09947](https://arxiv.org/abs/2004.09947) | any large tree decomposes quasirandom graphs | no: no cyclic or graceful statement seen | search summary |
| [Montgomery, Pokrovskiy, Sudakov, 2001.02665](https://arxiv.org/abs/2001.02665) | Ringel for large n by cyclic shifts (rho-type, on a circle) | no: lengths on a circle | [earlier](lit_nearly_31dec.md) |
| [Adamaszek and others, 1608.01577](https://arxiv.org/abs/1608.01577); [Letzter, Pokrovskiy, Williams, 2511.11331](https://arxiv.org/abs/2511.11331) | approximate graceful | no: not exact | earlier notes |

## (2) Leaves needed to make any tree graceful

Best in print for **leaves at chosen nodes of an arbitrary tree**: linear in the core at two nodes (1680n, Liu; 16000n, Younso);
linear in total at every node with a huge constant (10^1500, Liu). Liu's notes also quote a Wu result with 1568n+2 (not opened).
Not found: a sublinear number for any large class of cores. Our corollary (m^(1−c′) leaves) is sublinear, for cores of bounded degree
type with many cherries.

## (3) Splitting a set into pairs with prescribed sums (referee A's lead)

* **Name:** *numerical matching with target sums* (a form of numerical 3-dimensional matching, Garey–Johnson SP16). It is strongly
  NP-complete, also with distinct inputs (Hulett, Will, Woeginger), so there is no usable criterion for arbitrary sets and sums
  ([Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching); search summary, paper unread).
  A lemma must use that Z and the sums are random-like.
* Tool that may fit: [Müyesser, Pokrovskiy, random Hall–Paige, 2204.09666](https://arxiv.org/abs/2204.09666): random-like sets in a
  large **group**, matching exists unless the sum condition fails (search summary, unread). Not the integers; transfer not checked.
* Group analogues with prescribed differences: [Karasev, Petrov, 1005.1177](https://arxiv.org/abs/1005.1177) (prime fields);
  [2611.32557](https://arxiv.org/abs/2611.32557) (F_2^n, claimed). Search summaries only; neither applies to an interval.
* Marica–Schönheim and Skolem/Langford: no statement about this splitting seen.

## (4) Does any claim contain the theorem?

Only the two all-large-trees claims. Dumas assumes linearly many pendant 2-edge paths and linearly many nodes of degree ≥ 8, so e.g.
a tree of nodes of degree ≤ 7 with two big stars is ours and not his. Liu and Younso's two-node theorems assume linear leaf counts.

## Also seen

[Müyesser, Pokrovskiy, 2509.05280](https://arxiv.org/abs/2509.05280) (read: introduction to p. 4): exact harmonious labelling
(sums, mod n) of all large **bounded-degree** trees; for unbounded degree they could not even conjecture the characterisation.
It is the nearest exact-by-random-methods theorem for a sister problem.

## Rows for LITERATURE.md (not entered)

| source | bears on | what was read |
|---|---|---|
| Younso, [2612.01813v1](https://hexagonmath.org/2612.01813v1), two-node threshold 16000n | exact two-stars theorem | main statement, fetched |
| Allen, Böttcher, Clemens, Taraz, [1906.11558](https://arxiv.org/abs/1906.11558) | many leaves; packing, not graceful | abstract |
| Müyesser, Pokrovskiy, [2509.05280](https://arxiv.org/abs/2509.05280) | exact sister result (harmonious, bounded degree) | introduction |
| Numerical matching with target sums (Garey–Johnson SP16; Hulett, Will, Woeginger) | finish with no star | search summary |
