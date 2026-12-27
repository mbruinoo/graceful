# The public claim that every lobster with at most 4 edges per node is graceful

27 December 2026. One reader, one session, no helpers. Claim: `sparklesviii23/solved-conjectures`, folder [`results/graph-theory/bermond-degree-four`](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/graph-theory/bermond-degree-four) ([issue 59](https://github.com/sparklesviii23/solved-conjectures/issues/59)), dated 13 Dec 2026, read at commit `814487a0` of 25 Dec. Brief: [here](../../../notes/briefs/2026-12-27_degree4_claim_check.md).

## Verdict

1. **The claim stands by our check.** Every row of their table is right, and the table serves every word of the class. This was shown in two ways: by their own induction, programmed again from their notes, and by a closure over all words that uses neither their induction nor their list of 1,317 words. No gap and no repair needed. So every lobster with at most 4 edges per node is graceful, at every size.
2. **Their exception list is exact for this table.** The last spine node gets label 0 for every word except the four families `eb`, `0b`, `da`, `dc` followed by any number of bare nodes. There it gets each of 1, 2, 3, 4.
3. **Own lead: the gap with every arc above it survives both of their joins.** But α fails for infinitely many of these lobsters, so no table can give α for all of them. The lasting exceptions seen are the ones with the parity property of Brinkmann et al. 2012. The α table is **not closed**.

**Status: Observation** (one session, not refereed; not Proved or Classical here). It is computer-assisted: the argument below is by hand, the finite part is not.

## What is claimed

**Class.** Quoted: "Every finite lobster tree of maximum degree at most four has a graceful labeling. The result has no bound on the number of vertices." No further condition. The spine is a longest path among those within 2 steps of every node, so its ends are leaves. A spine node carries at most two branches. Each branch is one node with 0, 1, 2 or 3 leaves.

**Encoding.** One end of the spine is the cap. Each later spine node is one letter: `0`…`9` for two branches with (0,0), (0,1), (0,2), (0,3), (1,1), (1,2), (1,3), (2,2), (2,3), (3,3) leaves; `a`, `b`, `c`, `d` for one branch with 1, 2, 3, 0 leaves; `e` for none. The other spine end is just a last `e`.

**What is proved by induction.** Take the tree of a word, with its cap. The *exit* (last spine node) can have label 0; for the four families it can have each of 1, 2, 3, 4.

**Certificate.** Blocks (labelled pieces with a place for the first and the last spine node), whole trees with the cap, and a list of 1,317 words, the only word ends for which one block alone may not do.

**Their Lean file** proves five small identities about label arithmetic and says so. It covers neither the table nor the theorem.

## The argument, checked by hand

* **Bridge join.** Old tree on I nodes, exit at label p. The block's two colours are numbered from 0, its edge sums are 0, …, m−2, and its first node has number p. One colour goes below the old tree in reverse, the other above. The new edge has length I, the block's edges I+1, …, I+m−1. This is Younso's ring lemma ([our reading](younso_table_check.md)). Right.
* **Shared-node join** (not in Younso). Exit at label 0, block entered at number 0, and the two are the *same* node. Turn the old labels round, so the node is the top old label I−1; the block's edges get I, …, I+m−2. Right. It lets a spine node with two branches be split: one branch stays in the old tree, the other comes with the block. This is the new idea at 4 edges per node.
* **Reading a block backwards** (numbers turned over in each colour) swaps entry and exit. Right.
* **Bare runs.** A run of m bare nodes keeps place p when m ≥ 2p+1, except perhaps m = 4p+1. Right: two or more runs of 2p+1 to 4p nodes add up to every m ≥ 4p+2. Built and tested for p ≤ 4, m < 200.
* **Why finitely many cases are enough.** Take the shortest end part of the word that is not on the list. It is one letter, or a letter, a bare run and a listed word. The part before it is smaller, so it has its label by induction. Three cases for that part: ordinary; one of the four families; or one of the single letters `e`, `0`, `d`, where keeping one branch would *make* a family word. Long bare runs reduce to a finite range because one pair of blocks serves every run from some length on. I found no missing case, and every step uses fewer nodes.

## The finite part, checked by our own programs

None of their code was run. Programs: [`work_degree4_claim/`](work_degree4_claim).

| Check | Result |
|---|---|
| Rows, from the definition ([`rows.py`](work_degree4_claim/rows.py)) | 45,789 block rows (45,498 keys) and 9,092 trees (to 48 nodes): **0 wrong**. The 291 extra block rows are repeats of a key, harmless |
| Same test on a copy with 400 rows spoiled | all 400 found |
| Their induction, re-implemented ([`induct.py`](work_degree4_claim/induct.py)) | **nothing open**; 442,658 bare-run cases, 2,350 whole-tree cases (their number too) |
| Same with the whole trees removed, or rows cut to 8 letters | fails at once, as it should |
| Closure over all words, no induction, no word list ([`close.cpp`](work_degree4_claim/close.cpp)) | **closes** at 2,449,726 states; every word is served; no label 0 exactly for the four families, and those have all of 1, 2, 3, 4 |
| Encoding ([`encode.py`](work_degree4_claim/encode.py)) | trees from words = lobsters grown leaf by leaf = lobsters among all trees, for each n ≤ 13 (732 at 13) |
| Whole trees joined from their rows, tested as labellings ([`build.py`](work_degree4_claim/build.py)) | all 54,240 words of 1 to 4 letters and 22,000 long words, to 2,215 nodes (about 94% over 50 nodes): **0 wrong, 0 not built** |
| Without their table: complete list and search ([`whole.cpp`](work_degree4_claim/whole.cpp)) | all lobsters with at most 4 edges per node to **22 nodes** (931,043 at 22) are graceful |

**How the closure is argued.** Read a word from the cap. Remember which rows are part-way through, and from which place each began. That is a finite set, so there are finitely many states. The next state depends only on the present one and the next letter. A two-branch letter also asks whether the word with one branch kept reaches label 0; if so, the other branch may start a block. If every state reached has a place for the exit, every word has a graceful labelling. The only bare-run rows added are ours, of at most 16 nodes.

## Own lead: α

**The joins keep it.** Suppose every arc of the old tree is above one gap. Both joins put one colour below everything and the other above, so every new arc is above that gap too. The exit must be turned by its side, not by its label. In the shared join the exit has label 0, is turned to the top, and belongs to the upper colour. A block used first, with no old tree, is itself an α-labelling. So, as with Younso, only the *start* rows matter; of their 9,092 whole trees only 100 qualify.

**How far it goes.** With 51,307 start rows of our own (words to 13 nodes, [`start.cpp`](work_degree4_claim/start.cpp)), 4,468 of 4,500 random long words got an α-labelling, tested on the whole tree. The closure was stopped at 3,000,000 states: **undecided**. The 32 misses are mostly periodic words such as `8080…`. None has the parity property. One of them (31 nodes) was then labelled by direct search, so these are limits of this table, not known exceptions.

**Exceptions, by complete search** (lobsters with at most 4 edges per node and no α-labelling):

| nodes | ≤6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lobsters | 13 | 9 | 18 | 35 | 74 | 155 | 337 | 732 | 1,612 | 3,543 | 7,840 | 17,332 | 38,429 | 85,168 |
| no α-labelling | 0 | 1 | 2 | 4 | 7 | 11 | 16 | 21 | 23 | 28 | 25 | 27 | 19 | 20 |
| of these, parity property | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 3 | 0 | 7 |
| of these, at most 3 edges per node | 0 | 1 | 1 | 1 | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

The last row agrees with README §43.3. The exceptions *without* the parity property number 24, 19, 13 at 17, 18, 19 nodes, so they are dying out so far.

**The lasting family.** Spine nodes in turn from {`e`, `0`} and {`a`, `c`}, first and last of the first kind, a leaf at both ends. One side then has only nodes with 2 or 4 edges, the other only nodes with 1 or 3. When the count of edge sums has the wrong parity there is no α-labelling, by Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 (Classical). Such trees by nodes 7, 9, …, 29: 1, 1, 1, 1, 1, 3, 7, 10, 11, 12, 24, 53 ([`parity.py`](work_degree4_claim/parity.py)); the first seven equal the search. It is infinite: it holds `eaea…e` with an odd number of `a`, already in §43.3.

**Against Brinkmann et al.** From our notes ([`slots_B.md`](slots_B.md)), not re-read: they checked all trees with at most 4 edges per node to 32 nodes, and ask (Question 6.2) whether from 26 nodes on "no α-labelling" is the same as the parity property. Our counts fit that. I had no list of theirs by shape to compare with, only totals over all trees. **Next step if wanted:** α start rows and blocks for the periodic words above, then close. That would answer Question 6.2 at 4 edges per node *for lobsters*.

## What was and was not seen; what is not independent

* **Read in full:** their PROOF.md, README, verification note, Node checker, Lean file, licence. The three data files were read by program, every row.
* **Not done:** their checker was not run and their Lean file not compiled. Issue 59 and their folder on lobsters without a degree limit were not read. How they found the rows is not described.
* **Not independent:** the rows are theirs; I tested them and did not rebuild the table. All programs here have one author, and `induct.py` was written after reading their checker. `rows.py` is shared by the encoding test and the builder. `close.cpp` shares no code with the others but reads the rows `rows.py` passed.
* **Licence:** all rights reserved. No code, data or word list of theirs is in this repository.
* **For a referee,** attack first: the two-branch step in `close.cpp` (`step`), since item 1 needs only that, the two joins and the row test.

## Suggested wording for our pages

"That every lobster with at most 4 edges per node is graceful is claimed by sparklesviii (public repository, Dec 2026, not peer reviewed), with a finite table that extends Younso's method by a join at a shared node. The table was checked here with separate programs: every row is right and it serves every word (Observation, one session). It does not give α-labellings, and infinitely many of these lobsters have none."

## Run it

```sh
cd tools/meet/referee/work_degree4_claim      # D = their data folder, fetched to a scratch directory
g++ -O2 -o close close.cpp; for p in whole start; do g++ -O2 -pthread -o $p $p.cpp; done
python3 -I rows.py $D rows.txt                          # 1 s
python3 -I induct.py rows.txt $D/frontier.txt           # 2 s
./close rows.txt                                        # 30 s
./whole 22 g                                            # 40 s, 4 cores
./whole 18 a > a18.txt && python3 -I parity.py a18.txt  # 30 s; ./whole 19 a 19: 80 s
./whole 13 c lst && python3 encode.py lst 13            # needs networkx
for p in 0 1 2 3; do python3 -I build.py rows.txt 1 2500 4 $p 4 & done; wait
for p in 0 1 2; do python3 -I build.py rows.txt 2 4000 0 $p 3 & done; wait
./start 13 20000 > st.txt; (grep ^B rows.txt; cat st.txt) > ra.txt; ./close ra.txt 1 3000000
for p in 0 1 2; do python3 -I build.py ra.txt 3 1500 0 $p 3 alpha > d$p.txt & done; wait; python3 -I misses.py d?.txt
```

## Words

| Word | Meaning | Example |
|---|---|---|
| **cap** | the leaf at the left end of the spine | first node of every tree |
| **exit** | the last spine node so far | label 0 in the main case |
| **place** | how far a node's number is from the outer end of its colour | place 0 = outermost |
| **row, block** | a labelled piece with its entry and exit places | one bare node, 0 to 0 |
| **served** | some chain of rows builds the tree of that word | all words here |
| **parity property** | on each side all nodes have an odd, or all an even, number of edges, and the edge sums have the wrong parity | the 7-node tree `eae` with its two end leaves |
