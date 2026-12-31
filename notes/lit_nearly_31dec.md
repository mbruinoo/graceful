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

## The fuller pass (31 Dec 2026, later)

[Brief](briefs/2026-12-31_nearly_literature.md). Read only; no outside code run. **Still not found:** a sorted-length statement with a rate, or any rate for distinct
lengths on all trees. "read" means the statement was read in the source's own text, not its proof.

**Nearest to each theorem, in one sentence:** for every error bound of [README §47](../README.md#47-nearly-graceful-on-the-line-the-k-th-shortest-edge-has-length-about-k) and for the all-but-n^(9/10) theorem of
[§48](../README.md#48-all-lengths-different-with-few-spare-numbers) it is Letzter–Pokrovskiy–Williams Theorem 1.3 ((1−ε)n distinct lengths, large n, no rate), for n + C·n^(1−c) numbers all distinct it is their Lemma 1.4 and "natural next step"
together with Adamaszek and others' Theorem 4 (bounded degree), and for large n the claimed exact theorems of Gnang and Younso, if right, contain the statements about distinct lengths and about error.

| source | what it states | read | how near |
|---|---|---|---|
| [Letzter, Pokrovskiy, Williams, 2511.11331v2](https://arxiv.org/abs/2511.11331) (31 Jul 2026) | Thm 1.3: for every ε>0 and n > n₀(ε), gs(T) ≥ (1−ε)n. Lemma 1.4: numbers up to (1+ε)n, at least (1−ε)n distinct lengths. §1.1: all distinct with (1+o(1))n numbers is "a natural next step" | **read** (§1, §1.1) | nearest in print |
| [Adamaszek, Allen, Grosu, Hladký, 1608.01577](https://arxiv.org/abs/1608.01577) | Thm 4: for Δ ≤ ηn/log n and large n, all lengths distinct with ⌈(1+γ)n⌉ numbers | **read** (statement) | near, under a degree bound |
| [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207) | smallest α-size of trees with n edges lies between 5(n+1)/7 and (5n+9)/6 | **abstract**, as summarised by a web search | error about 2n/7, every n |
| [Gnang, 2202.03178v4](https://arxiv.org/abs/2202.03178) | Thm 1.1: every tree on n ≥ n₀ nodes is graceful, n₀ not evaluated; no approximate version stated (word search, abstract, §1) | **read** (claim); proof not checked | contains ours for large n, if right |
| [Younso, Hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4) | same claim; its page says AI-written, not understood by a person, full theorem not formally verified. A **v5** of 30 Dec is listed (not opened). No approximate version on the page | **abstract** | the same |
| J. Dumas, *Almost all trees are graceful*, aiXiv 2612.03218 | title only, seen in Younso's reference list; "almost all" reads as a statement about random trees | **unread** (host blocked) | unknown |
| [Li, 2610.34877](https://arxiv.org/abs/2610.34877) | counts graceful labellings of all trees together; repairs a random "rainbow map" by changing O(c log N) edges | **abstract and §1** | no statement about a given tree |
| Erdős, Hell, Winkler 1989 (bandsize) | the fewest distinct lengths; introduced with gracesize | **unread** (host blocked again) | probably not near; as quoted in 2511.11331 |
| Steinitz 1913, J. reine angew. Math. 143, 128–176 ([record](https://eudml.org/doc/149403)) | zero-sum vectors in ℝ^d of bounded norm can be ordered with all partial sums bounded by a constant of d | **unread** (statement as usually quoted) | ingredient |
| Grinberg, Sevastyanov 1980, Funct. Anal. Appl. 14, 125–126 ([doi](https://doi.org/10.1007/BF01086559)) | that constant is at most d, for any norm | **unread**; quoted as Theorem 4 of [2505.09465](https://arxiv.org/abs/2505.09465), with Sevastyanov 1978 | our Lemma 3 is this case |
| Bárány, Grinberg 1981, Linear Algebra Appl. 41, 1–9 ([doi](https://doi.org/10.1016/0024-3795(81)90085-9)) | for vectors in the unit ball of a d-dimensional norm there are signs with every partial sum of norm ≤ 2d−1; with no order condition, a full signed sum of norm ≤ d | **unread**; both quoted in [1303.2877](https://arxiv.org/abs/1303.2877) (a paper with Grinberg as an author) | our Lemma 4 (with 2d) |
| Beck, Fiala 1981, Discrete Appl. Math. 3, 1–8 ([doi](https://doi.org/10.1016/0166-218X(81)90022-6)) | if every element is in at most t sets, discrepancy ≤ 2t−1 | **unread** (search summary) | ingredient; we use the method |
| Tijdeman 1980, Discrete Math. 32, 323–330 ([doi](https://doi.org/10.1016/0012-365X(80)90269-1)) | chairman assignment: an on-line sequence with discrepancy ≤ 1 − 1/(2d−2) for d letters | **unread**; quoted in [2405.08532](https://arxiv.org/abs/2405.08532) | sharper than the "< 1" we prove |
| Karp, Leighton, Rivest, Thompson, U. and V. Vazirani 1987, Algorithmica 2, 113–129 ([doi](https://doi.org/10.1007/BF01840353)) | real x has an integral rounding, each entry moved by less than 1, with every row of Ax off by less than Δ, the largest one-signed column sum | **unread** (search summary of the abstract) | ingredient; matches the lemma in `even_branches_B` |

**Searched:** web searches under the brief's names (sorted edge lengths, linear arrangements with prescribed or uniform lengths, bandsize, gracesize, range-relaxed, k-equitable, antibandwidth, approximate Ringel–Kotzig with error terms, citations of the two papers above).
No citation index was available, so "citations from 2025–2026" is by web search only: none found with a rate.
**Blocked hosts** (not retried): static.renyi.hu, users.renyi.hu, experts.mcmaster.ca, people.csail.mit.edu, en.wikipedia.org, www.cs.auckland.ac.nz, aixiv.online.

## Gracesize: is n − o(n) known for all trees? (31 Dec 2026)

**Yes, for large n, without a rate.** [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331), Theorem 1.3: for every ε > 0 there is n₀ with gs(T) ≥ (1−ε)n for every tree on n > n₀ nodes, any degrees.
Preprint (v1 14 Nov 2025, v2 31 Jul 2026); the arXiv listing shows no journal. Abstract and §1 read, proof not checked.

| since 1995 | distinct lengths | which trees | read |
|---|---|---|---|
| [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207) | at least 5n/7 (as LPW quote it: 5(n−1)/7) | all, every n | abstract summary; quoted in LPW |
| [Van Bussel 2002](https://doi.org/10.37236/1621) | all distinct, but numbers up to 2m − diameter: no gracesize bound stated in the part read | all | introduction, Thm 1 |
| Bonnington, Širáň 1999 | α-size ≥ 5(m+1)/6 | at most 3 edges at a node | quoted in [1402.0196](https://arxiv.org/abs/1402.0196) |
| Brankovic, Rosa, Širáň 2005, JCMCC 55, 159–169 | α-size ≥ 6(m+1)/7 − 1 (a search summary has ⌊6m/7⌋ − 1) | at most 3 edges at a node | unread; quoted in 1402.0196 |
| [Barrientos, Krop](https://arxiv.org/abs/1402.0196) | improvements on 5/7 for some lobsters | lobsters | passages |
| [Adamaszek and others](https://arxiv.org/abs/1608.01577) with a leaf deletion (LPW §1) | (1−o(1))n | Δ = o(n/log n), large n | statement |

So for all trees LPW's introduction goes from Rosa–Širáň straight to their theorem, and the web searches for papers citing Rosa–Širáň found no other all-trees bound (no citation index was available).
For every n (not only large n), 5/7 is still the best all-trees bound seen.

**Brankovic–Rosa–Širáň 2005, one more look.** The constant is not settled from what could be reached. [1402.0196](https://arxiv.org/abs/1402.0196) has 6(m+1)/7 − 1; a web search's summary of the authors' repository record
([oro.open.ac.uk/8077](https://oro.open.ac.uk/8077), no file offered there; host blocked here) has ⌊7n/8⌋ − 1 for α(T), at most 3 edges at a node. Check the paper before quoting either. It does not touch the all-trees question.

**Citations of Rosa–Širáň 1995 seen** (web search, not an index): [Van Bussel 2002](https://doi.org/10.37236/1621), Bonnington–Širáň 1999, Brankovic–Rosa–Širáň 2005, [Barrientos–Krop](https://arxiv.org/abs/1402.0196),
[Letzter–Pokrovskiy–Williams](https://arxiv.org/abs/2511.11331), [Gallian's survey](https://www.combinatorics.org/files/Surveys/ds6/ds6v26-2023.pdf). None seen improves 5/7 for all trees at every n.
