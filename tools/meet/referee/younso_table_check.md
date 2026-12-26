# The table behind Younso's paper on lobsters with at most 3 edges per node

26 December 2026. One reader, one session. Paper: [hexagon 2611.01156v1](https://hexagonmath.org/2611.01156v1), read as 7 page images. Earlier read: [younso_read.md](younso_read.md).

## Verdict

1. **The claim stands, by our own table and, since the evening of 26 December, by his own** (section "Added" below). From the paper's definitions I built a table of the same kind (blocks of at most 6 spine nodes, the same four ports). Every row passes a separate test, and two different closure programs say it serves every word. So every lobster with at most 3 edges per node is graceful. No gap, and no smallest uncovered lobster.
2. **Blocks of 6 spine nodes are necessary.** The paper leaves open whether 3, 4 or 5 could do. They cannot: no table with blocks of at most 5 and these ports serves `LCLC000PCL`.
3. **More comes out of the same method (own lead): α.** Every lobster with at most 3 edges per node has an α-labelling, except five trees (8, 9, 10, 10 and 12 nodes) and one family, `0P0P…P0` with an odd number of P (7, 15, 23, 31, … nodes). Bare runs of any length are included.

**Status.** Computer-assisted, one session, **not refereed**: not Proved in this repository's sense. Item 3 is a **Conjecture** here until referee A and reader B have passed it.

## Added 26 December 2026, evening: his own table and Lean files

**Verdict on his table: right in every row, and it closes.** So his claim, that every lobster with at most 3 edges per node is graceful, stands on his own certificate too, checked here by programs that are not his. (One session, not refereed.)

`zenodo.org` is now open here. The record [10.5281/zenodo.23932907](https://doi.org/10.5281/zenodo.23932907) (3 Nov 2026) holds one archive: the table and ten Lean files. Nothing from it is committed.

| Check, by [`check.py`](work_younso_table/check.py) after [`convert.py`](work_younso_table/convert.py) | Result |
|---|---|
| Table file | 250,177 bytes; SHA-256 as printed in the paper |
| Rows | 6,104 (486 + 6 start, 5,574 + 38 extension), as in the paper; no (word, source, destination) twice |
| Rows wrong, tested from the definition | **0** |
| His rows among those my own search had found (111,902) | all 6,104 |
| Closure, records / prefix subsets | **every word served**; 278,215 / 175,472 states, exactly the paper's two numbers |
| Rows of length at most 1, 2, 3, 4, 5 only | first words not served `0C0`, `0CL`, `LLLP0`, `00C0LC0`, `LLCL0CL`, as in the paper |
| Whole trees built from his rows and tested | all 21,844 words of 1 to 7 letters and 3,027 longer ones, to 2,202 nodes; 0 wrong |

**The Lean files, read in full, not compiled.** A build was prepared but was not permitted in this session. So "it compiles" and the printed list of axioms are the author's word.

* *Stated:* `every_subcubic_lobster_is_graceful`, for a finite simple graph that is a tree, has largest degree at most 3, and has a simple path within distance 2 of every node. Conclusion: a bijection from the nodes to 0, …, n−1 and a bijection from the edges to 0, …, n−2 whose value plus one is the difference of the two labels. That is the right statement, with no extra hypothesis.
* *Argued in Lean, without compiled evaluation in the step itself:* the ring lemma for every size; turning the labels round; the last cap at port 0; that the last 5 letters and 6 port sets are enough; from any such lobster to a word, by a longest path of the wanted kind; carrying the labels back to the graph.
* *By compiled evaluation (`native_decide`), three places:* `rows_checked` (6,104 rows pass the row test), `concrete_check` (the 278,215 states are closed and every step is accepted), `certifiedGeometry` (the rows, decoded as labelled pieces of the tree, are what the ring lemma needs). For these the Lean compiler must be trusted as well as the kernel. They are the finite facts `check.py` confirms separately, the third one through the row test and the whole trees built.
* *Not found:* `sorry`, a declared axiom, or a replaced implementation (searched by name and read).
* Not in the archive: his Python and JavaScript verifiers. The Lean README places them in a separate supplement. Not seen.

## What was and was not seen (first pass, before Zenodo was open)

| Item | Seen? |
|---|---|
| Paper, 7 pages; its LaTeX source from the host | yes; the author's copy and the host's PDF are the same file, byte for byte |
| Host's source bundle | yes: `manuscript.tex` only, no table |
| Table (6,104 rows, 250,177 bytes), verifiers, Lean files | **no**. They are at doi.org/10.5281/zenodo.23932907. `doi.org`, `zenodo.org` and `vibemathed.com` are all blocked here |
| Public repository | none found in two searches |
| [MathWorld](https://mathworld.wolfram.com/BermondsLobsterConjecture.html) | search extract only. It says the Lean certificate uses compiled evaluation for three finite checks, so Lean's kernel alone does not check those |

At that point I could not say whether *his* 6,104 rows are right (now settled, above). The paper prints the table's SHA-256, so anyone with the file can run `check.py` on it after converting the format.

## His lemma and certificate, in our words

**Words.** The spine ends in two leaves, the caps. Each node between them carries nothing (`0`), a leaf (`L`), a path of 2 nodes (`P`) or a node with two leaves (`C`). These are letters 0, 1, 2, 3 of [DEG3.md](../../../src/lobster/DEG3.md).

**Ring lemma.** Take a graceful tree on I nodes whose exit node has label a. Take a block with B nodes, split by colour into H (which holds its first spine node e) and D. Number H from 0 and D from 0 so that the sums over the block's edges are 0, 1, …, B−2, each once, and e has number a. Put D below the old tree in reverse, H above it, and join the exit to e. With k = |D|: D gets k−1−f, the old tree k+g, H gets k+I+f.

*Checked by hand.*
* The three intervals fill 0, …, I+B−1.
* The new edge has length (k+I+a) − (k+a) = I.
* A block edge has length (k+I+f(u)) − (k−1−f(v)) = I+1+f(u)+f(v), so these are I+1, …, I+B−1.
* The old edges keep 1, …, I−1.
* If the last spine node t has number |X|−1−b in its class X, its new label is b (in D) or I+B−1−b (in H). So it is again b from an end.

*On examples.* The paper's `0C` example gives lengths 1 to 6 as stated. 24,871 trees were built by the lemma and tested as whole trees (below).

**Certificate.** A row takes the exit from port a to port b, with a, b in {0, 1, 2, 3}, or starts with the left cap, or finishes with the right cap. A word is served if some chain of rows ends finished, or at port 0; then the right cap gets the new largest label. "Every word is served" is a finite graph search, because only the last 5 letters and the last 6 sets of ports matter. That argument is right.

**Encoding.** Checked by hand, and by listing: for each n from 3 to 15 the trees from words are exactly the lobsters among all trees with at most 3 edges per node. Totals through 15 nodes are 2,233 trees and 1,758 lobsters, the paper's numbers ([`encode.py`](work_younso_table/encode.py)).

## The rebuilt table

[`gen.cpp`](work_younso_table/gen.cpp) looks for every row (each word, source and destination). [`check.py`](work_younso_table/check.py) shares no code with it. It tests each row from the definition and closes the table two ways: the paper's records, and the paper's prefix subsets.

| Longest block | His rows | All rows that exist (mine) | Shortest word not served by any table |
|---|---|---|---|
| 1 | 27 | 27 | `0C0` |
| 2 | 84 (170 exist) | 170 | `0CL` |
| 3 | 284 | 842 | `LLLP0` |
| 4 | 967 | 4,158, 2 undecided | `00C0LC0` |
| 5 | 2,484 | 21,605, 76 undecided | `LCLC000PCL` |
| 6 | 6,104 | 111,902, 542 undecided | none: **closes** |

* Rows wrong: 0 of 111,902. At length 6 both closures visit 106,278 states.
* *Undecided* means the search was cut short. The rejections hold even if all undecided rows are counted as present. His own table at length 5 first fails at `LLCL0CL`; other rows repair that word.
* The rejection of `LCLC000PCL` was repeated with the search of the older [`rows.cpp`](work_younso/rows.cpp), no step limit ([`none5.cpp`](work_younso_table/none5.cpp)): the last port set is {1, 2, 3}, neither finished nor 0.
* Whole trees built and tested as labellings: all 21,844 words of 1 to 7 letters (all short lobsters among them), and 3,027 longer ones to 2,202 nodes, including long runs of `0` and of `C`.

## Does his certificate give α, or places?

* **No α as it stands.** A start row is any graceful labelling. The famous 7-node tree `0P0` is covered, and it has no α-labelling.
* **No choice of places.** The last spine node ends on label 0 or wherever the finishing row puts it. If only "ends on port 0" is accepted, even the full table of length 6 misses words, `0C0` first.

**Against [Statement D](../../../src/lobster/DEG3.md).** Neither contains the other.

| | Lobsters | Gives |
|---|---|---|
| Younso (and the rebuilt table) | all, `000` included, every size | graceful |
| Item 3 above | all but the listed exceptions, `000` included, every size | α |
| Statement D | no `000`, from 22 nodes | α with both spine ends on chosen places |

`000` costs the existence question nothing. It stays the obstacle for D because D asks for both ends at once ([DEG3.md §6](../../../src/lobster/DEG3.md)); here only the exit is held.

## Own lead: α for all of them

**Statement.** Let T be a lobster with at most 3 edges per node and at least 3 nodes. T has an α-labelling unless it is
* `0PL` = `0C0` (8 nodes), `0CL` = `LPL` (9), `LCL` (10), `00CL` (10) or `0PCL` (12), or
* `(0P)^k 0` with k odd: spine nodes bare and with a path of 2 in turn, bare at both ends; 4k+3 nodes.

These have none.

![the exceptions](../../../figures/subcubic_alpha_exceptions.png)

**Why the ring lemma keeps α.** Let the exit be on the low side with label a (turn the labelling round if it is on the high side). D goes below everything and H above everything, so every block edge crosses the old gap. The new edge runs from the low side to H and crosses it too. The new exit is again b from the outer end of its own side. So it is enough that the *start* row is an α-labelling with its exit b from the outer end of its side. The extension rows do not change.

**Closure.** With α start rows (26,410 found, blocks up to 6), both closure programs reject the same words:
* finitely many containing `L` or `C` (shown on the graph, not by a length bound): 72. Of these, 11 are readings of the five trees above, and 61 have an α-labelling found by direct search or built from longer blocks;
* words over `0`, `P` only. With blocks up to 9 letters over `0`, `P`, both programs leave exactly `(0P)^k 0`, k odd. One path stays open and its state repeats every 4 letters.

**Tests** ([`alpha_build.py`](work_younso_table/alpha_build.py), whole trees, one gap crossed by every edge): the 11 words the direct search left open (33 to 61 nodes); 21,831 of the 21,844 words of 1 to 7 letters, the other 13 being exactly the exceptions; 2,000 random words to 396 nodes.

**The exceptions have none.** Small ones: complete search. The family, by hand: the bare spine nodes and the arm nodes next to the spine all have 2 edges and lie on one side; the other side has 2k+2 nodes, all with 1 or 3 edges. In an α-labelling the edge sums 0, …, 4k+1 add up to (4k+1)(2k+1), which is odd. Counted by nodes, the total has the parity of the places on the odd side, 0 + 1 + … + (2k+1) = (2k+1)(k+1), which is even for odd k. Contradiction. (This is the known parity condition, Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012.)

**Against the literature.** Brinkmann et al. found by computer, to 36 nodes, that trees with at most 3 edges per node and no α-labelling occur at 7, 8, 9, 10, 12, 15, 23, 31 nodes (1, 1, 1, 2, 1, 1, 2, 6 trees; our README §41). My list has 1, 1, 1, 2, 1, 1, 1, 1 there: equal to 15 nodes, and within their count at 23 and 31, where the others would have to be non-lobsters. The Statement would answer their Question 6.2.1 with yes **for lobsters**. Luiz, Campos and Richter 2019 have α for part of the class (no `C`-type branch, at most one forbidden ending). One light search found no statement for the whole class; that is not a claim of novelty.

**For a referee.** Attack first: (1) the side of the exit when its label is the middle one: it must be turned by side, not by label (my own builder had this wrong once, the rows did not); (2) the "finitely many" step in [`alpha_left.py`](work_younso_table/alpha_left.py); (3) all programs have one author.

## Suggested wording for our pages

"That every lobster with at most 3 edges per node is graceful is Younso's (2611.01156v1, not peer reviewed). His table of 6,104 blocks was checked here with separate programs: every row is right and the table closes. His Lean files were read, not compiled."

## Run it

```sh
cd tools/meet/referee/work_younso_table
g++ -O2 -fopenmp -o gen gen.cpp && g++ -O2 -fopenmp -o genlist genlist.cpp
./gen 6 300000 > t6.txt                    # 1.5 min on 4 cores
python3 check.py t6.txt 6                  # 1.5 min
python3 encode.py 15
python3 -I convert.py subcubic_lobster_rules.json > his.txt && python3 check.py his.txt 6   # his table, from Zenodo; 1 min
g++ -O2 -fopenmp -w -o none5 none5.cpp && ./none5 LCLC000PCL 5
./gen 6 100000 1 alpha > ta.txt
python3 -c "import itertools;[print(''.join(w)) for m in (7,8,9) for w in itertools.product('0P',repeat=m)]" > zp.txt
./genlist rows 30000 < zp.txt > zpr.txt
python3 alpha_left.py t6.txt ta.txt records > p1.txt               # also: subsets
LETTERS=0P python3 alpha_left.py t6.txt ta.txt records zpr.txt > p2.txt
grep '[LC]' p1.txt > f.txt; cat p2.txt >> f.txt
./genlist whole 3000000 < f.txt > whole.txt && python3 alpha_final.py f.txt whole.txt
python3 -c "print('\n'.join(sorted({w[i:i+l] for w in open('hard_words.txt').read().split() for l in (7,8,9) for i in range(len(w)-l+1)})))" > sub.txt
./genlist rows 30000 < sub.txt > subr.txt
python3 alpha_build.py hard_words.txt t6.txt ta.txt subr.txt zpr.txt
```

`lead.py` holds the port 0 question. Tables are in the scratch store: `deg3rows/t6.gz`, `ta.gz`, `zpr.gz`, `subr.gz`, `whole.gz`.

## Words

| Word | Meaning | Example |
|---|---|---|
| **exit, port** | the last spine node so far; how far its label is from an end | label 2, or I−3: port 2 |
| **row** | a labelled block with its port in and port out | (0, `C`, finished) |
| **served** | some chain of rows builds the lobster of that word | `0C` by two rows |
| **start row** | the first block, with the left cap | (start, `0`, port 0) |
