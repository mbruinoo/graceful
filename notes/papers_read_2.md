<!-- Helper hand-back, saved verbatim by the coordinator. -->

Broersma–Hoede give a second move that keeps labels fixed (Lemma 4, Type 2).** Cut an edge, complement one side, reattach. Every edge length is kept. It works whenever the cut-off side's label set is closed under the complement. Their Lemma 4 Type 1 is exactly a Hrnčiar–Haviar (a)-type transfer.
2. **Anick's database is strong evidence for (ii).** He searched all trees with at most 16 edges and found no non-0-ubiquitous tree outside Van Bussel's family 𝒟′. That supports Van Bussel's Conjecture 6 up to 16 edges.
3. **Cattell's P₄ₛ₊₁ trick is a one-edge transfer.** He deletes the edge v_s v_3s and adds v_0 v_{n/2}, which has the same difference.

## A. The four papers

**Anick, "Counting graceful labelings of trees: a theoretical and empirical study", Discrete Appl. Math. 198 (2016) 65–81. Confirmed** ([doi:10.1016/j.dam.2015.05.031](https://doi.org/10.1016/j.dam.2015.05.031)).
- The method: graceful labellings of all graphs with n edges correspond to sequences a_i ∈ [0, n−i] with edges a_i ⌢ a_i+i. He enumerates these and keeps the acyclic ones, so b_n = #{α : θ(α) acyclic}.
- **Thm 4:** b_n > ⌊(n+8)/4⌋!⌊(n+6)/4⌋!⌊(n+7)/6⌋!⌊(n+5)/6⌋!⌊(n+3)/6⌋!.
- **Thm 5:** b_n/n! ≥ O(n⁶(√24)⁻ⁿ).
- **Lemma 8:** 4 divides b_n for n ≥ 3.
- **Thm 1** (Van Bussel's diameter-4 criterion, simplified): C(m−1,0,n−m−1) is 0-ubiquitous iff (i) n≡0 (mod 4), or (ii) n is odd composite, m is even, and n/s+s−2 ≥ m ≥ n/s−1, where s is the largest proper divisor, or (iii) n≡2 (mod 4) with the analogous conditions.
- **Thm 2:** if deg v* = d > n/2 and n−d+1 ≤ k ≤ d−1, then λ(v*) ≠ k.
- **Thm 3:** a unique even-degree vertex always gets an even label.

**Cattell, "Graceful labellings of paths", Discrete Math. 307 (2007) 3161–3176. Confirmed** ([doi:10.1016/j.disc.2007.03.046](https://doi.org/10.1016/j.disc.2007.03.046)).
- The method: Kotzig's π-representations, two parallel rails with edges crossing a middle rail. Kotzig's Lemma 3: two π-representations join by an edge between vertices of equal depth. Induction on path order mod 4, from base cases P₁₀–P₂₀.

**Van Bussel, "Relaxed graceful labellings of trees", Electron. J. Combin. 9 (2002) #R4. Confirmed** ([doi:10.37236/1621](https://doi.org/10.37236/1621), DOI inferred from the file id).
- **Thm 1:** "Every tree T on m edges has a range-relaxed graceful labelling f with vertex labels in the range 0,…,2m−diameter(T)." The bound is tight for paths.
- **Thm 2:** "Every tree on n vertices has a vertex-relaxed graceful labelling such that the number of distinct vertex labels is strictly greater than n/2."
- **Claim 4** (the engine): for any bipartition (A,B) and any v∈A there is a VRG labelling that is locally bipartite with B high, has f(v)=0, and is injective on B. Locally bipartite means every vertex is a local minimum or a local maximum. Proof idea:
  - If deg v ≥ 2: split T at v and add m₁ to B₂.
  - If v is a leaf: put m on its neighbour, then stack the branches with shifts +i and +Mᵢ.
- Rosa–Širáň (cited): every tree has an edge-relaxed labelling with at least 5m/7 distinct edge labels.

**Broersma & Hoede, "Another equivalent of the graceful tree conjecture", Ars Combin. 51 (1999) 183–192. Confirmed.**
- Strongly graceful: T has a perfect matching M and f(u)+f(v)=n−1 for every uv∈M.
- **Thm 3:** "Every tree is graceful" ⟺ "every tree with a perfect matching is strongly graceful." The proof doubles the labels of the contree; for the converse it halves the even labels of the spiketree.

## B. Moves (bearing on (i))

- **BH Lemma 4.** Let uv, xy ∈ M and ux ∈ E.
  - *Type 1:* delete ux, add vy. Labels are unchanged.
  - *Type 2:* delete ux, add uy (or vx), and complement the component containing x.
- **BH Lemma 5:** T is strongly graceful ⟺ the spiketree with the same contree is. Type 2 moves connect every tree with a given contree.
- **BH Lemma 6** (growth). Remove the pendant pair {u,v}. If T′ has a labelling with {λ(x),λ(y)}={0,n−3}, then T has one with {μ(u),μ(v)}={0,n−1}. The construction is μ=λ+1 with new labels at both ends of the line.
- **BH Lemma 7.** Even labels shift by +2, odd labels stay, and the new pair gets 0 and n−1. This is a non-local reshuffle, not a single insertion.
- **BH Thm 8:** every linear spiketree is strongly graceful.
- **Cor 10:** caterpillars are graceful. **Cor 11:** a tree with a perfect matching and a caterpillar contree is strongly graceful.
- **Generalised spiking:** add a K_{1,p} at every vertex and multiply the old labels by p+1.
- **Cattell (P₄ₛ₊₁):** swap v_s v_3s for v_0 v_{n/2}. The difference is equal, so the result is graceful but not α.
- **Anick on counts:**
  - b_n/b_{n−1} ≈ 0.2043+0.6348n+0.4529(−1)ⁿ/n, fitted for n>7.
  - ln(b_n/n!) ≈ 0.7171−0.4532n+0.2877 ln n+0.3216(−1)ⁿ/n², so β≈1.573–1.575. The heuristic gives β=e/2≈1.359.
  - b₁₆ = 67,540,932,632.
  - ln|Aut T| explains more than 80% of the variance of ln g(T). A five-parameter model reaches RMS 0.236 at n=16, over 48,629 trees.
  - The largest g at n=16 is 20,798,700.
  - Score S(T)=Q(T)−3.92 ln|Aut(T)|, where Q=Σᵢ C(i−1,2)dᵢ.
  - Degrees by label are close to Poisson, except for labels 0 and n.
- **Trees with few labellings** (besides the star, g=2): the families C(x,y) and C(x,0,y), plus the outliers A_k=C(n−k−1,k), B_k=C(k,n−k−2,0,k), J, K, L and M.
  - All are caterpillars except M, which has diameter 4: a leaf of K_{1,n−4} identified with the centre of P₄.
  - The ordered-labelling counts for St₂(n/2) are 2, 4, 10, 22, 50, 226, 1048, 4680.

## C. Stronger properties (bearing on (ii))

- **Cattell Thm 2 / Cor 1 (α-labellings of P_n, n = order).** Vertex v can take any label i except:
  - an end vertex of a path of length 4s, with i = s or 3s;
  - a neighbour of an end in P₆, with i = 1 or 4;
  - the centre of P₅, with i = 0 or 4;
  - an odd path with v in the smaller class, with i = (n−1)/2.
  - *Added 23 Dec 2026 (ledger rows 208, 218):* as printed this fails at two nodes. The centre of P₅ also misses i = 2 (it takes only 1 and 3). The centre of P₉ takes only 0, 2, 4, 6, 8 and is not in the printed list. Thm 3 below fails for the centre of P₅ with i = 2.
- **Cattell Thm 3 (graceful).** Any label is possible if n is even, or n≡5 or 9 (mod 12), or v is in the larger class, or i≠(n−1)/2.
- **Note added in proof** (Flandrin–Fournier–Germa 1983): "for all even n and for all odd n≥9, for all vertices v of P_n and all k, 0≤k≤n, there exists a graceful labelling ψ of P_n such that ψ(v)=k." That k≤n is printed as given; labels run to n−1.
- **Cattell Thm 5** (strong edge-magic): the analogue holds with exceptions i=s+1 or 3s+1, the P₅ centre with i=1 or 5, and odd paths with i=(n+1)/2.
- **Anick:** non-k-ubiquity is forced by a vertex of degree above n/2 (Thm 2) or by a unique even-degree vertex (Thm 3). Neither applies for k=0.
- **BH:** the property "strongly graceful with a pendant matching edge on {0, n−1}" survives adding a pendant matching edge (Lemma 6, plus Lemma 7 with conditions). BH note that attempts at induction on trees are "frustrated essentially by the fact that the vertex label 0 cannot be assumed to occur at an arbitrary vertex." They cite Chung–Hwang on 0-rotatable trees.
- **Van Bussel Claim 4:** "0 at any vertex" is fully inductive once repeated labels are allowed in A.

## D. Open problems

- **Anick:** is b_n/n! ≈ C nᵅβ⁻ⁿ with α≈0.29, β≈1.57, C≈2.05? Why the parity term? Do the Poisson laws and the S(T) score persist? He also suggests "if |Aut T| > (n!)ᵅ then T is graceful."
- **Cattell:** odd n with n≡3 (mod 4) or 1 (mod 12), v in the smaller class, i=(n−1)/2. Flandrin et al. close this.
- **Van Bussel 2002:** a range bound (2−ε)m, a VRG bound (½+ε)n (7m/5 and 5n/7?), and reductions between the relaxations. "Do all connected graphs that have a vertex-relaxed graceful labelling have a proper graceful labelling?" A yes implies the Graceful Tree Conjecture.
- **BH:** prove Conjecture 2 for spiketrees. Cahit's diameter-5 problem, since settled by Hrnčiar–Haviar 2001.

## E. Suggestions (my inference)

1. **Reflection-transfer move.** Cut an edge ux. If the component containing x has a label set symmetric about some c, reflect it (w ↦ 2c−f(w)). Reattach u to the vertex now carrying f(x). All edge lengths are kept.
   - This contains BH Type 2 (c=(n−1)/2).
   - Add it, with the Hrnčiar–Haviar transfers and the Cattell edge swap, to L/D.
   - Test (a): is every one of the 14% of labellings at 9 edges that leaf steps cannot build reachable by one move from a leaf-buildable one?
   - Test (b): does it reach S(5,20,26)?
2. **Candidate induction hypothesis, Claim 4 made graceful.** "For every v there is a graceful, locally bipartite labelling with f(v)=0."
   - First check coarse that every tree has a locally bipartite graceful labelling at all. Kill the candidate at the first counterexample.
   - Separately run BH's "strongly graceful with a prescribed pendant edge at {0,n−1}" as a tournament entry on spiketrees, since Lemma 6 already makes it survive adding a pair.
