# Our open claims against the author's whole library

**What was found.** No paper in the library prints our main statements in full: the tail insertion, the two caterpillar theorems, Theorem J, and Corollary V for arbitrary branches. **Five smaller things are partly or wholly in print and need a credit line:**

1. **The end lemma** (note, Lemma 6) for k = 2: argued inside the proof of Huang, Kotzig and Rosa 1982, Lemma 3.1, p. 36. The balance rule for the same family is equation (1) there (the note already credits that).
2. **The leaf lemma** (note, Lemma 4): printed for graceful labellings in Van Bussel 2004 p. 194, Van Bussel's thesis 2000 pp. 100 and 134–135, and Arnold and Vitor 2026, Theorem 4.2.
3. **Every node of a same-side caterpillar can get 0** (claim 2, Corollary 1): when every inner node has exactly 3 neighbours it is a case of a theorem of Chung and Hwang 1981, quoted in Superdock 2013, Theorem 2.15.
4. **The missing exception at the centre of the path of 5 nodes** (claim 7) follows from the exception list printed in Flandrin, Fournier and Germa 1983, p. 150. The one at the centre of the path of **9** nodes is nowhere in the library, and Superdock 2013 repeats Cattell's omission.
5. **The joining rule** has a wider printed form: Van Bussel 2000, Theorem 3.5 and Corollary 3.6, pp. 77–80.

**Good news for claims 2 and 3.** Van Bussel asks in print for this kind of result: 2004, p. 217 (constructions for large subclasses of the trees in which every node can get 0 by an α-labelling), and thesis p. 143. His thesis also counts the trees in which every node takes every label by an α-labelling (Table 4.5, p. 139). We recomputed that column and the matching one of Table 4.3: every entry agrees, 3 to 14 nodes.

**Limits.** The library is 22 works; the survey's reference list alone has 4,045 entries. **"No trace in the library" does not mean "new".** The ranked lists of papers we do not hold are the way on.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. [Insertion in a tail](../src/catpos/TAIL.md), Rules 1 and 2 | *built from Kotzig 1973, not printed in the library* |
| 1. Rule 3 (why halving is stuck) | *built from Kotzig 1973, not printed in the library* |
| 2. [Same-side caterpillars](../src/catpos/THEOREM.md), every place | *built from Kotzig 1973, not printed in the library* |
| 2. Corollary 1 (every node can get 0) | *special case printed in Superdock 2013* (Thm 2.15, from Chung and Hwang 1981) |
| 2. Corollary 2 (join two by any edge) | *built from Kotzig 1973, not printed in the library* |
| 3. [Evenly leafed caterpillars](proofs/catpos_23dec.md), Theorems A and B | *built from Kotzig 1973, not printed in the library* |
| 4. Theorem J ([README §39](../README.md)) | *built from Kotzig 1973, not printed in the library* |
| 4. Corollary V, one branch | *printed in Van Bussel 2004* (p. 194: the leaf lemma with any graceful tree) |
| 4. Corollary V, any number of branches | *special case printed in Van Bussel 2004* (one branch); instances of the method in several papers |
| 5. Balance rule | *special case printed in Huang, Kotzig and Rosa 1982* (one family); modulo 2 in Brinkmann and others 2012 |
| 5. Wide-node rule | *special case printed in Huang, Kotzig and Rosa 1982* (k = 0, Theorem 4.1) |
| 5. End lemma | *special case printed in Huang, Kotzig and Rosa 1982* (k = 2, inside a proof) |
| 6. The note, statement by statement | see the table in section 6 |
| 7. Centre of the path of 5 nodes | *printed in Flandrin, Fournier and Germa 1983* (as an exception for graceful labellings, which implies ours) |
| 7. Centre of the path of 9 nodes | *no trace in the library* |

"Built from" names the main tool: Kotzig's joining rule (1973, Lemma 5, p. 273) and his depth sets (p. 269).

## How it was read

* **Read whole, not searched:** all 21 works other than the 2025 survey.
* **Not all at once.** The set did not fit one context, so it was read in four loads grouped by topic, with notes carried between them: (1) Kotzig 1973, Rosa 1967 and 1977, Rosa and Širáň, Shiue and Lu, Vietri; (2) Cattell, Huang–Kotzig–Rosa, Chen–Lu–Yeh, Flandrin–Fournier–Germa, Kotzig 1984, Brinkmann and others, Van Bussel 2004, Shan and Zhong; (3) Superdock, Ghosh, Arnold and Vitor, Rosa 2021, Liu; (4) Van Bussel 2000, Gallian 1998, Gallian 2025. A match that needs two papers from different loads side by side could have been missed.
* **2025 survey:** section 2.1 (trees, pp. 9–15) and section 3.1 (α-labellings, pp. 52–67) whole; the rest searched for: rotatable, ubiquitous, universal, depth, prescribed vertex, inserting, subdivision with α, and the authors named below.
* No subagents were used.

## Claim by claim

### 1. Insertion in a tail

**In the library**
* Kotzig 1973, **Lemma 9 (p. 283)** is the nearest relative. It adds a leaf and replaces an *extremal* edge by a long path, with one edge exchanged. Ours replaces the edge of sum b − 1, adds no leaf, and puts new nodes both outside and inside. The proof uses his Theorem 4 (pp. 275–276, the two ends of a path) and Lemma 5 (p. 273).
* Kotzig 1973, Lemma 8 and Remark 12 (pp. 282–283): a depth passes to the far end of an attached path. Lemmas 10 to 13 (pp. 284–285): longer tails, and two trees joined by a long path. **Theorem 6 (p. 287):** lengthening one edge gives only finitely many trees without an α-labelling. None of them keeps a given labelling and says where every old node goes.
* The same Theorem 6 is restated in Van Bussel 2000 (pp. 22, 67, with the remark that work in this vein seems to have stopped), Superdock 2013 Thm 2.74 (p. 27) and Rosa 2021 (p. 33, "among the strongest results").
* Periodic insertion elsewhere: Van Bussel 2000, Lemma 3.11 (pp. 95–98), a block added at a tail, for a weaker kind of labelling. Liu 2026, (6.2) and Lemma 6.2 (p. 20) and Lemma 13.1 (p. 43): 6 nodes at a time inside an edge, for relaxed labellings.
* Rule 3: Flandrin, Fournier and Germa 1983, Lemmas 1 and 2 (p. 152): an end of a path on 0 or in the middle forces the zigzag. Same corner of the problem, not our statement.
* Survey 2025, pp. 55–56: Makadia, Karavadiya and Kaneria join two α-labelled graphs by any path. P. 57: Barrientos and Minion join two copies of a tree by a path of length 2 or 4.

**Not held, most likely first**
1. Abrham, Kotzig, *Existence theorems for nonseparable α-valuations of snakes* (1991) and *Exponential lower bounds for a number of graceful numberings of snakes* (Congr. Numer. 72, 1990, 163–174). Cited in Rosa 2021. The same school on the same objects; insertion is the natural tool for exponential counts.
2. Wu, *Quadratic graceful extensions … by leaves and pendant paths* (preprint, Dec 2026) and Younso, *Graceful trees from prescribed path extensions* (preprint, 2026). Cited in Liu 2026.
3. Barrientos, Minion, *New α-trees and graceful unions of α-graphs and linear forests*, JCMCC 108 (2019) 205–220. Survey p. 57.
4. Makadia, Karavadiya, Kaneria, *Some results on α-graceful graphs*, Int. J. Math. Combin. 2 (2017) 116–122. Survey p. 55. Free.
5. Aldred, Širáň, Širáň, *A note on the number of graceful labelings of paths*, Discrete Math. 261 (2003) 27–30; Adamaszek 2013 (JCMCC 87, 191–197, on arXiv). Survey p. 10.
6. Frucht, Salinas, *Graceful numbering of snakes with constraints on the first label*, Ars Combin. 20-B (1985) 143–157. Cited in Chen–Lu–Yeh and both surveys.
7. Burzio, Ferrarese, *The subdivision graph of a graceful tree is a graceful tree*, Discrete Math. 181 (1998) 275–281.

### 2. Same-side caterpillars

**In the library**
* **Superdock 2013, Def. 2.14 and Thm 2.15 (p. 8), from Chung and Hwang 1981:** a caterpillar whose inner nodes all have the same number of neighbours is 0-rotatable. With 3 neighbours each, that tree is in our class. So this case of Corollary 1 is theirs. It speaks of the label 0 only, and of graceful labellings. (The file for claim 2 already says so.)
* Place 0 for the end nodes and their neighbours: Superdock Thm 2.13 (p. 7, from Hrnčiar and Haviar).
* The question: Van Bussel 2004 p. 217; Van Bussel 2000 p. 143.
* The counts: Van Bussel 2000, Table 4.3 (p. 134) and Table 4.5 (p. 139). At 14 nodes, in 2,264 of 3,159 trees every node can get 0 by an α-labelling, and in 175 every node can get every label by one.
* Method: induction by cutting and joining at equal depth is Cattell 2007, proof of Theorem 2 (pp. 3166–3168), and Flandrin, Fournier and Germa 1983, both for paths only.
* Corollary 2: joining at equal depth is Kotzig's Lemma 5. That such joins give trees that are not caterpillars is his Remark 9 (p. 275).

**Not held, most likely first**
1. Luiz, Campos, Richter, *On 0-rotatable graceful caterpillars*, Graphs Combin. 36 (2020). Not in the folder; read on 17 Dec ([notes](papers_read_4.md)). Its Conjecture 2 is what Corollary 1 is a case of.
2. **Cahit, *On zero-rotatable small graceful trees: Caterpillars*** (working paper, 2002). Cited in Arnold and Vitor 2026. The title is our Corollary 1; we had not listed it.
3. Makadia, Karavadiya, Kaneria, *Graceful centers of graceful graphs and universal graceful graphs*, Proyecciones 38 (2019) 305–314. Survey p. 64. It names the property "every node can get 0 by an α-labelling" (*universal α-graceful*). Free.
4. Barrientos, Minion, *On the graceful Cartesian product of alpha-trees*, Theory Appl. Graphs 4 (2017), Art. 3. Survey p. 56: a tree where any set of nodes of the smaller side may get leaves. Free.
5. Chung, Hwang, *Rotatable graceful graphs*, Ars Combin. 11 (1981) 239–250. Not in the folder; read earlier ([notes](papers_read_4.md)).
6. Barrientos, Minion, *Folding trees gracefully*, AKCE 17 (2020) 796–800; *Snakes and caterpillars in graceful graphs*, J. Algorithms Comput. 50 (2018) 37–47.

### 3. Evenly leafed caterpillars

**In the library.** The same relatives as for claim 2. The class here allows no stretch of four leafed inner nodes, so the Chung–Hwang trees are not in it from 16 nodes on. For paths, the case with no leaves at all, the full answer is Cattell's Theorem 2; long paths are not in the class either. So no special case of Theorem A or B is printed in the library.

**Not held:** the list of claim 2, in the same order.

### 4. Theorem J and Corollary V

**In the library**
* The joining step: Kotzig 1973 Lemma 5 (p. 273); Chen, Lu and Yeh 1997, Theorem 1 (p. 340; second tree only graceful); Van Bussel 2000, Theorem 3.5 (pp. 77–79, wider: a weaker kind of labelling, equal depth, or equal after turning one labelling over); Ghosh 2013, Prop. 3.6 (p. 7, a chain of r trees at depth 0).
* Joining at the node with 0: Huang, Kotzig and Rosa 1982 Lemma 2.1 (p. 32); Van Bussel 2000 Theorem 1.14 (p. 18); Superdock 2013 Theorems 2.33 and 2.34 (p. 15).
* **Corollary V with one branch** is the leaf lemma: Van Bussel 2004 p. 194; Arnold and Vitor 2026 Theorem 4.2 (p. 308).
* The last step of Corollary V with a bare path as the first tree: Shan and Zhong 2026, Theorem 2 (p. 3), repeated in their Theorem 3 for legs that grow fast.
* Branch by branch with a running shift, for relaxed labellings: Van Bussel 2000 Claim 2.6 (pp. 58–61); Superdock 2013 Theorem 5.9 and Corollary 5.10 (pp. 77–78).
* **Theorem J:** nothing says what the whole depth set of the joined tree is. Nearest: Kotzig 1973 Lemma 8 (p. 282, one depth along a path), and Cattell's proof for paths.

**Not held, most likely first**
1. Koh, Tan, Rogers, *Interlaced trees: a class of graceful trees* (LNM 748, 1979, 65–78) and Koh, Rogers, Tan, *Two theorems on graceful trees* (Discrete Math. 25, 1979, 141–148). Read earlier, not in the folder. Chen, Lu and Yeh say their constructions generalise these.
2. Mavronicolas, Michael, *A substitution theorem for graceful trees and its applications*, Discrete Math. 309 (2009) 3757–3766. Survey pp. 59–60: trees may replace each other when the root has the same label and the gap is at the same place. That is close to "only the depth matters".
3. Barrientos, Minion 2019 (claim 1, item 3): chain trees.
4. Bell, Cummins, *Graceful pairings*, Australas. J. Combin. 75 (2019) 343–356.
5. Suparta, Ariawan, *Expanding graceful trees*, EJGTA 8 (2020) 217–232. Free.
6. Wu, *New graceful families on bipartite graphs*, Ars Combin. 73 (2004) 79–87; Wu, Lu, *On the constructions of new families of graceful graphs*, Ars Combin. 106 (2012) 235–246. Survey p. 59.
7. Wang, Yang, Hsu, Cheng, *Infinitely many equivalent versions of the graceful tree conjecture*, Appl. Anal. Discrete Math. 9 (2015) 1–12. Free.

### 5. Balance rule, wide-node rule, end lemma

**Balance rule**
* Same count, special trees: Kotzig 1973, proofs of Theorem 4 (p. 276, paths) and Theorem 5 (pp. 281–282, a circuit); **Huang, Kotzig and Rosa 1982, equation (1), p. 36** (double stars with every edge cut in two); Rosa and Širáň 1995, proof of Theorem 7 (p. 207, comets); Shiue and Lu 2012, equation (3), p. 457 (only the s shortest edges).
* Modulo 2, all trees: Brinkmann and others 2012, Theorem 1.1 (p. 160). For spiders: Vietri 2012, Prop. 2.3 (p. 7).
* The exact identity for every tree is not printed in the library.

**Wide-node rule.** For k = 0 it is Rosa 1967, Theorem 3 (p. 352, no proof) and Huang, Kotzig and Rosa 1982, Theorem 4.1 (p. 40). For k > 0: nothing. Kotzig 1984, Theorem 9 (p. 209) uses the same kind of count against the extreme labels, for cycles.

**End lemma.** Huang, Kotzig and Rosa 1982, p. 36: if the two lowest places of a class are leaves, the node on 0 of the other class is adjacent to the three lowest. That is k = 2. Two relatives: Shiue and Lu 2012, Lemma 2.5 (p. 459), and Arnold and Vitor 2026, Theorem 4.1 (p. 307), that the three longest edges are connected in every graceful labelling.

**Not held, most likely first**
1. Rosa's thesis (Bratislava, 1965, in Slovak). Cited in Rosa 1977 and Ghosh. It holds the first proof for diameter 4.
2. Vietri, *Sailing towards, and then against, the graceful tree conjecture*, Bull. ICA 53 (2008) 31–46; *On the graceful polynomials of a graph*, Australas. J. Combin. 73 (2019) 261–273 (free).
3. Brankovic, Murch, Pond, Rosa, *Alpha-size of trees with maximum degree three and perfect matching* (AWOCA 2005, 47–56); Brankovic, Rosa, Širáň, *Labellings of trees with maximum degree three*, JCMCC 55 (2005) 159–169; Bonnington, Širáň, *Bipartite labelings of trees with maximum degree three*, J. Graph Theory 31 (1999) 79–91.
4. Wu, *A necessary condition for the existence of an α-labeling* (unpublished). Survey p. 52: a divisibility condition on the degrees and the number of edges, so probably a count like ours.

### 6. The short note, statement by statement

[The note](note_root_positions/note.md).

| Statement | Verdict | Where |
|---|---|---|
| Reversal | *printed in Kotzig 1973* | Remarks 6, 8 (pp. 269, 271) |
| Joining rule (a) | *printed in Kotzig 1973* | Lemma 5 (p. 273); wider in Van Bussel 2000 Thm 3.5 (p. 77) |
| Joining rule (b) | *printed in Chen, Lu and Yeh 1997* | Theorem 1 (p. 340) |
| Corollary 1 | *built from Kotzig 1973, not printed in the library* | |
| Theorem J | *built from Kotzig 1973, not printed in the library* | |
| Corollary V, three forms | *special case printed in Van Bussel 2004* | one branch, p. 194 |
| Corrections to Cattell | see claim 7 | |
| Prop. 2 (balance) | *special case printed in Huang, Kotzig and Rosa 1982* | p. 36 |
| Parity property | *printed in Brinkmann and others 2012* | p. 166; earlier case Huang, Kotzig and Rosa Thm 3.3 (p. 39) |
| Prop. 3 (wide vertex) | *special case printed in Huang, Kotzig and Rosa 1982* | Thm 4.1 (p. 40) |
| Lemma 4 (leaf on 0) | *printed in Van Bussel 2004*, for graceful labellings | p. 194. The α form needs the same line of proof. Add the credit |
| Table, max. degree 3, 16 to 21 nodes | *no trace in the library* | |
| Prop. 5 (tree on 19 nodes) | *no trace in the library* | |
| Lemma 6 (end lemma) | *special case printed in Huang, Kotzig and Rosa 1982* | p. 36, k = 2. Add the credit |
| The Conjecture | *no trace in the library* | |
| Prop. 7 (balance and parity, degree 3) | *built from Brinkmann and others 2012, not printed in the library* | |
| Corollary 8 | *built from Brinkmann and others 2012, not printed in the library* | their Question 6.2.1 (p. 169) |
| The family with only the two end places | *no trace in the library* | |

Tables the note could be compared with: Van Bussel 2000, Table 4.1 (p. 103) and Table 4.3 (p. 134), which node can get 0, all trees to 16 and 14 nodes.

**Not held, most likely first:** Makadia and others 2019 (claim 2, item 3); Brankovic and others 2005 and Bonnington and Širáň 1999 (claim 5, item 3); Horton, *Graceful trees: statistics and algorithms* (thesis, 2003); Anick, Discrete Appl. Math. 198 (2016) 65–81 (read earlier, not in the folder).

### 7. The two missing exceptions in Cattell 2007

* **5 nodes, centre.** Cattell's Theorem 2 (p. 3166) lists only place 0 as missing. Flandrin, Fournier and Germa 1983 (p. 150, Cahit's conjecture and its exceptions) list the centre of this path with label 2 as an exception, for *all* graceful labellings. Label 2 is place 2, so our missing place follows. They do not draw the conclusion for α-labellings.
* **9 nodes, centre.** Places 1 and 3 are missing. Not in Cattell, not in Flandrin and others (their Annex 3, p. 178, gives graceful labellings for all labels there, and they say nothing on α-labellings of paths with an odd number of nodes), not in Superdock, not in either survey. Cattell leaves the paths up to 9 nodes to the reader.
* **Superdock 2013, Theorem 2.8 (p. 6) repeats the omission and adds an error:** see the next section.
* Rechecked here: `src/libcheck/paths.py`, all α-labellings of paths to 13 nodes. Missing places: end of 5, 9, 13 nodes (1, 2, 3); centre of 5 (0 and 2); second node of 6 (1); centre of 9 (1 and 3); nothing else.

**Not held, most likely first:** Cahit, *On graceful labeling of a path* (report, Waterloo; cited in Flandrin and others, and as unpublished in Cattell); Abrham and Kotzig 1990, 1991 (claim 1, item 1); Frucht and Salinas 1985; Eshghi's thesis (Toronto, 1997), which Van Bussel 2000 p. 101 cites for other labels at the ends of paths.

## Fetch these first

1. Cahit 2002, *On zero-rotatable small graceful trees: Caterpillars* (claims 2, 3, 6).
2. Makadia, Karavadiya, Kaneria 2019, *Graceful centers …* (claims 2, 3, 6). Free.
3. Abrham, Kotzig 1990 and 1991 (claims 1, 7).
4. Barrientos, Minion 2019, *New α-trees …* (claims 1, 4).
5. Mavronicolas, Michael 2009 (claim 4).
6. Barrientos, Minion 2017, *Cartesian product …* (claims 2, 3). Free.
7. Wu 2026 and Younso 2026, path extensions (claim 1). Preprints.
8. Makadia, Karavadiya, Kaneria 2017 (claim 1). Free.
9. Frucht, Salinas 1985 (claims 1, 7).
10. Rosa's thesis 1965 (claim 5).

The ranking is by title, by what the citing paper says, and by who wrote it. None of the ten was opened.

## My own lead: where the library contradicts itself

**How the surveys report papers**

1. **Survey 2025, p. 10, on Cattell.** It says a label is impossible in graceful labellings of paths of n nodes when n ≡ 3 (mod 4) or n ≡ 1 (mod 12), for the middle label on the smaller side. Cattell's Theorem 3 (p. 3170) only fails to *cover* those cases, and his note added in proof (p. 3176) says Flandrin, Fournier and Germa settle them: every label is possible from 9 nodes on. **That 1983 paper is not in the survey's reference list.** (The Cattell part is ledger row 229.)
2. **Survey 2025, p. 52: "almost all trees have α-labelings",** credited to Kotzig 1973. His Theorem 6 (p. 287) is about lengthening one edge of one tree: only finitely many of the trees so made have no α-labelling. It is not a statement about the share of all trees. The reference also has the wrong pages (67–73; the paper is 261–290).
3. **Survey 1998, p. 2 and Table 1, credits Huang, Kotzig and Rosa with all trees of diameter 4.** Their Theorem 4.2 (p. 42) covers one family, and Van Bussel 2000 (p. 22) says "some cases". The 2025 survey credits Zhao, and Hrnčiar and Haviar, instead.
4. **Survey 1998, p. 17** lists cycles of length 4m + 3 with paths attached as having α-labellings; p. 16 says no graph with an odd cycle has one. The 2025 edition (p. 54) drops them.

**How papers report papers**

5. **Superdock 2013, Theorem 2.8 (p. 6), quoting Cattell.** He counts edges, Cattell counts nodes. Two of the three exceptions were converted, the third was not: it should be the path of 6 nodes (his P₅), not his P₆. He also gives only place 0 for the centre of 5 nodes and leaves out the centre of 9. Checked with `paths.py`.
6. **Shan and Zhong 2026, p. 3,** say Cattell proved that every node of a path takes any label by an α-labelling when n ≢ 1 (mod 4). Cattell's own Corollary 1 (p. 3168) excludes the 6-node path and the middle label on the smaller side of odd paths. Harmless: their theorem uses end nodes only.
7. **Cattell 2007, p. 3176, on Cahit:** "a partial result on α-labellings of paths". Flandrin and others describe the same report as the graceful conjecture, announced to 19 edges and for every odd number of edges. Only the report can settle it.

**Statement against statement**

8. **Chen, Lu and Yeh 1997: "All banana trees are interlaced"** (have α-labellings). True only for their narrow definition. With the usual one, Shiue and Lu 2012, Corollary 2.2, gives banana trees with none.
9. **Vietri 2012, p. 3,** knows no general criterion besides Rosa's. Huang, Kotzig and Rosa 1982, Theorem 3.3 (p. 39), is a parity criterion for a whole class of trees.
10. **Ghosh 2013, Question 2 (p. 25)** (trees of diameter 4 with the centre on the largest label) was already answered by Van Bussel 2004, Theorem 5.
11. **Kotzig's definition of depth is misprinted in Cattell** (Definition 5, p. 3163: m − i where Example 4 and all later use need m − 1 − i).

Items 1, 2, 3, 5 and 8 would interest the survey's author; 5 and 6 the authors named.

**Two tables checked.** Van Bussel 2000, column "B" of Table 4.3 (every node can get 0 by an α-labelling: 1, 2, 2, 4, 5, 12, 20, 48, 114, 323, 829, 2264 trees for 3 to 14 nodes) and column "B" of Table 4.5 (every label at every node: 0, 1, 0, 0, 0, 3, 0, 1, 0, 35, 0, 175). Our program gives the same 24 numbers. The second column needs two sides of equal size. **Counting places on the own side instead, as we do, more trees qualify: 1, 2, 1, 1, 2, 4, 4, 7, 21, 71, 198, 743.** These include trees with unequal sides.

```sh
cd src/libcheck; python3 paths.py; g++ -O2 -o ubiq ubiq.cpp
for n in $(seq 3 14); do python3 trees.py $n | ./ubiq $n; done    # n = 14: a few minutes; to split it, cut the list of trees into parts
```

Items 1 to 11 were found by reading. Only item 5 and the two tables were recomputed.

## The copies

Read from the author's private folder; times are the files' modified times (UTC). A *Verification block* records a second, independent reading.

| Work | Modified | Verification block when read |
|---|---|---|
| Rosa 1967 | 23 Dec 22:59:46 | yes |
| Kotzig 1973 | 23 Dec 22:57:18 | yes |
| Rosa 1977 | 23 Dec 22:59:49 | yes |
| Huang, Kotzig, Rosa 1982 | 23 Dec 22:59:43 | yes |
| Flandrin, Fournier, Germa 1983 | 23 Dec 22:59:39 | yes |
| Kotzig 1984 | 23 Dec 23:01:21 | yes |
| Rosa, Širáň 1995 | 23 Dec 22:59:50 | yes |
| Chen, Lu, Yeh 1997 | 23 Dec 22:59:34 | yes |
| Gallian 1998 | 23 Dec 22:58:41 | yes |
| Van Bussel 2000 (thesis) | 24 Dec 00:12:34 | yes; the introduction and sections 1.1 and 1.2 were read in the older copy (23 Dec 22:39:34) |
| Van Bussel 2004 | 23 Dec 23:56:01 | yes |
| Cattell 2007 | 23 Dec 22:59:23 | yes |
| Vietri 2012 | 23 Dec 23:00:57 | yes |
| Shiue, Lu 2012 | 23 Dec 23:56:48 | yes |
| Brinkmann and others 2012 | 23 Dec 23:57:08 | yes |
| Superdock 2013 | read 23 Dec 22:36:42; verified copy 24 Dec 00:08:40 | no when read; compared with the verified copy, no statement changed |
| Ghosh 2013 | 23 Dec 23:57:56 | yes |
| Rosa 2021 | 23 Dec 23:57:45 (touched again 24 Dec 00:08:14) | yes |
| Gallian 2025, 28th edition | 23 Dec 22:41:56 | **no** |
| Shan, Zhong 2026 | 23 Dec 23:57:01 | yes |
| Arnold, Vitor 2026 | 23 Dec 23:57:27 | yes |
| Liu 2026 | read 23 Dec 22:36:53; verified copy 24 Dec 00:09:13 | no when read; compared with the verified copy, no statement changed |

Ledger row 229 cites the 29th edition of the survey, p. 10. The copy here is the 28th (30 October 2025); the sentence on Cattell is on the same page.

## Words

| Word | Plain meaning | Example |
|---|---|---|
| place, side, depth | position on the own side of the gap with every arc above it, counted from the outer end, from 0; depth = the same counted from the gap | path of 9 nodes: the centre's side has places 0 to 4 |
| depth set | all places a node takes over all α-labellings | centre of 9 nodes: 0, 2, 4 |
| 0-rotatable, 0-ubiquitous, universal graceful | every node can get the number 0 in a graceful labelling: three names for one property | every path |
| k (wide-node rule) | how many nodes of the other side the node is *not* joined to | centre of a tree of diameter 4: k = 0 |
