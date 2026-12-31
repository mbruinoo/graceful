# Is "nearly graceful with a rate" in print? (31 Dec 2026)

**Not found.** In what was read or searched, no statement that every tree on n nodes can be numbered by 0..n−1 with the k-th shortest edge
within O(√n) of k, or, for at most Δ edges at a node, within O(log n). The **o(n) form is in print**, for large n, with no rate:
it follows in a few lines from the theorems below. So the news in [README §47](../README.md#47-nearly-graceful-on-the-line-the-k-th-shortest-edge-has-length-about-k)
is the size of the error, every n, and the explicit recipe.

## What implies o(n)

If a numbering misses μ of the lengths 1..n−1, then the k-th shortest length is within μ of k
(argument: [`every_tree_B` §5](proofs/every_tree_B_31dec.md)). Hence:

| source | statement | gives | read |
|---|---|---|---|
| [Letzter, Pokrovskiy, Williams, arXiv:2511.11331v2](https://arxiv.org/abs/2511.11331) | Thm 1.3: every tree with n > n₀(ε) has at least (1−ε)n distinct lengths | error ≤ εn, any degrees, large n | §1, §3 |
| [Adamaszek, Allen, Grosu, Hladký, arXiv:1608.01577](https://arxiv.org/abs/1608.01577) | Δ ≤ ηn/ln n: all lengths distinct, numbers up to (1+γ)n; delete leaves first (the reduction in LPW §1.1 and its footnote) | error o(n), Δ = o(n/log n), large n | word search of the statements and overview |
| [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207) | at least 5n/7 distinct lengths | error at most about 2n/7, every n | **not opened**: abstract as summarised by a web search |

Neither of the first two states a rate, and neither mentions the sorted-length form in the passages read. Nothing found that gives
O(log n) for bounded degree, or any power saving n^(1−c).

## Looked, nothing closer

* **Gracesize / bandsize.** [LPW](https://arxiv.org/abs/2511.11331) §1 gives the history: Erdős, Hell and Winkler introduced both and asked for lower bounds on gracesize; the best general bound before LPW was Rosa and Širáň's.
* **Relaxed graceful labellings** (lengths distinct, numbers beyond n): [Van Bussel 2002](https://doi.org/10.37236/1621) (2m − diameter), [Barrientos, Krop](https://arxiv.org/abs/1402.0196), [Okechukwu, arXiv:2611.01340](https://arxiv.org/abs/2611.01340) (graceful supertree with at most 2m − diam edges; read: introduction, §2). The last says a uniform bound (2−ε)m for all trees is not known. None has numbers 0..n−1 with repeated lengths.
* **Approximate Ringel, Kotzig.** [Montgomery, Pokrovskiy, Sudakov, arXiv:2001.02665](https://arxiv.org/abs/2001.02665) (introduction): lengths on a circle, not on the line.
* **k-equitable, range-relaxed, near-graceful, discrepancy, linear arrangement, edge-length distribution:** web searches only; no statement of this kind for all trees.

## Could not open

* Erdős, Hell, Winkler, *Bandwidth versus bandsize*, Ann. Discrete Math. 41 (1989) 117–129. The free copy's host is blocked from this session. **The one paper where an older bound for bounded-degree trees could sit;** neither LPW's account of it nor search summaries mention one.
* Rosa, Širáň 1995 (paywalled).
* Papers citing Rosa–Širáň and Van Bussel: looked for by web search only; no citation index was available.

Searches: about ten web searches, under the names in [the brief](briefs/2026-12-31_evening_small.md). This is a partial search, not a proof of priority.
