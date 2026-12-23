# The classical statements, tested on small trees

**Found.** 47 statements, each with its source and exact hypotheses in Lean, tested by
[`classical.cpp`](../test/classical.cpp). As our notes quoted them, **eight fail**. Two are real errors about real
trees: [Cattell 2007](Zero.lean), Theorem 2 at the paths of 5 **and 9** nodes and Theorem 3 at the path of 5. The other failures are missing
small-case conditions or a misprint. With the repairs below no test fails.

*Correction, 23 Dec 2026.* An earlier version of this page said that Theorem 2 passed once the path of 5 nodes was repaired. That was
wrong: the centre of the path of 9 nodes fails too. The test program had counted 2 failures but printed only the first.
[The reader of the Lean statements](../../../tools/meet/referee/lean_statements.md) found it. The program now prints every failure and exits with an
error if a repaired statement fails.

**11 of the 47 are Proved in Lean** (the *Lean* column; Rosa's Theorem 3 and HKR's Theorem 4.1 are the same statement).

## What failed as quoted

| Statement | Smallest counterexample | Repair used in Lean |
|---|---|---|
| Cattell 2007, Thm 2 (same in Superdock Thm 2.8, ledger row 206): the centre of the path of 5 nodes misses only depth 0 | that node: it misses 0 **and 2**, D = {1}. Must be so: a depth set is symmetric ([`depthSet_symm`](../Defs.lean)). [Our note](../../../notes/note_root_positions/note.md) has it right | exception {0, 2} |
| Cattell 2007, Thm 2: no exception for the path of 9 nodes | its centre misses 1 **and 3**, D = {0, 2, 4} (hand argument in the [reader's report](../../../tools/meet/referee/lean_statements.md)) | exception {1, 3} |
| Cattell 2007, Thm 3: a node in the larger class, or any node when n ≡ 5, 9 (mod 12), can have any label in a graceful labelling | path of 5 nodes, label 2 on the centre. By hand: 0 and 4 must be neighbours, so 1 and 3 are the other pair, an edge of length 2; the edge from 2 to 0 or to 4 has length 2 as well | except this one case |
| Shiue–Lu 2012, Thm 2.2, as in ledger row 189 | q = 1: stars, 4 nodes | q ≥ 2, which the paper's abstract has: our quotation |
| Shiue–Lu 2012, Thm 2.3 | a node with one branch (the condition on two branches is empty), 2 nodes | at least 2 branches |
| Rosa–Širáň 1995, Thm 14: α-size ≥ 5(n+1)/7, n edges | 0, 1 and 2 edges (one edge: 1 < 10/7) | round down |
| Kotzig 1984, Lemma 1 and Thm 7 | one edge | at least 2 edges |
| Cattell's quotation of Flandrin–Fournier–Germa 1983, n nodes: labels 0 ≤ k ≤ n | k = n: no such label | k ≤ n − 1. The original is correct: there n counts edges (ledger row 215) |

Cattell's slips are in the paper as printed: the path of 5 nodes checked on page images (ledger row 208), the path of 9 nodes in the PDF text
(row 218). At 9 nodes Cattell's Corollary 1 then fails as well: in α-labellings the centre takes only even labels. For the other rows only the wording of our notes was available.

**Both versions are in Lean** ([`Printed.lean`](../Printed.lean)): the unrepaired one as `…_AsPrinted` (wording checked in the paper) or `…_AsQuoted`
(our notes), each **Proved** false with its witness; the repaired one under the plain name. Cattell's Corollary 1 for the same node, which
allows label 2, is there too, and so is the path of 9 nodes (`cattell2_printed_path9`).

One repaired definition: Cattell's Definition 5 prints negative depth as m − i, the paper's Example 4 uses m − 1 − i (m the number of nodes
in the class). The library uses m − 1 − i ([`negDepth`](../Defs.lean)).

## Wording to confirm

* **Huang–Kotzig–Rosa 1982, Theorem 4.2**: the statement is quoted from the page, but our notes do not define T(q1, q2, q3; 0). Read as: a
  centre with three neighbours that carry q1, q2, q3 leaves, and no leaf at the centre.
* Shiue–Lu 2012, Lemma 2.3: only equation (3) of its proof is in our notes; that is what is formalised.
* Shiue–Lu 2012, Theorem 2.3: the letter f is read as the number of nodes in the class of the centre. This fits their examples and all 646 cases.
* Brinkmann et al. 2012, Theorem 1.1: formalised as its consequence "parity property, so no α-labelling".

## The table

**Note, 23 Dec 2026:** Kotzig 1973, marked **unread** in three rows below, has since been read from a library scan (ledger row 221): the
joining rule is its Lemma 5, p. 273; depth sets of path ends Theorem 4, pp. 275–276; subdivision Theorem 6. The Lean statements have not
been compared with those pages.

"α n" = all trees to n nodes, using the exact depth set of every node; "g n" = the same with all graceful labellings.
*Lean*: **Proved** in Lean, or *stated*. A statement passing its test is an **Observation** here, whatever the paper proves.

| Lean name | Source | Read | Tested | Cases | Result | Lean |
|---|---|---|---|---|---|---|
| [`Rosa1967_Theorem2`](Rosa.lean) caterpillars | Rosa 1967, Thm 2 | OCR | α 16 | 8,384 | pass | stated |
| `Rosa1967_Theorem3`, [`HuangKotzigRosa1982_Theorem41`](Gluing.lean) diameter 4 | Rosa 1967, Thm 3; HKR 1982, Thm 4.1, pp. 40–41 | OCR; page images | α 16 | 360 | pass | [**Proved**](../Diameter4.lean) |
| `Rosa1967_Lemma1` parity for graphs | Rosa 1967, Lemma 1 | OCR | all graphs to 11 edges | 46,704 | pass | stated |
| `Rosa1967_Theorem5_graceful`, `…_alpha` 0 on a path | Rosa 1967, Thm 5; Rosa 1977 | OCR; 1977 page images (row 212) | paths to 20 nodes | 210 each | pass | stated |
| `HrnciarHaviar2001_Theorem3` diameter 5 | Hrnčiar–Haviar 2001, Thm 3 | original | g 13 | 411 | pass | stated |
| `HrnciarHaviar2001_caterpillarEnd` | Superdock Thm 2.13 | second-hand | α 16 | 50,204 | pass | stated |
| `BurzioFerrarese1998_Theorem3` subdivision | Burzio–Ferrarese 1998, Thm 3 | original | trees to 7 nodes (13 after) | 24 | pass | stated |
| [`Kotzig1973_joining`](Kotzig.lean) | Kotzig 1973 via Cattell Lemma 3 | **unread** | pairs to 7 + 7 nodes | 31,888 | pass | [**Proved**](../Joining.lean) |
| `Kotzig1973_pathEnds` | Kotzig 1973 via Cattell Lemma 1 | **unread** | paths to 20 | 20 | pass | [**Proved**](../Balance.lean) |
| `Kotzig1973_subdivision` finitely many | Kotzig 1973 via Superdock Thm 2.74 | **unread** | 117 families (tree to 7 nodes, edge) followed to 16 nodes | 117 | no failure once the edge is replaced by 3 or more edges; a finite test cannot settle it | stated |
| `Kotzig1984_Theorem5` never stuck | Kotzig 1984, Thm 5 | scan, OCR | to 10 edges | all | pass | [**Proved**](../KotzigOrder.lean) |
| `Kotzig1984_Lemma1` | Kotzig 1984, Lemma 1 | scan, OCR | to 10 edges | 1,022 | pass, repaired | stated |
| `Kotzig1984_Theorem6` | Kotzig 1984, Thm 6 | scan, OCR | to 10 edges | 10 sizes | pass | stated |
| `Kotzig1984_Remark3` | Kotzig 1984, Remark 3 | scan, OCR | to 10 edges | 1,023 | pass | stated |
| `Kotzig1984_Theorem7` | Kotzig 1984, Thm 7 | scan, OCR | to 10 edges | 184,202 | pass, repaired | stated |
| `Kotzig1984_Conjecture1` | Kotzig 1984, p. 204 | page image | connected to 10 edges, diameter to 8 | | pass; diameters 0, 1, 3, 6, 7, 9, 12, 14 against 0, 1, 3, 6, 10, 15, 21, 28 | **Conjecture** |
| [`KohTanRogers1979_Theorem7`](Gluing.lean) | KTR 1979, Thm 7, pp. 70–71 | original | pairs to 7 + 7 | 17,920 | pass | [**Proved**](../Gluing.lean) |
| `KohTanRogers1979_Theorem8` | KTR 1979, Thm 8, p. 71 | original | pairs to 7 + 7 | 38,846 | pass; also when the second tree is only graceful (71,272) | [**Proved**](../Joining.lean) |
| `ChenLuYeh1997_Theorem1` | CLY 1997, Thm 1 | OCR, garbled | pairs to 7 + 7 | 110,118 | pass | [**Proved**](../Joining.lean) |
| `HuangKotzigRosa1982_Lemma21` | HKR 1982, Lemma 2.1, p. 32 | page image | pairs to 7 + 7 | 17,920 | pass | [**Proved**](../Gluing.lean) |
| `HuangKotzigRosa1982_Theorem25` under 5 leaves | HKR 1982, Thm 2.5 | page image | g 13 | 286 | pass | stated |
| `HuangKotzigRosa1982_Theorem32` | HKR 1982, Thm 3.2 | page image | r + s ≤ 6 | 9 | pass | stated |
| `HuangKotzigRosa1982_Theorem33` | HKR 1982, Thm 3.3 | page image | 4 and 8 nodes | 4 | pass | stated |
| `HuangKotzigRosa1982_Theorem42` three stars under a centre | HKR 1982, Thm 4.2, pp. 42–43 | page image; T(…) **guessed** | g 13 | 23 | pass | stated |
| `HuangKotzigRosa1982_Theorem54` at most 4 nodes in one class | HKR 1982, Thm 5.4, p. 47 = Superdock Thm 2.71 | page image | g 13 | 604 | pass | stated |
| [`RosaSiran1995_Lemma1`](NoAlpha.lean) | Rosa–Širáň 1995, Lemma 1 | page image or OCR | trees to 12 nodes, every edge | 10,019 | pass | stated |
| `RosaSiran1995_Corollary9` | Rosa–Širáň 1995, Cor. 9 | page image or OCR | m = 3 to 6 | 4 | pass | stated |
| `RosaSiran1995_Theorem14` | Rosa–Širáň 1995, Thm 14 | page image or OCR | trees to 12 nodes | 987 | pass, repaired | stated |
| `ShiueLu2012_Theorem22` | Shiue–Lu 2012, Thm 2.2 | OCR | q = 2, k = 5 to 7 only | 3 | pass, repaired | stated |
| `ShiueLu2012_Corollary22` | Shiue–Lu 2012, Cor. 2.2 | OCR | k = 3, 4, 5 | 3 | pass | stated |
| `ShiueLu2012_Theorem23` | Shiue–Lu 2012, Thm 2.3 | OCR | α 16 | 646 | pass, repaired | stated |
| `ShiueLu2012_Corollary21` | Shiue–Lu 2012, Cor. 2.1 | OCR | α 16 | 360 | pass | stated |
| `ShiueLu2012_equation3` | Shiue–Lu 2012, eq. (3) | OCR | every α-labelling to 16 nodes | 15,826,913 | pass | [**Proved**](../Balance.lean) |
| `ShiueLu2012_Lemma26` | Shiue–Lu 2012, Lemma 2.6 | OCR | every α-labelling to 16 nodes | 15,826,913 | pass | stated |
| `Brinkmann2012_Theorem11` | Brinkmann et al. 2012, Thm 1.1 | text layer | α 16 | 14 | pass | [**Proved**](../Balance.lean) |
| `Brinkmann2012_Question621` | Brinkmann et al. 2012, §6.2 | text layer | 15 and 16 nodes | 3,542 | pass; theirs: 36 nodes | open question |
| [`VanBussel2004_Theorem3`](Zero.lean) | Van Bussel 2004, Thm 3 | original | g 13 | 25 | pass | stated |
| `VanBussel2004_Theorem5`, `…Theorem7_1`, `…Theorem7_2` | Van Bussel 2004, Thms 5, 7 | original | g 13 | 236, 213, 23 | pass | stated |
| `VanBussel2004_Conjecture4`, `…Conjecture6` | Van Bussel 2004 | original | g 13 | 2,288 | pass | **Conjecture** |
| `Cattell2007_Theorem2` | Cattell 2007, Thm 2 | PDF text; page image for the path of 5 | paths to 20 nodes | 210 | pass, repaired at 5 and 9 nodes | stated |
| `Cattell2007_Theorem3` | Cattell 2007, Thm 3 | text layer | paths to 20 nodes | 2,838 | pass, repaired | stated |
| `FlandrinFournierGerma1983` | Flandrin–Fournier–Germa 1983, Thms 1 and 2, p. 150, graceful part | page images (row 215) | paths to 20 nodes | 2,786 | pass. Odd paths below 9: only 3 nodes (node 2, label 1), 5 (node 3, label 2), 7 (nodes 2, 4, 6, label 3) fail | stated |

**The note's own statements** ([Which root positions occur](../../../notes/note_root_positions/note.md)), all **Proved** in Lean, tested as a check on the wording:

| Statement | Tested | Cases | Result |
|---|---|---|---|
| balance identity | every α-labelling to 16 nodes | 15,826,913 | pass |
| Theorem J, wide | α 16, every node and branch | 9,477 | pass |
| Corollary 1 | α 16, every node, branch and common depth | 1,055,024 | pass |
| Lemma 4 | α 16, every leaf | 244,692 | pass |
| Proposition 3, wide node | α 16, every node of a tree with an α-labelling | 482,586, of them 437 with k = 0 | pass |
| Corollary V, α form | α 16, every node whose branches can be hung in some order that fits | 400,505 | pass |
| Corollary V, last branch only graceful | g 13, the same | 26,394 | pass |

The reader's own program, written from the English, tests the same statements to 14 nodes and finds no failure either.

**Counts that agree with print:** trees without an α-labelling, 7 to 14 and 16 nodes: 1, 2, 5, 11, 22, 44, 82, 147; 432 (Brinkmann et al.,
Appendix A). Not 0-centred, 6 to 13 nodes: 1, 0, 2, 0, 1, 1, 4, 0; not 0-ubiquitous: 1, 1, 3, 3, 4, 5, 9, 9 (Van Bussel, Tables 1 and 2).

## How it was tested

```sh
cd lean/Graceful/test && g++ -O2 -fopenmp -o classical classical.cpp
./classical trees 15 13     # 46 s on 4 cores: alpha-labellings to 15 nodes, graceful ones to 13
./classical trees 16 10     # a few minutes: alpha-labellings to 16 nodes
./classical paths 20 ; ./classical pairs 7 ; ./classical kotzig 10 8 ; ./classical graphs 11   # seconds each
```

Every failure is printed; statements marked *(before repair)* are meant to fail, and the exit code is 2 if any other does.

The program is C++, written from the Lean statements by the same hand; `decide` is too slow for searches. So the test checks the
*mathematics* of each statement; that the Lean text says the same thing has to be read. The constructions
(`join`, `glue`, `comet`, `doubleStar`, `dPrime`) carry small `decide` checks in [`Shapes.lean`](../Shapes.lean).
Nothing is stored: every table is rebuilt in minutes.
