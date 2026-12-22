# Literature pass 9: caterpillar arms, many leaves at the root, 0 at every branch node, Kotzig 1984

22 December 2026. One reader. Papers were treated as data; none is in the repository. "Not found" is never a claim of novelty; the strength of each search is in §5.

## 1. What changes in the notebook

| # | Where | Now says | Should say |
|---|---|---|---|
| 1 | [`src/leg3` Theorem A](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/WRITEUP.md) (lines 15, 121) | "no literature search" | **Classical**, except the size of the bound. Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Corollary 5.10 (thesis 2013): enough leaves at any fixed node v make the tree graceful, and the proof puts v on 0. No bound is stated there. Explicit bounds: Younso and Liu, December 2026 (§3) |
| 2 | [`src/leg3` §1 and §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/WRITEUP.md), the leg of three on a, x − a, x − 2a | the worker's map | **In print, for this use**: Younso, [2612.01789v4](https://hexagonmath.org/2612.01789v4), Lemma 10, p. 60 (13 Dec 2026, not peer reviewed), has the same three moves (pair, way of three, at most two halvings in a row) |
| 3 | [README §36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#36-arms-one-at-a-time-the-any-slot-theorem), consequence (1), line 5981 | four arms, smallest 65 nodes, not found | **Partly known.** Barrientos and Minion 2020: four caterpillars of equal size and about equal diameter at a common root have an α-labelling (seen in the survey and a search snippet, paper not opened). Referee B's own [65-node example](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/slot_B.md) is of this kind |
| 4 | README §36, literature item, lines 6001–6002 | "main risk: Venkatesh and Balasubramanian 2018; Guruswamy and Varadhan 2020" | **The risk is mostly gone.** The 2020 paper is about unicyclic graphs (its title). The two caterpillar papers attach copies of one caterpillar at many nodes of a tree. Neither, as described, gives unlike arms at one root |
| 5 | README §36, method | no classical route mentioned | **For three and four arms there is one**: put v on 0 in two two-arm caterpillars and glue (Huang, Kotzig, Rosa 1982). It builds all three examples below. Missing is only a proof for all sizes that v can carry 0 |
| 6 | README §36, "any slot" | Cattell for bare paths | add: this is Kotzig's *depth set* (1973), quoted as Definition 2.6 in Superdock |
| 7 | [README §33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two), lines 5881–5887 | Kotzig 1984 not opened | unchanged. New: he counted the gracefully labelled trees by hand for at most 6 edges (§4b) |

**Smallest tree of README §36 not covered.** Three arms: still **36 nodes**, `01010101`, `0101020`, `01020100` (40 if Fang's unpublished check to 39 is accepted). No paper I found names it, but item 5 builds it. Four arms: still **65 nodes**, with a different example: `0202010100`, `0201020100`, `0102020100`, `0101010102`. The arms have equal size but unequal diameter, and the whole tree has odd diameter 21, so neither wording of Barrientos and Minion applies.

## 2. Part A: unlike caterpillar arms at one root

**Answer.** Nothing I found covers three or more unlike arms of *any* lengths. Known cases need the arms alike, or of equal size, or of one parity.

| Source | How read | What it gives | Unlike arms? |
|---|---|---|---|
| Gallian, [DS6](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6), 29th ed., 6 Nov 2026 | **opened**, tree and α sections and reference list read | the index for this table | |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) | **opened in part** (§2.1–2.2, 2.6, 2.8–2.14, 5.2) | states the next three rows | |
| Rosa 1967, class F | via Superdock, Thm 2.38 | all arms alike but one | one |
| Rosa 1967, class U3 | via Superdock, Thm 2.40 | two bare arms and one caterpillar arm | yes, 3 arms |
| Huang, Kotzig, Rosa 1982 | via Superdock, Thm 2.33, 2.34 | glue two trees at nodes on 0, one with an α-labelling | up to 4 arms, **if** v can carry 0 |
| Sethuraman, Jesintha 2008–2009; Jesintha, Sethuraman 2011 | via DS6 and Superdock, Thm 2.41 | arms of equal diameter, all inner degrees of one parity; one near-end node free if the rest have one fixed even degree | yes, but no mix of 0, 1 and 2 leaves |
| Barrientos, Minion, [AKCE 17 (2020) 796–800](https://www.tandfonline.com/doi/full/10.1016/j.akcej.2019.10.001) | **DS6 and a search snippet only** | four caterpillars at a common root: α-labelling | **yes, 4 arms** |
| Hossain and others, *New classes of graceful trees*, 2014 | snippet only | groups of caterpillars, equal node number and equal colour classes | seems so, equal sizes only |
| Pakpahan and others 2017 | via DS6 | arms of equal size with "uniform pairs" | equal sizes only |
| Sethuraman, Murugan, ENDM 53 (2016) 133–147 | abstract, DS6 | a copy of a caterpillar at *every* node of degree 2 or more | no |
| Venkatesh, Balasubramanian, IJET 7(4.10) (2018) 570–572 | **abstract only** | starts from copies of one caterpillar joined at a near-end node, then attaches copies level by level | no, as described |
| Guruswamy, Varadhan, Ars Combin. 151 (2020) 25–36 | **title only** | "Generating graceful unicyclic graph from a given graceful tree" | no |
| Lapierre, McGuinness, JCMCC 94 (2015) 313–321 | **abstract only** | attaches trees to the nodes of a bipartite graceful tree, with conditions | **not settled: the main risk now** |
| Shan, Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) | **opened in part** (statements, proof of Thm 2 begun) | bare arms | bare only |
| Mishra, Panigrahi; Morgan; Krop; Ghosh; Ng; Wang and others | via DS6 | lobsters: branches of depth 2 on a spine | arms too short |
| Banana, bamboo, olive trees; firecrackers | via DS6 and Superdock | stars or bare arms | no |

**The two wordings of Barrientos and Minion differ.** DS6: "any tree of diameter 2n formed by identifying the end-vertices of four caterpillars". The snippet, from the paper: T is an α-tree if T − r is four caterpillars "of equal size and diameter 2k or 2k+1". The DS6 wording cannot hold as it stands: four bare arms of length 2 have no α-labelling (Rosa; also my search). Go by the paper's wording until it is opened. My search found an α-labelling for each of 8 larger four-arm trees tried (14 to 25 nodes).

**Rosa's one-parity families miss README §36.** Its bare spine nodes have degree 2 and those with one leaf have degree 3.

**The classical route (item 5).** Two arms at v form one caterpillar with v inside. If each pair has a line with v on 0, one of them an α-line, gluing gives the four-arm tree. This is how Huang, Kotzig and Rosa did four bare legs. It stops at four arms, because v leaves 0. The notebook's method goes on to five and six arms.

* All three trees below were built this way and tested from the definition ([`glue.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_lit9/glue.py)): the 36-node one, referee B's 65-node one, and the new 65-node one.
* **Observation**, sampled: 120 of 120 random pairs of README §36 arms with 7 to 12 spine nodes each have an α-line with v on 0 (21 to 41 nodes, no leaf on v).
* It **fails** for small arms: 127 of all 2,930 pairs with 0, 1 or 2 leaves on any spine node, trees of 3 to 12 nodes. Smallest: 5 nodes, the middle of the bare path (Rosa).
* For plain graceful lines this is Van Bussel's conjecture: every caterpillar of diameter at least 5 can have 0 on every node. Proved for diameter 5 and 6, for perfect matchings, and for diameter at least 7 with 2 or 4 leaves at least on every inner node (Luiz, Campos, Richter 2016 to 2020, as quoted by [Rofa](https://arxiv.org/abs/2312.16235) and an abstract). README §36 arms have bare nodes, so they are not covered.

**Is a prescribed label at the first spine node known for caterpillars?** For bare paths yes: Cattell 2007 (every α-label the two side sizes allow, with three listed exceptions) and Flandrin, Fournier and Germa (every label on every node, from 8 edges on), both via Superdock, Thm 2.4 and 2.8. For caterpillars with leaves I found only label 0, at an end or next to an end (Hrnčiar, Haviar, via Superdock Thm 2.13). Any other label: **not found**.

## 3. Part B: many leaves at the root

| Source | How read | Bound on the edges N, all new leaves at v | v on 0? |
|---|---|---|---|
| Superdock, Cor. 5.10 | **opened, §5.2 read in full** | "there exists N" | yes, by the proof (Lemma 5.4, Thm 5.9) |
| Younso, [2611.01141v1](https://hexagonmath.org/2611.01141v1) | opened in part here, in full in the [earlier pass](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/younso_read.md) | 3,955,201 n⁷, leaves anywhere | not stated |
| Younso, [2612.01813v1](https://hexagonmath.org/2612.01813v1) | same | 2³⁵ n², leaves anywhere | not stated |
| Younso, [2612.01789v4](https://hexagonmath.org/2612.01789v4), App. K, Thm 11 | **opened in part** (pp. 59–61) | 2³¹² n | **yes** |
| Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069), 15 Dec 2026 | **opened in part** (pp. 1–8, 23–24) | 37,000,000 n², leaves anywhere (Thm 1.7) | not stated |
| the same, Cor. 1.9 | same | about 4097 · 400(n + 3) · (64 log₂ n + 83) | **yes** |
| the same, Cor. 1.5 | same | 10¹⁰⁶ (n − 1) | **yes** |
| `src/leg3` Theorem A | | 8(9k + 40)(k² + 1) leaves, k = n − 1 | yes |

n is the number of nodes before the new leaves. The December papers are not peer reviewed; Younso's are marked AI-generated by their host; Liu reports a Lean proof. I checked no proof but Superdock's.

* **The cubic is the smallest explicit bound I found with v on 0 for k up to 4,400.** From k = 4,401 Liu's Corollary 1.9 is smaller. In order of growth the cubic is beaten.
* **Superdock's proof is the start of leg3's.** It uses the pair q, x − q and the half x/2, with fractions allowed. Leg3's whole-number version is Younso's Lemma 10, which allows negative numbers and so gets a linear range.
* **A lower-bound remark for leg3.** Liu, Corollary 7.2: if all old labels but 0 must stay above a floor d, a bare path at v forces labels up to d(1 + log₂(n − 1)).
* Not found (weak search): Theorem B of leg3 (ready at p), and the swap's rule for which sorted gaps survive.

**Older relatives, all weaker.** They let one choose where to add nodes.

* Acharya; Acharya, Rao, Arumugam (via DS6): every tree lies inside a graceful tree.
* Sethuraman, Ragukumar, Slater 2017 (via DS6): fewer than 4m edges for a tree with m.
* Okechukwu, [arXiv:2611.01340](https://arxiv.org/abs/2611.01340) (opened, pp. 1–3): at most 2m − diameter.
* Van Bussel, [Electron. J. Combin. 9 (2002) R4](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4) (fetched, keyword search only; result via DS6): distinct lengths with labels up to 2m − diameter, no leaves added.
* Dumitru, Nacu, [arXiv:2607.12597](https://arxiv.org/abs/2607.12597), Cor. 3.6 (opened in part): spiders with enough 1-legs, centre on **1**, no bound.
* Koh, Rogers, Tan; Wang, Yang, Hsu, Cheng; Broersma, Hoede 1999 (via DS6 and Superdock): products of graceful trees, and perfect matchings. Not about leaves at one node.

## 4. Parts C and D

### a. W3 and R

**Answer.** The half "v can carry 0" has strong relatives. The half "and a leaf comes off" was **not found** with v on 0 (moderate search).

| Source | How read | What it says |
|---|---|---|
| Van Bussel 2004, Conjecture 6 | via Superdock and [`LITERATURE.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/LITERATURE.md), opened in an earlier pass | the only trees with a node that cannot carry 0 are his class D′; the stuck node has degree 1 or 2. So it implies the label-0 half of W3 and of R |
| Arnold, Vitor, IJCSMT 12(3) (2026) 295–333 | **DS6 and abstract only** | a search on rooted trees: all impossible roots found lie in one class, "the scorpion" |
| Dumas, *Almost all trees are graceful*, aiXiv 2612.03218 (Dec 2026) | **via Liu and a search snippet; not opened** | all but a share exp(−cn) of trees on n nodes have, for every node v, a graceful labelling with v on 0. Not peer reviewed |
| Rofa, [arXiv:2312.16235](https://arxiv.org/abs/2312.16235) (opened in part); [arXiv:2611.29448](https://arxiv.org/abs/2611.29448) (opened in part) | | conjecture: all symmetric spiders have 0 on every node; done for legs up to 4 |
| Chung, Hwang 1981; Rosa 1977 | via Superdock | caterpillars with all inner degrees equal, and all paths: 0 on every node |
| Fang, [arXiv:1003.3045](https://arxiv.org/abs/1003.3045) | **opened in part** | the first search stage puts the root on 0, but other methods follow, so it is no evidence for every v |
| MathWorld, [Leaf extensions](https://mathworld.wolfram.com/GracefulTreeConjecture.html) (Pegg, Weisstein) | **opened** | for every rooted tree to 22 nodes some line takes a new leaf at the root. This is R without v on 0 |
| Sethuraman, Ragukumar | via DS6 | asks: is a graceful tree minus a leaf graceful? |

* **Paths are no counterexample at degree 2.** Every node of every path can carry 0 (Rosa 1977). Cattell's exceptions concern a middle label, and the P5 exception is for α-labellings only.
* The true degree 2 failures for label 0 start at 6 nodes (Van Bussel; [arXiv:1412.6984](https://arxiv.org/abs/1412.6984), opened in part).
* No counterexample to "0 on every v of degree at least 3" was found anywhere.

### b. Kotzig 1984

**Not found again.** What can be said about its content:

* [OEIS A033472](https://oeis.org/A033472) cites pages 200 and 204 for the number of gracefully labelled trees.
* Knuth, quoted in Li, [arXiv:2610.34877](https://arxiv.org/abs/2610.34877), §1.1 (opened in part): Kotzig introduced that count and "computed it by hand for n ≤ 6 in 1984", n the number of edges.
* DS6 cites the paper only for unions of cycles.
* The graph of gracefully labelled trees is described only in Van Bussel's thesis §1.2.3, as README §33 already says. A search summary confirms that the thesis has such a "super-graph"; I did not open it.

So the two-bracket step of README §33 keeps its status, and the paper could still contain it.

### c. Side findings

* Spiders: DS6 now lists five legs (Panpa, Imnang, Wasuanankul 2025) and six (Rhys, preprint). [Dumitru and Nacu](https://hexagonmath.org/2612.05303v1) claim eleven (first pages only; not peer reviewed). README §35 says four.
* DS6 says Eshghi and Azimi verified "all trees with 30, 35, or 40 vertices". Paper not opened. I would not use it as a bound: it does not fit with Fang's 35 being the standing record.

## 5. How strong the search was

* **Moderate** for A and B: the full tree and α sections of DS6, about 25 web searches, about 20 papers fetched. **Moderate** for C. **Moderate** for D, with the paper itself out of reach.
* Blocked from here: Taylor and Francis, Elsevier, Springer, ResearchGate, Combinatorial Press, aiXiv, zbMATH, the arXiv listing API. The public repository with Dumas's Lean proof was not opened (access refused).
* **To open first:** Barrientos and Minion 2020 (free to read), then Lapierre and McGuinness 2015, then Hossain and others 2014.

## 6. Commands

```sh
cd tools/meet/referee/work_lit9 && mkdir -p /tmp/sb && g++ -O2 -w -o /tmp/sb/pairzero pairzero.cpp
python3 glue.py /tmp/sb/pairzero 01010101,0101020 01020100                            # 36 nodes
python3 glue.py /tmp/sb/pairzero 0101010102,0101010201 0101020101,0102010101          # 65, referee B's
python3 glue.py /tmp/sb/pairzero 0202010100,0201020100 0102020100,0101010102          # 65, new
python3 pairs.py | xargs -P4 -L1 /tmp/sb/pairzero 5 | cut -d' ' -f1 | sort | uniq -c   # 2,930 pairs
python3 rnd.py | xargs -P4 -L1 /tmp/sb/pairzero 45 | cut -d' ' -f1 | sort | uniq -c    # 120 random pairs
```

The four-arm α checks used the same search with v free; that variant is not kept. Digits count the leaves on successive spine nodes, starting next to v.
