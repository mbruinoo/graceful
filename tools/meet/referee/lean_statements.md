# Do the Lean statements say what the English says?

**Found.** Every theorem proved in [`lean/Graceful`](../../../lean/README.md) says what the notebook says it says: no empty hypothesis, no
off-by-one, no definition that makes a theorem trivially true. Three are weaker than the *paper* they are named after (below).
**One statement that is not proved but is called "repaired" and "pass" is false:** `Cattell2007_Theorem2`, at the middle
node of the path of 9 nodes. Lean now proves it false ([`Check.lean`](work_lean_statements/Check.lean), three standard axioms).

Reader: one session, 23 Dec 2026, who wrote none of the files. The proofs were not read; Lean checks them.

## 1. The path of 9 nodes

`Cattell2007_Theorem2` ([`Zero.lean`](../../../lean/Graceful/Classical/Zero.lean)) says every node of a path takes every position of its class,
with exceptions at 5 and 6 nodes and at the two ends of paths of 4s + 1 nodes. The middle node of the path of 9 nodes takes only positions **0, 2, 4** of 0 … 4.

**By hand, position 1.** Call the nodes v1 … v9, with v5 on position 1.
1. By `kotzig_pathEnds`, p(v1) + p(v9) = 4. The balance identity then leaves p(v3) + p(v5) + p(v7) = 6, so p(v3) + p(v7) = 5.
   Position 1 is taken, so v3 and v7 have {2, 3}, and v1 and v9 have {0, 4}. Say v1 has 0.
2. The sum 0 needs an edge from position 0 to position 0. The only neighbour of v1 is v2, so v2 has 0.
3. The sum 1 is 0 + 1 or 1 + 0. The first is another edge at v1, and there is none. The second joins v5 to v2, which are not neighbours.

Position 3 falls by reversal. Positions 0, 2, 4 occur (program).

**Why it was missed.** The writer's program does find it: `./classical paths 16` prints `C07 Thm 2 depth sets … failures 2  first: path of 5 nodes`.
`report()` shows only the first failure of each kind; the second one is this. (The program tests the version with 0 alone missing at 5 nodes, so
1 failure was expected.)

**Whose slip.** Our transcription of Cattell's Theorem 2 (ledger rows 206, 208) and Superdock's quotation
([arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Theorem 2.8, HTML version read for this report by a helper) both list no exception at 9 nodes.
So it is probably in the paper, a second slip next to the path of 5 nodes. I have not seen Cattell's page. (Superdock's list has its own slip:
there P_n has n edges, and "adjacent to a leaf of P_6" should be the path of 6 *nodes*.)

**Observation.** With this exception added, the list is right for all paths to 17 nodes ([`paths.cpp`](work_lean_statements/paths.cpp)).

**Not changed by me; proposed.**
* `Zero.lean`, `CattellMissing`: add `∨ (n = 9 ∧ v = 4 ∧ (t = 1 ∨ t = 3))`. `cattell2_printed_false` stays true as it is.
* `STATUS.md`: "With the repairs below nothing fails" and the row `Cattell2007_Theorem2 … pass, repaired` are wrong. So is ledger row 208,
  "with it both theorems hold for every path to 18 nodes", for Theorem 2. (Theorem 3 repaired holds to 12 nodes in my run.)
* `classical.cpp`: print every failure, or test the repaired list.
* Cattell's Corollary 1 is then also wrong at 9 nodes: in α-labellings the middle node takes only even labels.

## 2. Verdicts

"Same" means SAYS THE SAME as the [note](../../../notes/note_root_positions/note.md), README §39 and §41, and the table of `lean/README.md`.

| Theorem | Read back in plain English | Verdict |
|---|---|---|
| `join_pos`, `kotzig_joining` | Two graphs with positions; b's distance from the far end of its class equals c's position. Then the graph with the edge bc has positions, and b keeps its own. | Same as note §2 (a); STRONGER in allowing any graphs. The paper's "equal depth" is our reading; Kotzig 1973 is unread |
| `join_graceful` | X has a gap g under every edge, C is graceful, and b is as many steps from the gap as c's label. The join is graceful, and b keeps its label if it is on the low side. | Same as note §2 (b) |
| `chenLuYeh1` | The same without "b keeps its label". | Same as our notes. Not comparable with the page, whose formulas are garbled in our copy |
| `kohTanRogers8` | The two cases (i), (ii), with "interlaced" under the extra condition. Labels from 0, theirs from 1: every shift checked by hand. | Same as `papers_read_5.md` |
| `join_isTree` | Two trees and an edge between them are a tree. | Same |
| `kohTanRogers7` | c with label 0 is laid on b, the last label of the low class: graceful, and α if C is α. | Same, but WEAKER in one point: "T is a tree" is nowhere in Lean for `glue` (for `join` it is). One case checked by `decide` |
| `huangKotzigRosa21` | The same with 0 on both nodes. | As the line above |
| `balance` | Connected graph with positions: Σ (deg v − 1)(2p(v) − (size − 1)) = 0, in the integers. | Same (doubled) |
| `shiueLu3` | Tree, s below n: Σ (edges of length at most s at v) × (depth of v) = s(s − 1)/2. | Same as the note |
| `brinkmann11` | A tree with the parity property has no α-labelling. | Same as the note; WEAKER than the paper's Theorem 1.1, an equality of two parities for every labelling. Said in `STATUS.md`, not in the README table |
| `kotzig_pathEnds` | Position of one end = depth of the other, for every path with at least 1 node. | Same |
| `kotzig5` | A forest on 0 … n with only edges longer than l, no two equally long: some two labels at distance l are not yet connected. | Same as "never gets stuck", for one step; STRONGER in not asking that every longer length is present. WEAKER than the paper: "and gives every graceful tree" is a remark in a comment |
| `kotzig5_strong` | The same without "forest". | Same |
| `corollary1` | A common d gives positions far(X) − 1 − d and near(C) + d; and the class of b has far(X) + near(C) nodes. | Same |
| `theoremJ` | (X, b) full, D(c) contains 0 … far(X) − 1, near(C) ≤ far(X): the join is full at b. | Same as the note's wider form |
| `theoremJ_full` | Both full and near(C) ≤ far(X) ≤ far(C). | Same as README §39 |
| `corollaryV_alpha`, `corollaryV` | One node with a list of branches hung on it, last one first in the list; each root takes position t_i, the sum of the earlier near's; the last may be only graceful with its root on label t_m. Then v has 0. | Same. The tree is *built* by hanging; "every tree at v is such a build" is not in Lean (plain, but used when reading it) |
| `lemma4` | New leaf on c: the leaf can have position 0 exactly when c can in C. | Same, with the same remark |
| `wideNode`, `wideNode_sqrt`, `wideNode_zero` | h ≤ 2 + k + √(2k(a − 1)); first form with a whole number s, s² ≤ 2k(a − 1); last form k = 0. | Same. The cut-off subtractions never cut off (proved in `Check.lean`) |
| `rosa3`, `hkr41` | A tree of diameter 4 that is not a caterpillar has no α-labelling. | Same. The other half of "exactly when" (caterpillars have one) is only stated in Lean, as the README says |
| `path5_label`, `path5_depth` | Label 2 is never on the centre; any position it takes is 1. | Same. "1 does occur" was missing; it is in `Check.lean` |
| `cattell2_printed_false`, `cattellCor1_printed_false`, `cattell3_printed_false` | The printed forms fail at the centre of 5 nodes. | Same as rows 206, 208. The first is false for a second reason, 9 nodes |
| `flandrin_printed_false` | Even n or n ≥ 9 nodes, label k ≤ n: false, there is no label n. | Same as Cattell's sentence, but the name blamed the wrong paper: **fixed**, §3 |
| `shiueLu22_quoted_false`, `shiueLu23_quoted_false`, `rosaSiran14_quoted_false`, `kotzigLemma1_quoted_false`, `kotzig7_quoted_false` | The ledger's wordings with the small case left in. Edges against nodes checked: a leg of q edges is q new nodes; 5(n + 1)/7 with n edges is 5·(nodes)/7. | Same as the ledger wording, which is what the names say |

**Definitions.** `PosAlpha` asks for *different* sums, the note for the sums 0 … n − 2 once each. For a tree these agree (n − 1 different numbers below
n − 1); for a graph that is not a tree `PosAlpha` and `IsGraceful` ask less. Every notebook statement is about trees, so nothing is lost.
`far`, `near`, `Full`, `depthSet` (all labellings, both names of the classes) match the note. `isAlpha_iff_exists_pos` ties them to Rosa's definition.

## 3. The label

[`Printed.lean`](../../../lean/Graceful/Printed.lean): the false sentence is now called `Cattell2007_quoting_FlandrinFournierGerma_AsPrinted`, and its comment says
the original is correct (row 215) and the misquotation is Cattell's. The theorem keeps its name `flandrin_printed_false`, which `lean/README.md` lists.
Reading n as edges does not rescue the sentence: it then fails at n = 2, 4, 6. `lake build`: exit 0, 56 axiom lines, all with the three standard axioms, no `sorry`.
Left as they are: `STATUS.md` and the head of `Zero.lean` still call Flandrin–Fournier–Germa 1983 (and `STATUS.md` Rosa 1977) **unread**; rows 212 and 215 say read.

## 4. My own small cases, from the English

[`english.cpp`](work_lean_statements/english.cpp) puts nodes on positions one at a time, tree by tree; the writer's program lists labelled trees edge by edge.
All trees on 2 to 14 nodes (graceful labellings to 12):

| Statement | Cases where the hypothesis holds | Wrong |
|---|---|---|
| balance; eq. (3) for every s | every α-labelling; 602,057 | 0 |
| wide-node bound | 68,072 pairs (tree with an α-labelling, node), k > 0 in 67,771 | 0 |
| Theorem J, wide; both full | 1,712; 1,654 | 0 |
| Theorem J with either size condition dropped | 35,808; 29,870 | 4,518; 4,449, first at 5 nodes: both are needed |
| Corollary 1 | 105,000 | 0 |
| Corollary V, α; last branch graceful | 39,483; 7,207 | 0 |
| Lemma 4 | 20,299 | 0 |
| diameter 4, not a caterpillar; parity property | 156; 7 | 0 |

**Against the writer's program:** both give 602,057 α-labellings to 14 nodes, 1,296,235 graceful labellings to 12, and 1, 2, 5, 11, 22, 44, 82, 147 trees
without an α-labelling at 7 to 14 nodes. Its Theorem J test counts otherwise (1,878: per node and branch, not per rooted tree). **It has no test of Corollary V, Corollary 1,
Lemma 4 or the wide-node bound**; here they have one. The note's counts come out again: 25,049 full of 32,973; last step 836 and 810; Corollary V 4,407, 3,567, 2,389 of 4,757.

[`printed.py`](work_lean_statements/printed.py): paths to 12 nodes from the English; the exception list of Flandrin, Fournier and Germa comes out exactly; Kotzig's Theorem 5 to 7 edges.

```sh
cd tools/meet/referee/work_lean_statements
g++ -O2 -fopenmp -o english english.cpp && ./english 14 12   # 50 s on 4 cores
g++ -O2 -o paths paths.cpp && ./paths 17 ; python3 printed.py # seconds
cd ../../../../lean && lake env lean ../tools/meet/referee/work_lean_statements/Check.lean
```

## 5. Not checked

The Lean proofs; the papers themselves (I compared with our notes and ledger; only Superdock was opened); the statements of `Classical/` marked *stated*, except the three on
paths; `Nest.lean`, `LegsFirst.lean` and the files without Mathlib. Gluing was tested only by one `decide` and the writer's program. One reader.
