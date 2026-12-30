# Large trees and k-cordial, k-gracious, k-equitable (web search, 30 Dec 2026)

**Answer.** Not found: any theorem that for each fixed k all sufficiently large trees are k-cordial, k-gracious or k-equitable. For k-cordial, a finite check for each k is already Hovey's (1991).

## Finite check (k-cordial)
"For any k > 0, if all trees and rooted forests with k vertices are k-cordial, then all trees are k-cordial." Quoted as Hovey's theorem in [Driscoll–Krop–Nguyen](https://arxiv.org/abs/1604.02105) (six-cordial) and [Driscoll](https://arxiv.org/abs/1909.12351) (seven-cordial); read the relevant sections of both. "Rooted forest k-cordial" asks for every root labelling and every excepted edge class. It is a sufficient test, not an equivalence. Hovey's paper itself not read. No arXiv result for k ≥ 8 turned up (one search).

## Gracious
[Grannell–Griggs–Holroyd](https://doi.org/10.1016/S0012-365X(00)00318-6), AI transcription in the author's Drive (searched by keyword, not reread whole): all k = 2..5. Their method (smallest counterexample, detach pk edges) "in principle seem[s] capable of extension (though the details become progressively more laborious as k increases)". No general finite-check theorem seen. No later paper settling k ≥ 6 turned up.

## Equitable
k = 2 (Cahit), k = 3 (Speyer–Szaniszló, cited only). Nothing for fixed k ≥ 4 on all trees, large or not; search snippets only, partial classes.

## Large-tree results: all in other regimes (labels grow with n)
* [Montgomery–Pokrovskiy–Sudakov](https://arxiv.org/abs/1803.03316), Thm 1.5 (statement and proof read): "Every n-vertex tree T has an injective Γ-harmonious labelling for any Abelian group Γ of order n + o(n)." My inference: large trees are k-cordial for k ≥ (1+ε)n.
* [Müyesser–Pokrovskiy](https://arxiv.org/abs/2509.05280) (introduction and remarks read): Thm 1.5 characterises rainbow copies for large bounded-degree trees, |G| = n. Section 6: "The methods of the present paper can confirm Hovey's conjecture for k ≫ ∆ and all trees with ∆(T) ≤ ∆, although a formal proof would require a slight strengthening of Theorem 2.3 ... hence we do not provide details". **This is the nearest claim to the question: announced, not proved, bounded degree, k large.**
* [Adamaszek–Allen–Grosu–Hladký](https://arxiv.org/abs/1608.01577), Thm 4 (introduction, parts of outline and remarks read): for γ > 0, n large, Δ(T) ≤ ηn/log n, there is a graceful labelling into [⌈(1+γ)n⌉]. Method: label vertices one at a time by a randomized algorithm; track that unused vertex and edge labels stay quasirandom (differential equations method). It needs spare labels.
* [Letzter–Pokrovskiy–Williams](https://arxiv.org/abs/2511.11331), Thm 1.3 (introduction read): every large tree has at least (1−ε)n distinct edge differences under a bijective labelling.

## Groups
[Patrias–Pechenik](https://arxiv.org/abs/2006.13764) (introduction read): P4 is not Z2×Z2-cordial; conjecture all finite abelian groups weakly path-cordial. [Cichacz](https://arxiv.org/abs/2106.05685) (parts read) claims that for paths. Paths only.

## Not accessed
Semantic Scholar is blocked here, so **no systematic citing-paper search** of Hovey or of Grannell et al. was done: web search only. Hovey 1991, Speyer–Szaniszló and Cahit's originals not read.

## Unchecked thought
For fixed k and large n, a random-labelling or local-limit argument looks untried in print as far as this search saw; high-degree nodes would be the obstacle.

## Helm's own reading of Müyesser–Pokrovskiy, section 6 (30 Dec 2026)
The quoted sentence is as they print it. It is about **sums** (Hovey) and trees of bounded degree with k large against the degree. For **differences** they propose Conjecture 6.2 (every n-edge tree has a rainbow copy between two copies of Z_n, colour b - a, which would give
the Graham–Häggkvist conjecture) and say their methods should do it for bounded degree, without details. `src/gracious/STEP.md` is the other corner: k fixed, any degrees, tree large, differences with a two-colouring. The two do not contain each other.
If the bound N(k) comes out as a power of k, the gap between the corners (k a small power of the size, up to k about the size) is the question to look at next, with their absorption method as the known tool at the far end.
