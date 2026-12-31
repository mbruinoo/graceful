# Anything in print near "every tree, error n^ε"? (31 Dec 2026)

[Brief](briefs/2026-12-31_small_power_search.md). Reading only; no outside code run. Starts from [`lit_nearly_31dec.md`](lit_nearly_31dec.md) and does not repeat it.

**The statement looked for:** every tree on n nodes has a bijective numbering 0..n−1 with the k-th shortest edge within K(ε)n^ε of k, for all k.

**Nearest in one sentence:** apart from the claimed exact theorems (Gnang, Younso: every large tree graceful, proofs not checked here, which would contain the statement), the nearest result found is still
[Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331), Theorem 1.3, with error εn for large n and no rate; **no power saving n^(1−c) for all trees was found, let alone n^ε.**

| who | what | how near | read |
|---|---|---|---|
| [Letzter, Pokrovskiy, Williams, 2511.11331v2](https://arxiv.org/abs/2511.11331) | at least (1−ε)n distinct lengths, every large tree | nearest: error εn | §1, §2.2 and the start of the proof in §6 |
| the same, §6 (our inference, not their statement) | the proof picks constants ∆0 ≪ ... ≪ ∆(4/ε) ≪ n, a chain of 4/ε steps | as written it could give only a very slow rate, far from n^(1−c) | the passage |
| [Gnang](https://arxiv.org/abs/2202.03178), [Younso](https://hexagonmath.org/2612.01789v4) | claim: every large tree graceful | contains the statement, if right | not reopened; see the earlier note |
| [Montgomery, Pokrovskiy, Sudakov, 1803.03316](https://arxiv.org/abs/1803.03316) | rainbow copy of every tree with up to about n/k nodes when each node sees each colour at most k times; almost-harmonious labelling of all trees | cyclic sums; distance on the line is 2-bounded, so it reaches trees of about n/2 nodes. Not our statement | abstract (paraphrased by the fetch tool) |
| [Allen and others, 2106.11720](https://arxiv.org/abs/2106.11720); [Joos, Kim, Kühn, Osthus, 1606.03953](https://arxiv.org/abs/1606.03953); [Böttcher and others, 1404.0697](https://arxiv.org/abs/1404.0697) | tree packings, under degree bounds | packings, not numberings of one tree on the line | search summaries only |

**Looked, nothing found**

* Edge-length distribution, linear arrangements with a prescribed length profile, discrepancy of edge lengths: only papers on the sum of edge lengths.
* Tree packing or approximate Ringel with a polylogarithmic or power-saving leftover: nothing stating it for all trees.
* Follow-ups to 2511.11331 or 1608.01577 with a rate: none seen. A search listing gave a 2026 journal for 2511.11331; a second search did not confirm it and the arXiv page has no journal reference.
* Difference sets, graceful permutations: nothing relevant in the one search (little effort; Golomb-type words were not tried).

**Limits.** About twenty web searches; no citation index, so "citations of the four papers since 2024" is by web search only and is weak. Citations of Liu 2612.24069 and Rosa–Širáň were not found this way beyond what the earlier note lists.
The search tool's summaries are second-hand. This is a partial search, not a proof of priority.
