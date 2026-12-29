# Referee A on `src/cubic3/k/K.md`: the full fork (29 Dec 2026)

**Verdict: stands, with small wording repairs (made). No gap, no unsafe step and no counterexample found.** Status on the page stays Observation: there is no reader B.

So: every tree with at most 3 edges per node that has a leaf-to-leaf path with all nodes within 3 steps of it has an α-labelling, except five small trees and the parity trees. My programs
([`work_three_steps_k_A/`](work_three_steps_k_A/)) were written from the page and the ten-letter proof file and run before any program in `src/cubic3/` was opened.
Expected weak places, written first: [`expected_weak.md`](work_three_steps_k_A/expected_weak.md); none turned out to be a fault.
Rows: `src/cubic3/k/rows11.txt.xz`, SHA-256 unpacked `42113d2acfff6790428ef90f0c134d9e599cae7d0e18a9c142773091bd01d07b`.

| Point | What was checked | Result |
|---|---|---|
| 1 what `k` changes: words | By hand: the eleven letters are all the branches of depth at most 3; `k` has 8 nodes. By program: [`words.cpp`](work_three_steps_k_A/words.cpp) (all words to 22 nodes, up to isomorphism) against [`small.cpp`](work_three_steps_k_A/small.cpp) (all trees with at most 3 edges per node, filtered by "some leaf-to-leaf path with all within 3") | the counts agree at every size from 2 to 22 nodes (368,386 trees; 368,387 with the one-node tree) |
| 1 turning, ring join | By hand: neither proof looks inside a letter; a turned row reverses the order of the letters and keeps each branch. By program: every block, turned ones included, re-tested from the definition | all pass |
| 1 parity | By hand: in a parity tree one colour has exactly 2 edges at every node. A spine node of that colour carries no branch (`e`); a branch at a spine node of the other colour starts in the 2-edge colour, so its first node has one child. `k`'s first node has 3 edges. So `k` adds and removes no parity tree | agrees |
| 1 threshold | The state holds min(22, n), tree size n+1; excuse only at n ≤ 21, so only trees of at most 22 nodes. A cover needs n′ ≥ n; adding the same letter keeps that under the cap, whatever the letter's size | safe |
| 2 rows | Own reader and own definition test ([`walk.cpp`](work_three_steps_k_A/walk.cpp)) | 17,610 rows (12,770 `B`, 4,840 `T`), 0 wrong |
| 3 walk | Own walk, all eleven letters, all places; dropping rule as in the proof file (subset, at least as many nodes, same or dead parity); every kept state tested | **closed**: 361,903 states kept, 0 refused. The empty set is never reached |
| 3 parity control | Parity excuse off ([`nopar.txt`](work_three_steps_k_A/nopar.txt)) | only refused word `ebebebebebee` (parity, 23 nodes; longer ones are dropped behind it) |
| 3 control | The same walk with every row containing `k` removed | refused (first: `kfke`): the walk does notice missing rows |
| 4 small trees | Own complete search of **every tree of the class to 22 nodes** (all of them; to 18 by backtracking alone, from 19 a swap search first, each labelling tested) | without a labelling: the five (8, 9, 10, 10, 12 nodes) and the parity trees of 7 and 15; nothing else |
| 4 exceptions | `ie je ke adae aiae` against `abee acee acae aceee acbee` up to isomorphism | the same five trees; `ke` = `acae` |
| 5 whole trees | 1,000 random words, `k` drawn with chance 9% to 97% (56% of letters overall), 24 to 1,002 nodes, joined from rows, edges compared with the word's tree, tested as sum labelling and α-labelling | 1,000 built, 0 wrong, 0 not spelled |
| their programs | After mine: `walk.cpp` (places 0 to 15, which only restricts joins), `indep.cpp`, `check.py rows` and `check.py build` rerun on `rows11` | closed (431,030 and 429,830 states), 0 refused, 0 wrong |

## 6. Wording, the question, prior work

* **Statement.** It says what is proved: the class is "there is a leaf-to-leaf path P with every node within 3 steps", any one such path, no full-fork condition. (A path that is not leaf to leaf extends to one, so "path" would also do.)
* **Repairs made in K.md:** the five exceptions written as in the ten-letter theorem (`ie`, `je`, `ke` use three-step letters although the trees are lobsters); "which have none"; "one such path is enough"; referee link.
* **Not changed (outside this brief):** README §43.7, `THREE_STEPS.md` §5 and the one-file proof still exclude the full fork. If reader B passes, they need updating.
* **Question 6.2.1** (Brinkmann, Crevals, Mélot, Rylands, Steffen 2012), degree-3 half, for this class only: yes. All five exceptions have at most 12 nodes, so from 13 nodes on a tree of the class lacks an α-labelling only by parity. The degree-4 half is not touched, nor trees farther than 3 from every path.
* **Prior work** (two web searches and our notes; not a full search): nothing stating this theorem found. [Brinkmann and others](https://dmtcs.episciences.org/569) checked all trees with at most 3 edges per node to 36 nodes (computer); [Dumitru, Nacu 2607.12597](https://arxiv.org/abs/2607.12597) (abstract only) concerns graceful labellings of comb-shaped binary trees and spiders.

## What remains machine-only, and what was not checked

* **Machine only:** the rows exist; the walk closes; the trees of at most 22 nodes. Each has now two programs or more.
* **By hand:** the words, turning, ring join, parity, dropping rule. No further computation was replaced by a written argument: the walk has 360,000 states and the small cases 368,386 trees.
* **Not checked:** how the rows were found (K.md's "How it was found" and "Dead ends"); `widen.cpp`, `grow.cpp`, `fix.cpp`, `rows.cpp`; `check10.sh` and `rows10`; their `small.cpp` and `check.py small` (my own search covers the same trees); no Lean.
