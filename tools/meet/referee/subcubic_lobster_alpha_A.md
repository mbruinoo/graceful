# Referee A: α-labellings of all lobsters with at most 3 edges per node

26 December 2026. One session. Refereed: the "own lead" of [younso_table_check.md](younso_table_check.md) (ledger row 309). Brief: [referee A](../../../notes/briefs/2026-12-26_subcubic_lobster_alpha_referee_A.md).

## Verdict

**Stands with one repair.** Every lobster with at most 3 edges per node and at least 3 nodes has an α-labelling, except five trees (`0PL`, `0CL`, `LCL`, `00CL`, `0PCL`: 8, 9, 10, 10, 12 nodes) and the family `(0P)^k 0` with k odd (7, 15, 23, … nodes). No counterexample and no gap in the result was found. One step of the written argument is incomplete; the conclusion of that step is right, and a check that closes it is below. Computer-assisted; status stays **Conjecture** until reader B's proof passes.

**What it answers.** From 15 nodes on, the exceptions are exactly the lobsters with the parity property. So it gives yes to Question 6.2.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012 for lobsters. (Why: one side has only nodes with 2 edges and the other only nodes with 1 or 3. A leaf or a `C` branch on the spine breaks this, and `0` and `P` must alternate with `0` at both ends. The sum is odd only for k odd.)

## The repair

[`alpha_left.py`](work_younso_table/alpha_left.py) must show that only finitely many words containing `L` or `C` are left over. Its test looks for a loop only among states reached *after* an `L` or `C`. It says nothing about words that go round a loop over `0`, `P` first and take an `L` or `C` later, and such loops exist (13 states). With blocks of at most 6 letters its second safeguard (one open path that repeats) does not apply either: several paths stay open.

[`finite.py`](work_subcubic_alpha_A/finite.py) tests the missing case. From the 13 loop states, no move by `L` or `C` leads to a rejected word, now or later; and no `L` or `C` comes before a loop. So the list is finite: 72 words, the longest with 31 letters. Same result from my rows and from the writer's.

## What was checked

| Item | How | Result |
|---|---|---|
| Ring lemma with α | by hand, line by line (below) | right |
| Turning by side, not by label | by hand, and in my builder | right, and needed when the exit has the middle label |
| Rows | own generator from the text; each row tested from the definition by a second program | 143,552 rows, none wrong |
| Writer's stored tables | converted, tested by my program | 132,300 α start, middle and finishing rows, none wrong |
| Same row, both searches (to 6 letters) | verdicts compared | never "exists" against "does not exist" |
| Closure, blocks to 6 letters | own automaton, 652,984 states | 72 words with `L` or `C` left, the same list from both tables |
| Those 72 words | direct search, or chains with blocks to 9 letters | 11 are readings of the five trees (complete search: none has one); 61 have an α-labelling, each built and tested |
| Words over `0`, `P`, blocks to 9 letters | own automaton | exactly `(0P)^k 0`, k odd: one path of states, loop of 4 letters |
| Whole trees | built by the argument; labels, lengths, gap and tree shape all tested | below |

**Complete search, no closure used.** [`trees.cpp`](work_subcubic_alpha_A/trees.cpp) makes every tree with at most 3 edges per node; [`lobs.cpp`](work_subcubic_alpha_A/lobs.cpp) every lobster.

| Nodes | Trees | Result |
|---|---|---|
| 3 to 20 | all 96,838 with at most 3 edges per node, of them 45,128 lobsters | without an α-labelling: 1, 1, 1, 2, 1, 1 trees at 7, 8, 9, 10, 12, 15 nodes, all lobsters, and exactly those of the Statement. Search run to the end for each |
| 21, 22, 24 | all 41,589, 80,206 and 297,524 lobsters | all have one |
| 23 | all 154,312 lobsters | all have one but `0P0P0P0P0P0` |
| 21, 22, 23 | all 73,207, 174,165 and 411,422 other trees | all have one but one tree at 23 nodes; it has the parity property (11 nodes with 2 edges on one side, 12 with 1 or 3 on the other) |

Brinkmann et al. 2012 have the same counts to 22 nodes, and 2 trees at 23. So their second tree at 23 nodes is not a lobster.

**Whole trees built** ([`build.py`](work_subcubic_alpha_A/build.py)):
* all 21,844 words of 1 to 7 letters: 21,831 built, the other 13 are the listed exceptions;
* 1,500 random words, 30 to 2,090 nodes, with long equal runs;
* 1,500 words chosen letter by letter to leave as few exits as possible, to 203 nodes;
* 1,236 words close to the family (one letter changed, or a piece added at an end, k to 39): all built, except the 121 that are in the family or among the five.

## The hand argument

*Ring step.* The old tree has I nodes; its exit has label a and is below the gap (else turn the labelling round, x to I−1−x). The block has sides H (with e, its first spine node) and D, k = |D|, edge sums 0, …, B−2, and f(e) = a. New labels: k−1−f in D, k+x for the old tree, k+I+f in H.
1. The labels are 0, …, I+B−1, once each.
2. Old lengths 1, …, I−1 stay. The new edge has length (k+I+a) − (k+a) = I. Block edges have length I+1+f(u)+f(v), that is I+1, …, I+B−1.
3. *Gap.* If the old gap lies after m low labels, take the new one after k+m. D is below it and H above it. Every block edge joins D to H, the new edge joins the low side to H, and old edges crossed already.
4. *Exit.* The last spine node has f = |X|−1−b in its side X. In D its label is b; in H it is I+B−1−b. So it is b from the outer end **of its own side**, which is what the next step needs. D may be empty (block `0`); nothing changes.
5. *Last cap.* An exit at label 0 takes the cap at the new largest label, above the gap.
6. *Start.* A start row in sum form is an α-labelling: D gets |D|−1−f, H gets |D|+f.

*All lobsters are words.* Removing leaves twice from a lobster leaves a path. A longest path of the tree runs through all of it, so everything off that path hangs within 2 steps: `0`, `L`, `P` or `C` when no node has more than 3 edges. (If nothing or one node is left after two removals, this is immediate.) The counts agree with a separate list of all trees to 20 nodes.

*Parity.* In `(0P)^k 0` (4k+3 nodes) one side holds the 2k+1 nodes with 2 edges, the other 2k+2 nodes with 1 or 3 edges. The edge sums add to (4k+1)(2k+1), an odd number. Counted at the nodes the total has the parity of 0+1+…+(2k+1) = (k+1)(2k+1), which is even for k odd. Contradiction. The writer's argument is right.

## Own lead: the table cannot be made much smaller

| Exits allowed | Longest block | Words left over |
|---|---|---|
| 0 to 3 | 6 | the finite list and the family |
| 0 to 2 | 6 | infinitely many, with every letter |
| 0 to 3 | 5 | infinitely many, with every letter |

So exit 3 and blocks of 6 letters are both used, as far as the rows found show (the same with the writer's rows; in both tables some searches at 5 and 6 letters were cut short, and only rows that were found are counted). [`ports.py`](work_subcubic_alpha_A/ports.py).

## Literature

Three web searches: α-labelling and α-valuation of lobsters with maximum degree 3, with the authors of the 2012 and 2019 papers, and for 2026 certificates. Nearest hits: Luiz, Campos and Richter 2019 (maximum degree 3, no Y-legs, at most one forbidden ending; catalogue entry only) and [Brinkmann et al. 2012](https://dmtcs.episciences.org/569/pdf) (computer, to 36 nodes). No statement for the whole class was seen. This was a light look, not a claim of novelty.

## Not checked

* The writer's builder and [`alpha_final.py`](work_younso_table/alpha_final.py) were not run or read; `check.py`, `alpha_left.py` and the head of `gen.cpp` were read after my programs were written and run.
* The graceful claim (items 1 and 2 of that file) and Younso's own table.
* My search and the writer's use the same plan (make the edge sums 0, 1, 2, … in turn), found separately. Found labellings do not depend on it; the "none exists" verdicts for the five trees do. For those, the 2012 counts agree.
* The 23-node member was not searched to the end; it rests on the parity argument.

## Run it

```sh
cd tools/meet/referee/work_subcubic_alpha_A        # S = a scratch folder
for p in rows trees lobs whole; do g++ -O2 -fopenmp -o $S/$p $p.cpp; done
words() { python3 -c "import itertools,sys;[print(''.join(w)) for m in map(int,sys.argv[2:]) for w in itertools.product(sys.argv[1],repeat=m)]" "$@"; }
words 0LPC 1 2 3 4 5 | $S/rows 20000 3 > $S/t5.txt    # 4 s
words 0LPC 6 | $S/rows 20000 3 > $S/t6.txt            # 40 s
words 0P 7 8 9 | $S/rows 20000 3 > $S/tzp.txt         # 15 s
python3 closure.py 0LPC $S/t5.txt $S/t6.txt
python3 finite.py $S/t5.txt $S/t6.txt                 # writes the 72 words to $S/t5.txt.lc
python3 family.py $S/t5.txt $S/t6.txt $S/tzp.txt
$S/whole 3000 300 < $S/t5.txt.lc > $S/wh.txt
# $S/sub: all pieces of 7, 8, 9 letters of the words of more than 12 letters in $S/t5.txt.lc
$S/rows 5000 2 < $S/sub > $S/tsub.txt
A="$S/t5.txt $S/t6.txt $S/tzp.txt $S/tsub.txt $S/wh.txt"
python3 build.py hard:$S/t5.txt.lc 0 $A; python3 build.py short 0 $A; python3 build.py near 0 $A
python3 build.py random:7 1500 $A; python3 build.py adv:3 1500 $A
$S/trees 20 3000 200                                  # 1 min
$S/trees 23 2000 1000 21                              # non-lobsters only, longer
for n in 21 22 23 24; do $S/lobs $n 2000 300; done
python3 ports.py 2 6 $S/t5.txt $S/t6.txt; python3 ports.py 3 5 $S/t5.txt
# the writer's tables: convert.py, from deg3rows/t6.gz, ta.gz, zpr.gz in the scratch store
```

My tables are in the scratch store as `deg3rows/refA_t5.gz`, `refA_t6.gz`, `refA_tzp.gz`, `refA_tsub.gz`, `refA_wh.gz`.

## Words

| Word | Meaning | Example |
|---|---|---|
| **word** | the spine read off: `0` nothing, `L` a leaf, `P` a path of 2 nodes, `C` a node with two leaves; a leaf is added at both ends | `0P0`, 7 nodes |
| **exit** | the last spine node so far, and how far its label is from the outer end of its side | label 2 below the gap: exit 2 |
| **row** | a labelled block with its exit in and exit out | (0, `C`, 1) |
| **left over, rejected** | no chain of rows builds the word | `0C0` |
| **loop** | states of the closure program that can come back to themselves | `0P0P` read for ever |
