# Literature for the long-arms pages, 29 December 2026

**Result.** Nothing seen contains the theorems of [`LONG_ARMS.md`](../src/lobster/LONG_ARMS.md) or
[`LONG_ARMS_2.md`](../src/lobster/LONG_ARMS_2.md), and they contain none of what was seen. Three things should change how
they are written up.

1. **Three [caterpillar](../GLOSSARY.md#caterpillar) [arms](../GLOSSARY.md#arm) at one [node](../GLOSSARY.md#node): the
   printed proof covers only some cases.** Pakpahan, Mursidah, Novitasari and Sugeng,
   [AIP Conf. Proc. 1862, 030121 (2017)](https://doi.org/10.1063/1.4991225), Theorem 2 states that any three
   caterpillars, each joined by an end of its [spine](../GLOSSARY.md#spine) to one new node v, make a
   [graceful](../GLOSSARY.md#graceful-labelling) tree. All 4 pages read on the page images;
   [details below](#pakpahan-2017-theorem-2). The statement is not contradicted; its labelling rule is graceful only
   under a size condition.
2. **"Not within a fixed distance of a spine" is not new by itself.** [α-trees](../GLOSSARY.md#alpha-labelling) with any
   number of long arms are in print, with arms of **equal size**: Barrientos and Minion 2016, Theorem 4.1; and, for two
   attaching nodes, Barrientos 2025, Theorem 2.4. What was not found is arms of **unequal, free lengths**.
3. **The question is Kotzig's.** Kotzig 1973, Theorem 6 (p. 287): lengthen one edge of any tree enough and it has an
   α-labelling. Remark 13 conjectures that among all trees of one shape (all subdivisions of one tree) only finitely many
   have none. His stretches are bare paths, ours are lobsters; page three
   ([`LONG_ARMS_3.md`](../src/lobster/LONG_ARMS_3.md), rough labellings) might reach his conjecture's form. No
   solution of it turned up (short search).

## Hits, one line each

"Ours" means pages one and two. "Read" means the statement was read in the paper.

| source | what is proved | containment | read? |
|---|---|---|---|
| Pakpahan and others 2017 (above) | states: three caterpillars joined to a node by a spine end are graceful; the rule given works when one arm is a single node or the sizes satisfy one equation | overlaps only in those cases, graceful (α only when the second arm is a single node) | yes, page images |
| Barrientos, Minion, [J. Algorithms Comput. 48 (2016) 117–125](https://jac.ut.ac.ir), Thm 4.1 | α: a chain of nodes x₁, x₂, …, joined through one node each, two caterpillars of one common size hung by an end at each x; any number | neither. Equal sizes and a middle of 1 node: covers some short-middle cases page two leaves open | yes (verified transcription) |
| Barrientos, [Utilitas Math. 123 (2025) 195–204](https://doi.org/10.61091/um123-15), Thms 2.4, 2.5 | α: two α-trees of equal size and colour classes hung, by their node numbered 0, on adjacent path nodes; repeated on path-like trees | neither. The arms can be any such α-trees, so arms on arms; sizes must match in pairs | yes (verified transcription) |
| Barrientos, Minion, [AKCE 17 (2020) 796–800](https://doi.org/10.1016/j.akcej.2019.10.001), Prop. 2 | α: four caterpillars of equal size and about equal diameter at one node, plus leaves | neither (four equal arms; ours has three unequal) | yes (verified transcription) |
| Kotzig 1973, Lemmas 10–13, Thm 6 | α after lengthening one edge enough; two trees joined by a long path | neither: one long **bare** stretch in a fixed tree | yes (verified transcription) |
| Burzio, Ferrarese, Discrete Math. 181 (1998) 275–281 | every edge of a graceful tree replaced by a path of one fixed length: graceful | neither. Covers some "0 and 2 in turn" stretches, which ours excludes | survey sentence only |
| Sethuraman, Murugan, Electron. Notes Discrete Math. 53 (2016) 133–147 | start with a caterpillar, hang a copy of a caterpillar at every non-leaf, repeat: graceful (a search summary says α) | neither: all hung pieces are copies, at every node | survey sentence and search summary |
| Barrientos, Minion, series-parallel operations (survey 29th ed., ref. 543) | α for trees of at most 4 edges per node cut into paths of 11 edges, the 4-edge nodes an even distance apart | neither on its face (bare paths, fixed lengths); the sentence is broad, worth reading | survey sentence only |
| Barrientos, Minion, chain trees (survey ref. 536) | for α-trees T₁…T_s, **some** way of gluing them in a chain is α | neither: the gluing nodes are not free | survey sentence; special case of 3 read in Barrientos 2025, Lemma 2.1 |
| Barrientos (survey ref. 540; ref. 519) | copies of one caterpillar of diameter 4 joined in a chain: α. Paths of lengths 0, 1, 2, … on a path: α | neither | survey sentences only |
| [Hossain and others 2014](https://doi.org/10.1155/2014/194759) | many caterpillars at one node with equal sizes and equal level counts: graceful | neither | search summary only |
| Huang, Kotzig, Rosa 1982 | trees with at most 4 leaves graceful; joining at the node numbered 0 | neither (spiders with bare legs) | yes, earlier ([LITERATURE.md](../LITERATURE.md)) |
| Chen, Lu, Yeh 1997; Koh, Rogers, Tan; Stanton, Zarnke | rules that join or copy labelled trees | ours uses the joining rule; none states a family like ours | first: read earlier; others: survey sentence |
| Van Bussel 2004; Luiz, Campos, Richter (report 2017) | which node can take 0; α for some [lobsters](../GLOSSARY.md#lobster) | neither: bounded diameter or bounded distance from a path | yes, earlier |
| Survey rows for Jesintha–Sethuraman (banana trees), Pradhan–Kumar (combs), Mishra–Panigrahi (lobsters), Shan–Zhong (spiders) | families of small depth or bare legs | neither | survey sentences; Shan–Zhong read earlier |

**On the two shapes asked about.** *Three long lobster arms at one node, any lengths:* not found. Known nearby: three
bare paths (Huang, Kotzig, Rosa); three caterpillars under a size condition, graceful (Pakpahan). *Arms on arms to any depth
with free lengths:* not found; with matched sizes see Barrientos 2025 and Sethuraman–Murugan.

## Pakpahan 2017, Theorem 2

Arms T₁, T₂, T₃ with m₁, m₂, m₃ nodes, joined to v at v₁, v₂, v₃. "Odd level" means an odd distance from v.

* **Misprint.** Step 7 of Algorithm 2 gives T₂'s odd levels as r₁+r₃+1, r₁+r₃+2, …, r₁+r₂+r₃. The upper end should
  be r₁+r₃+m₂−r₂−1. With that reading the rule reproduces the paper's Figure 3 node for node.
* **When the labelling is graceful** (no exception among all 35,937 ordered triples of caterpillars with at most 7
  nodes): exactly when m₂ = 1, or **m₂ = s + 1 + d**, where s counts the nodes of T₃ on odd levels and d the
  neighbours of v₂ inside T₂. Figure 3 satisfies it (7 = 5 + 1 + 1). The step that needs it is the label of v₂,
  m₂+m₃+r₁: the edges from v₂ into T₂ then have the right lengths only under this equation.
* **Smallest failure:** three arms of 2 nodes (the [spider](../GLOSSARY.md#spider) with three legs of 2 nodes,
  7 nodes). The tree is graceful; this rule does not label it.
* **Choosing which arm is T₂** helps: 4,644 of the 6,545 unordered triples have a working choice. The others do not,
  and reordering nodes inside a level rescued none of 504 failing triples with arms of at most 5 nodes.
* **α-labelling?** Exactly when T₂ is a single node. In general it cannot be: the 7-node spider above has none.
* **Repair.** One change to steps 6 and 7 is enough *when it can be carried out*: keep T₁ as printed, and give
  W = T₂ + v + T₃ (itself a caterpillar) any graceful labelling with v on 0, raised by r₁; v₁ takes the label above
  it. This is the leaf lemma. It proves the triple as soon as one of the three pairs has such a W. Every one of the
  6,545 triples has one (arms of at most 7 nodes, computer search), but 7 of 561 pairs do not take 0 at v, and that
  some pair always does is **not proved** here. It is a special case of which nodes of a caterpillar can take 0.

Check: [`src/pakpahan.py`](../src/pakpahan.py) (about 30 seconds).

**What may be said:** "Pakpahan and others (2017) state that three caterpillars joined at one node make a graceful
tree; the labelling given works only under a condition on the sizes."

## Sweep of arXiv and hexagon since 2024

**Nothing found that contains pages one or two, or is contained in them.** New to these pages, by search summary only:

| source | what it says | to us |
|---|---|---|
| [arXiv:2605.02303](https://arxiv.org/abs/2605.02303) (2026) | [spiders](../GLOSSARY.md#spider) with legs of three edges, plus leaves at the centre, are graceful | neither (short legs) |
| [arXiv:2603.05662](https://arxiv.org/abs/2603.05662) (2026) | near α-labellings of a family of trees that have no α-labelling | neither |
| [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) (2026), already in LITERATURE.md | spiders, one leg of any length | neither (bare legs) |

Limits: web search only; arXiv's listings and hexagon's own index were not browsed (the container cannot reach them,
and searches aimed at hexagon returned none of its pages). Hexagon preprints already in
[`LITERATURE.md`](../LITERATURE.md) were not reread. A preprint could be missed.

## Suggested wording for the "Prior work" sections (not applied)

> Method: Kotzig's joining rule. Trees with α-labellings and any number of long arms are known when the arms match in
> size (Barrientos and Minion 2016; Barrientos 2025); Kotzig 1973 treats one long bare path in any tree. Here the arm
> lengths are free.

## Papers behind a wall

The network of this container blocks publisher sites, open-access ones included. For the author to decide, in order:

1. Barrientos, Minion, series-parallel operations (survey ref. 543).
2. Sethuraman, Murugan 2016.
3. [Hossain and others 2014](https://doi.org/10.1155/2014/194759) (open access).
4. Burzio, Ferrarese 1998.

## How far this looked

About a dozen web searches, the stored transcriptions of Kotzig 1973 and three Barrientos(–Minion) papers, and the tree
and α sections of Gallian's 29th edition (the connector returned the text without the reference list, hence "survey
ref."). For arXiv and hexagon since 2024 see the sweep above. Our own earlier rows were not searched again.
