# Literature lookup

What the notebook's literature passes found, in one place. Each line says what the source is used for here and
how it was read. "Quoted" means read only through another paper's quotation; "not opened" means wanted and not
reached. The passes are ledger rows 75, 86, 101, 103 and 106 of
[`tools/meet/FINDINGS.md`](tools/meet/FINDINGS.md); quotes there were collected by search agents and not
re-verified by hand. Nothing here is a claim of novelty.

PDFs are not kept in this repository (see "Where the papers live" at the end).

## Used as Classical in the README

| Source | What it gives | How read |
|---|---|---|
| Rosa, *On certain valuations of the vertices of a graph*, 1967 | graceful and α-labelings; caterpillars | not opened |
| Huang, Kotzig, Rosa, *Further results on tree labelings*, Utilitas Math. 21 (1982) 31–48 | gluing an α-labeled tree and a graceful tree at the right labels is graceful (README §29, throat and gluing lemmas) | quoted in [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Lemma 1 and [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Thm 2.34 |
| Fang, *A computational approach to the graceful tree conjecture*, [arXiv:1003.3045](https://arxiv.org/abs/1003.3045) | every tree on at most 35 vertices is graceful | opened |
| Hrnčiar, Haviar, *All trees of diameter five are graceful*, Discrete Math. 233 (2001) | transfers of leaves; diameter ≤ 5 | quoted in [arXiv:1402.6570](https://arxiv.org/abs/1402.6570), [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) |
| Gnang, Wass, *Growing graceful trees*, [arXiv:1808.05551](https://arxiv.org/abs/1808.05551); Gnang, [arXiv:2202.03178](https://arxiv.org/abs/2202.03178), [arXiv:1811.07614](https://arxiv.org/abs/1811.07614), [arXiv:2409.01981](https://arxiv.org/abs/2409.01981) | the permutation "vertex label ↦ induced edge label" (permutation basis γ), which is π of README §30; the Composition Lemma | opened |
| Gallian, *A dynamic survey of graph labeling* (DS6), [Electron. J. Combin.](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6) | the survey; searched by keyword in each pass | opened (grep) |

## Close relatives of results in README §24–30

| Source | Relative of | Difference |
|---|---|---|
| MathWorld, [Graceful Tree Conjecture](https://mathworld.wolfram.com/GracefulTreeConjecture.html), "Leaf extensions" (Pegg) | the sorted-gap insert (§24) | states the shift-and-insert move; no exact criterion, no statement about which leaves stay removable |
| Younso, hexagon [2612.01478v1](https://hexagonmath.org/2612.01478v1), [2612.01473v1](https://hexagonmath.org/2612.01473v1) | suffix criterion (§24); obstruction to leaf insertion | credited in §24; marked AI-generated and not human-checked by its host |
| Van Bussel, *0-centred and 0-ubiquitously graceful trees*, Discrete Math. 277 (2004) 193–218; MSc thesis *Towards the Graceful Tree Conjecture*, Toronto 2000 | PD (§29): which vertex can carry label 0 | **opened** (ledger row 108). His Conjecture 6: the only trees with a vertex that cannot be labelled 0 are a class D′ (a path hung on the centre of certain diameter-4 trees with centre degree 2); proved for diameter ≤ 4, computer-checked n ≤ 14 (0-centred form n ≤ 18). In every exception the stuck vertex has degree 1 or 2 and the largest degree is ≥ 3, so Conjecture 6 implies the label-0 half of PD. The 6-node example of §29 is his Fig. 1 ("well known"). Nothing on interior leaves coming off; only sprouting and pruning the leaf labelled m next to 0. Closed configurations (Def. 10, Lemma 11) are a relative of the twin and clone lemmas. No permutation or cycles. |
| Hua, Krop, Raridan, [arXiv:1412.6984](https://arxiv.org/abs/1412.6984) | the 6-node failure of PD for degree one less than largest | a 6-vertex tree that is not 0-centred |
| [arXiv:2312.16235](https://arxiv.org/abs/2312.16235) §1 | clone lemma (§29) | only leaves with top labels on the vertex labelled 0 |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), [arXiv:1402.6570](https://arxiv.org/abs/1402.6570) | clone lemma, loop move | transfers move leaves with labels fixed under a sum condition; no permutation, no cycles |
| Gnang, Composition Lemma ([arXiv:2202.03178](https://arxiv.org/abs/2202.03178) Lemma 25) | loop move (§30) | re-hangs every vertex on its grandparent, allows relabelling, an inequality |
| Vietri, Util. Math. 89 (2012) 275–287 (preprint, 14 pp.) | the identity of §30 | **opened** (ledger row 108): elementary symmetric functions of the edge differences mod 2, applied to spiders; no exact integer identity; the §30 identity reduces mod 2 to Rosa's degree-1 condition, not to his degree-2 one. His Australas. J. Combin. 73 (2019) 261–273: not opened |
| Dumitru, Nacu, [arXiv:2607.12597](https://arxiv.org/abs/2607.12597); Sethuraman, Ragukumar 2017 (via DS6) | fixed-end lemma, two-end form (§27) | found in pass 3 as relatives; see ledger row 75 |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Lemma 3.34; [arXiv:1402.6570](https://arxiv.org/abs/1402.6570) Thm 4; Balbuena, García-Vázquez, Marcote, Valenzuela, Appl. Math. Lett. 20 (2007) 370–375 (**not opened**, via DS6) | the no-search class and two-stack lemma (§31) | simplest case (all leaves at one depth, odd child counts) is theirs; leaves above the last two levels, and leaf siblings there, are not covered; the two-stack machine is the Hrnčiar–Haviar first-type transfer chain |
| Adamaszek, [arXiv:math/0608513](https://arxiv.org/abs/math/0608513); [OEIS A006967](https://oeis.org/A006967) | graceful labelings of paths | counts; nothing on cycles of π |

## Not found, after a partial search

Fixed-end lemma and two-end form (§27); sibling lemma (§28); survival rule, the peel-preserving half of the throat
and gluing lemmas, path law, two-stars lemma, clone lemma, PD (§29); loop move, any bound on the cycles of π,
the leaf bound (§30).

## Wanted and not reached

Huang–Kotzig–Rosa 1982 (the paper itself) · Rosa 1967 · Chung, Hwang, Ars Combin. 11 (1981) ·
Hrnčiar–Haviar 2001 (the paper itself) · Balbuena et al. 2007 · Koh, Rogers, Tan (several) · Burzio, Ferrarese, Discrete Math. 181
(1998) · Barrientos, Australas. J. Combin. 33 (2005); Barrientos, Minion 2017; Barrientos 2020 · Vietri 2019 · Sheppard, Discrete Math. 15 (1976) · McGill, Ollis, Discrete Math. 342 (2019) · Luiz, Campos, Richter on
0-rotatable caterpillars · Broersma, Hoede 1999 · Horton's thesis · [arXiv:2605.02303](https://arxiv.org/abs/2605.02303)
(download failed) · MathSciNet and zbMATH (no access) · a systematic arXiv sweep (listing API blocked).

## Where the papers live

* This file: citations, links and what each source was used for. Public.
* PDFs: not in this repository. Open-access papers are linked; paywalled papers must not be committed to a
  public repository.
