# Has anyone stated a size for "large"? (1 Jan 2027)

**Yes. C. D. Long, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), claims that every tree with at least 10^550000 nodes is graceful.**
If it holds, it is far below our N(η) of [README §55](../README.md) (16 exponentials), covers all three kinds of trees at once, and its long-stretch case contains [§56](../README.md) with a smaller constant.
It is a claim: primarily AI-generated, not refereed, not formally verified; its author says he checked the strategy and selected estimates. We read the opening, not the proof.

Brief: [2027-01-01_explicit_size_search](briefs/2027-01-01_explicit_size_search.md). Read only; nothing third-party was run.

| who | what | link | date | read | against ours |
|---|---|---|---|---|---|
| C. D. Long | every tree with n ≥ 10^550000 is graceful; uses Younso, Folz and Liu as inputs. v1 gave an iterated tower G₄(10^1000), v2 and v3 towers (page's summary) | [v4](https://hexagonmath.org/2612.09063v4) | 27 Dec (v1), v4 27 or 28 Dec | v4: abstract, introduction, guide, Theorem 1 of Part A, the sparse assertion of Part V5 §1, provenance; **proof not read**. v1: first page. v2, v3: not opened | smaller than §55 for any fixed η; **one size for all trees**, which §§55, 56 do not give |
| C. D. Long, Part V5 §1 | N ≥ 10^1900 and N ≥ 10^1320·m (N edges, m stretches) is graceful | same | same | statement and start of its proof | contains [§56, Theorem L](../README.md) (N ≥ 10^5610·m) |
| A. Younso | one long path suffices: pieces joined by r paths are graceful if the longest has at least (2r)^(Cb) edges (pieces of at most b nodes); C not stated | [2612.12998v1](https://hexagonmath.org/2612.12998v1) | 31 Dec | abstract, §1, part of §2; proof not read. Says "we do not claim a new general order bound"; page: no part understood by a human | new shape: only the *longest* stretch is asked for; no number |
| X. Zhang | α-labelling for ℓ leaves and N − 1 ≥ (2ℓ − 3)[2^16(2ℓ − 1)]^50000 | [2612.06107v1](https://hexagonmath.org/2612.06107v1) | 22 Dec, no new version | abstract (page) | answers question 1 of [the 30 Dec note](large_trees_numbers_30dec.md) (a power, no tower), as a claim |
| A. Younso | every sufficiently large tree; v5 (98 pp., manuscript v1.7) corrects a connector in App. P.4; "no effective cutoff" | [v5](https://hexagonmath.org/2612.01789v5) | new version 30 Dec | abstract and version list (page summary); PDF not read | no number. Our [27 Dec map](large_trees_claim_map_27dec.md) is of v4 |
| F. Folz | one new commit, "Clarify archive links and the matching attribution"; README: "no explicit threshold" | [repository](https://github.com/Altifina-Dev/graceful-tree-lean/commits/main) | 30 Dec | commit list and README (page summary); new paper text not read | no number |
| E. Gnang | v4 is still current | [arXiv](https://arxiv.org/abs/2202.03178) | 27 Dec | abstract and history (page summary) | nothing new; n₀ not computed at our earlier reading |
| B. Liu | v1 only; N ≥ 10^1500·q | [arXiv](https://arxiv.org/abs/2612.24069) | 15 Dec | abstract and history (page summary) | unchanged; Long uses it |
| walidelkersh | Lean after Younso; three commits of 29 Dec (checkers, axioms, a label bound); README: no value for n₀ | [commits](https://github.com/walidelkersh/large-trees-graceful/commits/main) | 27 and 29 Dec | commit list and README (page summary) | no number |

**The gap from 35 nodes.** The only remark found is Long's: "Even the new exceptional range is far beyond practical enumeration." No discussion of how to close it was found.

**Checks beyond 35 nodes.** None found. A search summary says MathWorld reports an unpublished check by Fang (2012) up to 39 nodes; page not opened, not verified.

**Not reached.** The arXiv listing API (refused by the network rules), proofatlas.ai and vibemathed.com (hosts not allowed). So a new arXiv paper could be missed; Zenodo and OpenAlex queries showed no other size statement.

**For the next step (untried).** Before a single size of our own is stated, someone should read Long's Part V5 §1 (a short, self-contained-looking sparse case) and the list of inputs of Part A Theorem 1.

**Words.** *Stretch:* a bare path between two nodes that are leaves or have three or more neighbours (one leg of a spider). *Tower:* 10^(10^(10^…)).
