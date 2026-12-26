# Public work on graceful trees: repositories, deposits, preprints, lists (26 December 2026)

## Result first

1. **Nothing found states the theorems of README §42** (every node of a caterpillar takes every place), **the
   placement statements of §43.1 and §43.2, or the joining theorem of §44** (with its bound |B| ≤ 2s).
   "Not found", from a partial search (gaps at the end); not a claim of novelty.
2. **Four things we should credit or compare, none yet in the README** (details in §1):
   * §43.3 (α for lobsters with at most 3 edges per node) has a published predecessor for part of the class:
     Luiz's thesis, Thm 4.4, very likely also Luiz, Campos, Richter 2019. It is in our notes, not in §43.3.
   * §24 (the test for where a new leaf fits): Khalladi's deposit of **16 August 2026** states and proves it,
     before the preprint of 12 December that §24 names as the first place.
   * §43 and §44: Panigrahi and Mishra 2009 join arbitrarily many lobsters keeping α with a condition on the end
     node's label. Known to us **second-hand only**; it should be read before §43 or §44 is presented as new.
   * The growth property is OEIS A338987's "rooted graceful" (Sheppard 1976).
3. **To build on:** Younso's rule table and Lean files are downloadable (the table is already checked, ledger row
   324); Google DeepMind's `formal-conjectures` has a Lean statement of the conjecture under Apache-2.0.
4. **Whole conjecture:** no credible claim of a proof for all trees. There are many claims for large classes,
   nearly all AI-assisted and not peer reviewed.

**How read.** One session and two helpers. "Full" = the text itself; "summary" = a web tool's summary of a page,
not verbatim; "listing" = a search result or catalogue line only. Nothing downloaded was run or committed.
Ways of working are in [`process_notes.md`](process_notes.md).

## 1. What contains or overlaps our statements

### §43.3: α-labellings of lobsters with at most 3 edges per node
* **Luiz, thesis (Unicamp 2018), Theorem 4.4, pp. 92, 105** (read earlier,
  [our notes](literature_luiz_thesis_25dec.md)): "Let G be a lobster with Δ(G) = 3 and without Y-legs. If G has at
  most one forbidden ending, then G has an α-labelling." Our theorem covers this class and the rest. §43.3's
  "prior work" paragraph does not mention it.
* **Luiz, Campos, Richter**, *On α-labellings of lobsters and trees with a perfect matching*, Discrete Appl.
  Math. 268 (2019) 137–151, [doi](https://doi.org/10.1016/j.dam.2019.05.004). Peer reviewed. **Snippet of the
  abstract only**; no free copy was reached. It appears to be the published form of the theorem above.
* **Possible consequence (to check, not claimed here).** The thesis asks (p. 161) whether lobsters of this kind
  with two forbidden endings (Question 7.2), or with Y-legs (7.3), on at least 15 nodes have an α-labelling.
  §43.3 answers yes to both if the family `(0P)^k 0` lies in the thesis's family F and has no Y-leg. The
  definitions of "Y-leg", "forbidden ending" and F are not in our notes.
* **Graceful only:** Younso's [subcubic lobster deposit](https://zenodo.org/records/23932907) (3 Nov 2026) and
  [repository](https://github.com/Aky-lab/subcubic-lobsters-graceful). Already credited in §43.3.
* **Stronger in degree, weaker in kind:** `sparklesviii23/solved-conjectures`,
  [degree-four lobsters](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/graph-theory/bermond-degree-four/PROOF.md)
  ([issue 59](https://github.com/sparklesviii23/solved-conjectures/issues/59), 13 Dec 2026). "Every finite lobster
  tree of maximum degree at most four has a graceful labeling. The result has no bound on the number of vertices."
  Graceful, not α. Induction on a four-port word encoding with a finite certificate and a checker in Node
  (45,498 block keys, 9,092 tree keys). Its Lean checks only the arithmetic of the join. Not refereed; the checker
  was not run by us. Proof notes read in full. Licence: all rights reserved. **This was seen only as a snippet
  before** ([`younso_read.md`](../tools/meet/referee/younso_read.md)).

### §43.1, §43.2, §44: chosen places at the spine ends, and joining
* **Panigrahi and Mishra**, *Larger graceful and interlaced lobsters obtained by joining smaller ones*, Southeast
  Asian Bull. Math. 33 (2009) 509–525. **Not opened.** As reported in Zhu's preprint (next line; read by us in
  that passage): "interlaced" there is α; Thm 3.2(b) "insert[s] edges between arbitrarily many lobsters of
  diameter at least five, preserving an interlaced labeling together with an invariant on the end-vertex label";
  Thms 4.2, 4.6 extend to chains of any length; Lemma 4.5 gives α-labellings for lobsters whose spine nodes each
  carry one star and ℓ leaves.
* **Zhu (Xishun)**, [explicit α-labellings of uniform lobster families](https://zenodo.org/records/24082641)
  (9 Nov 2026, preprint, CC BY 4.0). Read: pp. 1–12 and the related-work passages. Its families mostly have more
  than 3 edges per node. Its related-work table is a good map of the joining literature.
* **Barrientos**, *Special graceful labelings of irregular fences and lobsters*,
  [Universal J. Math. Appl. 2(1) 2019](https://dergipark.org.tr/en/pub/ujma/article/520682). Snippet only.
* **sparklesviii's proof notes** (above) label "blocks" with a chosen first-node label (input) and last-node
  label (output) and join them by one edge. Their bridge join is the classical rule (Kotzig 1973; Chen, Lu, Yeh
  1997). One statement there is about paths: "A path of m bare vertices has a block from p to p when m is at
  least 2p+1, except possibly m=4p+1" (compare Cattell 2007 and Flandrin, Fournier, Germa 1983, both Classical
  for us). Their research file lists further α blocks with chosen ports for particular families
  ([UPDATES.md](https://github.com/sparklesviii23/solved-conjectures/blob/main/research/bermond-lobster/UPDATES.md)).

### §42: caterpillars, every node on every place
Nothing found that states it or a class of it. Nearest: Levinstein's paths with 0 at a chosen position in an
α-labelling (Rosa's case again), and Sato's α-labellings of three-arm spiders with the centre on 0 (§4 table).

### §24: where a new leaf fits
**Khalladi**, [*Gap Extensions of Graceful Labelings*](https://zenodo.org/records/21959907), 16 Aug 2026, CC BY
4.0. **Theorem 3, read in the text:** "The gap extension of (T, f) at (r, L) is graceful if and only if
Cut_f(L) = Tail_f(d\*), d\* = |f′(r) − L|." In words: the edges crossing the gap are exactly the edges of length at
least d, and d is the length of the new edge. That is T1/T2 of README §24. It also has: a leaf added through a
gap can be followed by another on the same node, for ever (Thm 7), and a rule for which gaps of other nodes
survive (Thm 10); checked on all rooted trees to 8 nodes. §24 should name it beside Younso's 12 December preprint.

### The growth property (README §1–8)
OEIS [A338987](https://oeis.org/A338987), "rooted graceful labelings": every edge of length below n touches a
longer edge (Sheppard, Discrete Math. 15 (1976) 379–388; not opened). For a tree this is our growth property.
The sequence counts all graphs, not only trees, so its terms differ from ours.

### Moves between labellings (README §2–3, §33)
Nothing new that overlaps the slides. `Aky-lab/graceful-tree-reconfiguration` is Younso's known preprint
2612.01471 (already compared). Kelly Rhys, [reconfiguration geometry](https://zenodo.org/records/25661114)
(26 Dec 2026; pp. 1–2): moves permute labels on a **fixed** tree, with families needing large moves.

### Exhaustive checks and OEIS
No public table of growth labellings to 23–26 nodes or of slot/depth sets was found. OEIS
[A373721](https://oeis.org/A373721) (known). α counts: [A392797](https://oeis.org/A392797) (all trees),
[A395104](https://oeis.org/A395104) (paths, to n = 55); [A006967](https://oeis.org/A006967),
[A033472](https://oeis.org/A033472).

## 2. What we could build on

| What | Where | Licence; cite | Use |
|---|---|---|---|
| Younso's 6,104-row table, Lean 4.33 files | [Zenodo 23932907](https://zenodo.org/records/23932907) | none stated: do not copy | checked (row 324); compare statements, re-implement |
| Lean statement of the conjecture | [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Wikipedia/GracefulLabeling.lean) | Apache-2.0 | align `lean/GTCStatement.lean` with it |
| Caterpillars have α-labellings, in Lean | [atlas-lean PR 51200](https://github.com/facebookresearch/atlas-lean/pull/51200) (merged 24 Dec; summary only) | licence file GitHub does not recognise: check first | a base for Lean work on §42 |
| Path counts by both end labels, n = 5..71 (Moriyama) | [Zenodo 23801688](https://zenodo.org/records/23801688) (listing) | CC BY 4.0; DOI | test data for paths |
| α-labellings of all trees to 12 nodes as edge lists | linked from [A392797](https://oeis.org/A392797) (McKone's file; not opened) | OEIS terms | independent test of our census code |
| Graceful labellings as Prüfer codes | [IgorBlokhin/Graph-Theory](https://github.com/IgorBlokhin/Graph-Theory) | MIT | test data |
| All labellings of one graph | [Atilio-Luiz/backtracking_graceful_labelling](https://github.com/Atilio-Luiz/backtracking_graceful_labelling) | none | re-implement only |
| Two-hub trees with no α-labelling | [sem-lobsters](https://github.com/thefullnacho/sem-lobsters) | MIT, except Brinkmann's bundled program (his conditions) | context for Question 6.2.1 above 3 edges per node |

## 3. Claims of the whole conjecture or of large parts

None of these is peer reviewed. Nothing here counts as Proved or Classical for us.

| Claim | Who, date | Standing; licence | Read |
|---|---|---|---|
| Every tree (the whole conjecture) | Keen, [Zenodo 19216697](https://zenodo.org/records/19216697), Mar 2026 | no file, abstract withheld: not credible as it stands | record |
| Every tree (title only) | [lean4human L4H](https://github.com/lean4human/L4H-20261212-192803-EFFA-EveryFiniteTreeAdmitsGracefulLabeling) | Apache-2.0; not checked | listing |
| All large trees, no cutoff | Younso, hexagon 2612.01789 | AI-generated (host) | known, read in part |
| All but an exp(−cn) share are graceful with any node on 0 | Dumas, [repository](https://github.com/udoj/almost-all-trees-are-graceful), 9 Dec | states that an AI model produced almost all of it; no licence | summaries |
| α for trees with few leaves against their size | Xuchen Zhang, [eiwoqu/graceful-trees](https://github.com/eiwoqu/graceful-trees), 22 Dec (N − 1 ≥ (2l−3)[2^16(2l−1)]^50000) | AI-written; CC BY 4.0 text, MIT code | README summary |
| Related: large trees with few leaves | Folz, [graceful-tree-lean](https://github.com/Altifina-Dev/graceful-tree-lean) | AI-assisted; none | README summary |
| Every tree with at most 5 leaves | Uyar, [Zenodo 24765082](https://zenodo.org/records/24765082), 3 Dec; [code](https://github.com/aliuyar1234/verified-combinatorics) | Lean; record CC BY 4.0, repository none | pp. 1–4 |
| Lobsters with at most 4 edges per node | sparklesviii (§1) | all rights reserved | full notes |
| All spiders with equal legs: any node on 0 | Levinstein, [Zenodo 24536097](https://zenodo.org/records/24536097), 25 Nov; also [tirpitzsuki-sketch](https://github.com/tirpitzsuki-sketch/zero-rotatability-equal-leg-spiders) | AI-assisted, Lean; CC BY 4.0 / none | full / summary. Would settle the symmetric-spider conjecture [LITERATURE.md](../LITERATURE.md) lists as open beyond legs of 4 edges |
| Spiders with 6, 7, 8–11 legs (various) | Rhys [24506148](https://zenodo.org/records/24506148), [24507352](https://zenodo.org/records/24507352); Sato [24315259](https://zenodo.org/records/24315259), [25272678](https://zenodo.org/records/25272678); [stksk310](https://github.com/stksk310/graceful-spider) | Lean in part; CC BY 4.0; Apache-2.0 | pages 1–4 or listings |
| Diameter-6 classes | [Jin-cpu](https://github.com/Jin-cpu/graceful-diameter-6-trees-lean4); Zenodo [25629631](https://zenodo.org/records/25629631), [23253875](https://zenodo.org/records/23253875), [24634123](https://zenodo.org/records/24634123), [22850790](https://zenodo.org/records/22850790) | AI stated for the first; MIT / CC BY 4.0 | summary / listings |

## 4. The rest

| Link | What | Licence; cite | Read |
|---|---|---|---|
| [tearsofphoenix/graceful-trees](https://github.com/tearsofphoenix/graceful-trees) = [Zenodo 25089490](https://zenodo.org/records/25089490) | lobster and caterpillar-chain formulas, an α gluing, small checks | MIT code, CC BY 4.0 text; CITATION.cff | summary |
| [NulHrz/GracefulLab](https://github.com/NulHrz/GracefulLab) | leaf-by-leaf growth with insertion reaches 983 of 987 shapes to 12 nodes | MIT | summary |
| [EgypyTurtle](https://github.com/EgypyTurtle/GracefulTreeConjectureExperimentsProject) | certificates for 5-leaf trees to 63 edges | MIT | summary |
| [gexahedron/graceful-labeling](https://github.com/gexahedron/graceful-labeling) | rotatability experiments; counts of α-labellings | MIT | README |
| [Okechukwu question refuted](https://github.com/the-omega-institute/trureturing/issues/46305) | bot, 7-node example against arXiv:2611.01340 | none seen | summary |
| [constwuys06-web](https://github.com/constwuys06-web/graceful-leaf-extensions), [Mofusigil](https://github.com/Mofusigil/graceful-leaf-extensions-lean) | many leaves at 4 nodes makes a tree graceful | MIT + CC BY 4.0 stated (first) | summary / listing |
| [zxcipo753](https://github.com/zxcipo753/unrestricted-quantitative-graceful-trees) (Peng, Wu) | labels up to n + o(n), chosen nodes | unrecognised / none; CITATION.cff in Zenodo 25052577 | summary |
| [Younso's other repositories](https://github.com/Aky-lab) | companions of the hexagon preprints | none detected (some text CC BY-SA 4.0) | summary / listing |
| [beedbyte](https://github.com/beedbyte/graceful-spiders), [mihai906](https://github.com/mihai906/spider-gracefulness-supplement), [gist Ajaypal260](https://gist.github.com/Ajaypal260/4f560438379f4285b73d8838c3d6a17a) | spiders | none seen | summary |
| [udoj/graceful-trees](https://github.com/udoj/graceful-trees), [zsdwudige/kuuk](https://github.com/zsdwudige/kuuk), [scronge](https://github.com/scronge/Graceful_Tree_Conjecture_Explorer), [gist log](https://gist.github.com/sennsennsennshuu/62e300360f200b85c23135edf86660da) | notes, explorers, a handed-back attempt | none / none / MIT / none | summary |
| [walidelkersh/KRR](https://github.com/walidelkersh/KRR) | Lean on a step of Gnang's 2202.03178, said to show a contradiction. Check before citing Gnang | none | listing |
| [Jiang and others, arXiv:2610.02945](https://arxiv.org/abs/2610.02945); [Zenodo 25517304](https://zenodo.org/records/25517304) | AI-proposed spider claims; exact-search solver comparison | CC BY 4.0 (deposit) | abstract / listing |
| [graph-conjectures](https://github.com/graph-theory-AI/graph-conjectures), [-rocq](https://github.com/graph-theory-AI/graph-conjectures-rocq), [Svyable/500](https://github.com/Svyable/500) | problem lists; the Rocq one states the conjecture only | Apache-2.0 (rocq) | summary |

**Formalisations.** No graceful-labelling file found in mathlib, the Isabelle archive of formal proofs or Metamath;
weak checks (web search only) of Mizar and the Lean chat archive. Open statement-only pull requests in
`formal-conjectures`: Bermond's lobster conjecture (#11657) and three relatives.

**arXiv 2024–2026.** No paper on α-labellings of lobsters or caterpillars turned up. Listing pages were cut off,
so the sweep is not complete.

## 5. Not reached

* **MathOverflow and Math StackExchange:** the fetch tool refuses both. Nothing collected.
* **HAL:** answered with its anti-robot page. **Zenodo, doi.org:** refused by the fetch tool; one helper read
  Zenodo through the session's proxy, so the Zenodo search is that helper's alone.
* **Not on the network list:** export.arxiv.org, api.figshare.com, api.osf.io, api.stackexchange.com,
  www.ic.unicamp.br, udoj.github.io, proofatlas.ai, vibemathed.com.
* Panigrahi and Mishra 2009; the 2019 article of Luiz, Campos, Richter; Sheppard 1976.
* Search engines and GitHub search are not exhaustive. New deposits are appearing daily (several dated 25–26 Dec).
* One departure from the helpers' instructions: one fetched four public files of the sparklesviii repository with
  `curl` instead of the web fetch tool.
