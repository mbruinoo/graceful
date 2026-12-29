# Referee A on `src/cubic3/THREE_STEPS.md` (29 Dec 2026)

**Verdict: stands, with wording repairs (made). No gap and no counterexample found.** Status on the page stays Observation: there is no reader B.

Programs, written from the page before any program in `src/cubic3/` was opened: [`work_three_steps_A/`](work_three_steps_A/).
Expected weak places, written first: [`expected_weak.md`](work_three_steps_A/expected_weak.md); none of them turned out to be a fault.
Rows: scratch store `cubic3/three_steps_rows_29dec.txt.xz`; SHA-256 unpacked matches the page.

| Point | What was checked | Result |
|---|---|---|
| 1 words | By hand: a spine node has one branch, so 11 letters; node counts. By program ([`small.cpp`](work_three_steps_A/small.cpp)): all trees with at most 3 edges per node to 22 nodes, filtered by "some leaf-to-leaf path, all within 3 steps (no full fork on it)", against the words up to isomorphism | every count agrees, 2 to 22 nodes, both classes; 368,386 with `k`, 366,268 without |
| 1 exceptions | every word of each tree without a labelling | five trees at 8, 9, 10, 10, 12 nodes, as stated; the page's `ie je ke` use 3-step letters (`ke` even the excluded fork) although the trees are lobsters: rewritten |
| 2 joins | Ring join, turning round, cap stretch: the proofs of the degree-4 page use nothing about the letters; re-read by hand. The far end leaf is the last letter `e`, a turned cap. [`whole.cpp`](work_three_steps_A/whole.cpp), each result tested from the definition | 1,000 + 1,000 turned rows ok; 30,001 ring joins ok (16,174 with a turned row; 686 chains begin with a cap row) |
| 3 dropping | State = open rows, done places, parity state, node count capped at 22. Cover: subset of rows, `n' >= n`, same or dead parity; same argument as Lemmas 5, 6 there. Excuse needs tree at most 22 nodes, strictly below what the cap hides. Kept states are never removed and all are tested, the empty set included | safe. Their `walk.cpp` and `indep.cpp` read after mine ran: agree with this. `walk` defaults to places below 7 without `Q0=16` (stricter, not unsafe); `run.sh` sets it |
| 4 own walk | [`walk.cpp`](work_three_steps_A/walk.cpp) on all rows: own reader (each row also tested, [`rowcheck.cpp`](work_three_steps_A/rowcheck.cpp): 4,818,423 rows, 0 wrong), turned rows, minimised trie, antichain | **closed**: 4,524,244 states, 0 refused, 169,119 row classes. No smaller sub-table was needed or sought |
| 5 parity | By hand: leaves' colour is odd (1 or 3 edges), the other has exactly 2; so spine nodes alternate `e` and a branch whose first node has one child, which must be bare: `(eb)^t e e`; the count condition is t odd. Holds for every spine of such a tree. Control: the walk with the parity excuse off (`NOPAR=1`, output [`nopar.txt`](work_three_steps_A/nopar.txt)) | only refused word `ebebebebebee` (t = 5, 23 nodes; longer ones are dropped behind it) |
| 6 small | complete search of every tree of the class, all 11 letters, to 22 nodes | without a labelling: the five, and `ebee`, `ebebebee`; nothing else |
| 7 whole trees | 1,000 random words, 23 to 1,000 nodes, spelled from the rows, tested as sum labelling and as α-labelling | 1,000 built, 0 wrong, 0 not spelled |

The counts also agree with Brinkmann and others, Table 1 (all trees with at most 3 edges per node with no α-labelling: 1, 1, 1, 2, 1, 1 at 7, 8, 9, 10, 12, 15 nodes).

**By hand:** words, joins, parity, the dropping argument. **Machine only:** the rows exist; the walk closes; the trees of at most 22 nodes (two programs each now).
**Not checked:** their programs were read in part and not rerun (`walk.cpp`, `table.h`, `indep.cpp`, `check.py`, `parity.py`, `whole.cpp`, `convert.py`); their state counts; the row-finding programs (not needed); the full fork `k` (§5, out of scope).

## Page repairs
Exceptions rewritten in `e a b c`; Question 6.2.1 quoted and narrowed to its degree-3 half; "first infinite class" to "an infinite class";
Morgan "thesis" to report TR05-01, graceful not α; the "extend P" sentence dropped (P is already leaf to leaf); the parity property's count condition named.

## 8. Prior work (a short search; not a full one)
Question 6.2.1, quoted from the verified transcription (AI readers) of [Brinkmann, Crevals, Mélot, Rylands, Steffen 2012](https://dmtcs.episciences.org/569) (the question goes on: a yes would give α-deficit at most 1).
Their search covers all trees with at most 3 edges per node to 36 nodes. Nothing found that states this theorem. Nearest hits:

* [Bonnington, Širáň 1999](https://onlinelibrary.wiley.com/doi/abs/10.1002/(SICI)1097-0118(199905)31:1%3C7::AID-JGT2%3E3.0.CO;2-Y) and Brankovic, Rosa, Širáň 2005 (as cited by Brinkmann and others): lower bounds on α-size for at most 3 edges per node, not α-labellings. Not opened.
* Morgan 2005 (TR05-01), Theorem 3: graceful, 3-distant with a perfect matching. Read in [our notes](../../../notes/literature_inner_25dec.md).
* [Uniform k-distant trees](https://matematika.utm.my/index.php/matematika/article/download/579/572) (2013) and "wind chimes" ([Involve 2021](https://msp.org/involve/2021/14-4/p08.xhtml)): special shapes, graceful. Search summaries only.
* [Relaxed graceful trees, arXiv 1402.0196](https://arxiv.org/abs/1402.0196): states conjectures on 3-distant trees. Search summary only.
