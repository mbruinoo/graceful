<!-- Helper hand-back: reading of two author-supplied PDFs (Dumas 2026 preprint; Alfalayleh–Brankovic–Giggins–Islam survey). -->

# Papers read, batch 7

## What was found

**A. J. Dumas, "Almost all trees are graceful" (preprint, PDF dated 9 Dec 2026, 29 pp.).**

- **The claim.** For all large n, all but a proportion at most e^{-cn} of the unrooted trees on n vertices (counted up to isomorphism) are **0-rotatable**: every vertex carries 0 in some graceful labelling (Theorem 1.1, p. 1).
- **A test for single trees.** Theorem 8.1 (p. 24) gives a degree condition under which an individual large tree is 0-rotatable.
- **The engine.** Lemma 6.1 (p. 11) uses pendant paths of length two, finished last. This is our **P** move, done for many paths at once and written in final coordinates.
- **Whether it is checked.** The author states that an AI system (named in the PDF) "developed almost all of the mathematical arguments" and that the proof is formalised in Lean 4 (project `TreeClassesStructuralLean`). We have **not** checked the proof or the Lean project. Nothing in the PDF shows peer review. Cite it as a preprint claim.
- **What carries over to us.** None of it is quantitative. The constants are not explicit and are astronomically large (§7.2, p. 15: τ = (q⁵/10⁷)⁴/10⁹ with q < 1/100). Three pieces work at every size and are worth keeping:
  - the reduction in Lemma 3.1;
  - the four-longest-edges start (3.1);
  - the path-completion criterion, Lemma 6.1.
- **The key sentence.** Nothing proves it. The reduction handles exactly the vertices the key sentence excludes (see A4).

**B. Alfalayleh, Brankovic, Giggins, Islam, "Towards the Graceful Tree Conjecture: A Survey" (Univ. of Newcastle, Australia; 9 pp.).**

- **Not Van Bussel.** This is not Van Bussel's thesis.
- **Date.** None is printed. The latest reference is 2003, and the PDF was produced in 2007. I infer about 2004.
- **Content.** It is a short survey with no new theorems.
- **The parts that touch the 0-vertex question:**
  - Rosa's path facts (p. 3). Every vertex of a path can carry 0.
  - The Huang–Kotzig–Rosa amalgamation at the 0-vertices (p. 4).
- **What is absent.** There is nothing on 0-rotatable trees, Chung–Hwang, Van Bussel's D/D′ or exceptions. It cites Van Bussel only for relaxed labellings.

Conventions: Dumas labels 0..n−1 on n vertices with m = n−1 edges, which is our convention. The survey writes P_n for the path with n edges.

---

## A. Dumas, "Almost all trees are graceful"

### A1. Statements and definitions

- **0-rotatable (p. 1).** For every vertex v there is a graceful f_v with f_v(v) = 0. The paper credits the term to Chung–Hwang, *Rotatable graceful graphs*, Ars Combin. 11 (1981).
- **Theorem 1.1 (p. 1).** Let U_n be the unrooted isomorphism classes on n vertices, G_n the graceful classes and Z_n the 0-rotatable classes. There are c > 0 and n₀ such that for n ≥ n₀:
  - 1 − e^{−cn} ≤ |Z_n|/|U_n| ≤ |G_n|/|U_n| ≤ 1.
  - c and n₀ are not given.
- **B (p. 2).** B is the set of rooted classes whose root can never carry 0.
  - **Lemma 2.1 (p. 2).** e_n ≤ e•_n and a_n ≤ n·u_n.
  - **Proposition 2.3 (p. 3).** It suffices that Σ_{T∈B} z^{|T|} < ∞ for some z > r. Here r is the radius of the rooted-tree series, and 1/4 ≤ r ≤ 1/2 (Lemma 2.2).
  - Sections 2, 4 and 5 (pp. 2–10) are counting with generating functions. I skimmed them; nothing there bears on our moves.
- **Condition (∗) (p. 4).** The root o has either
  - at least two non-leaf children, or
  - one non-leaf child and at least two leaf children.

  When o is the root, its "children" are all of its neighbours.
- **The four-longest start, (3.1) (p. 4), for m ≥ 7.**
  - *Case one.* b, c are two non-leaf neighbours of o, d is a child of b and e is a child of c. Labels: o = 0, b = m, c = m−1, d = 3, e = 1.
  - *Case two.* b is a non-leaf neighbour of o, d is a child of b, and c, e are leaf neighbours of o. Labels: o = 0, b = m−1, c = m, d = 2, e = m−2.
  - Either way the edges get lengths m, m−1, m−2, m−3.
- **Lemma 3.1 (p. 4), the reduction.** If (∗) fails at o and o is not a star centre, then o has one non-leaf neighbour u and at most one leaf neighbour. Let U be the branch at u, with s = |U|.
  - If U has a graceful labelling with 0 at u, give o the label s, so the new edge has length s.
  - Complement all labels by i ↦ s−i. Now o carries 0.
  - If o has a leaf neighbour, give it s+1, so the new edge has length s+1.
  - Contrapositive: **if o cannot carry 0 in T, then u cannot carry 0 in U.** Iterated, this means every rooted exception reduces to one that satisfies (∗).
- **Proposition 3.2 (p. 5).** For every a there is a d such that for every L there is an N₀ with this property:
  - **Hypotheses.** A rooted tree T on n ≥ N₀ vertices has a root satisfying (∗), and
    - n ≤ a·h(T), where h counts the copies of the 22-vertex tree H, and
    - d·b_{L,3}(T) ≤ n.
  - **Conclusion.** T has a graceful labelling with 0 at the root.
  - **What H is.** A path v₀…v₁₂ with seven leaves and a path a–x–y attached at a = v₁₂ (Fig. 1).
  - **What b_{L,3} counts.** The vertices visited by a search from the root. The search stops at a vertex with exactly one child whose subtree has at most L vertices. It may not stop at depth less than 3.
- **Proposition 6.2 (p. 11).** This is the structural form, with k ≥ 10, s > 100, p = ⌊n/s⌋ and b = ⌊n/d⌋. It needs sets W, I and Q:
  - W: the components of T[W] have order at most L; W avoids the 3-ball of o; at most b vertices lie outside W.
  - I: p attachment vertices of pendant paths of length two, all inside W.
  - Q: b vertices of degree at least 8.
  - Spacing: the vertices of I ∪ Q are pairwise more than 12 apart and more than 12 from o, and every vertex in their 12-balls has degree at most k.
  - Conclusion: a graceful labelling with 0 at o.
- **Theorem 8.1 (p. 24), the sufficient condition for a single tree.** Write
  - A(T) for the set of attachment vertices of pendant paths a–x–y, where deg x = 2 and deg y = 1, each attachment counted once;
  - H₇(T) for the set of vertices of degree at least 8;
  - m_k(T) for the sum of the degrees of the vertices of degree greater than k.

  Fix a ≥ 1 and k ≥ 10. Then there are D and n₀ such that every tree on n ≥ n₀ vertices with

  |A(T)| ≥ n/a, |H₇(T)| ≥ n/a, m_k(T) ≤ n/D

  is 0-rotatable.
  - **Constants in the proof:** M = (k+2)¹², s = 16aM + 101, d from Proposition 6.2, L = 4d, D = 8ad(k+2)²⁴, and t = ⌊n/(2a)⌋ with t ≥ 4dM.
  - **The constants are not explicit.** d depends on ρ(q) from Lemma 7.2 (p. 15): ρ = min{τ²/4, q⁴τ¹¹/(4·10⁸), q⁵/40000, q²/100} with τ = (q⁵/10⁷)⁴/10⁹ and q = 1/s. Then (7.3) needs d ≥ K₀/θ, where K₀ = 32(k+2)⁵ and θ = (2q)^{k+1}/16.
  - **With bounded degree** (k at least the maximum degree), the third condition is vacuous.
  - **The paper's example (p. 24).** Take a path with r internal vertices. At each internal vertex hang 5 leaves and one path of length 2. The tree has 8r+2 vertices and qualifies with a = 9 and k = 10 "for all sufficiently large r".
- **Theorem 8.2 and Lemma 8.3 (pp. 25–26).**
  - Let 𝓕 be the union of two families: trees of maximum degree at most 7, and trees in which no leaf is adjacent to a vertex of degree 2.
  - **Theorem 8.2.** For a ≥ 1 and k ≥ 10, every large tree that is not 0-rotatable satisfies either
    - d(T,𝓕) < n/a (few edge replacements reach 𝓕), or
    - e_k(T) > n/L (many edge deletions are needed to bring the maximum degree down to k).
  - **Lemma 8.3.** For n ≥ 4, ½·r(T) ≤ d(T,𝓕) ≤ r(T), where r = min{|X(T)|, Σ_v max(deg v − 7, 0)} and X(T) is the set of degree-2 vertices next to a leaf.

### A2. The construction, step by step, compared with our moves

1. **Reduce (pp. 4, 25).** While the root o fails (∗), do one of two things:
   - if o is a leaf, delete it and move the root to its neighbour;
   - if o has degree 2 with a leaf neighbour, delete that leaf.

   Each step is reversed later:
   - the deleted vertex comes back with the new top label m+1, attached to the vertex carrying 0;
   - if the deleted vertex was the old root, complement all labels.

   **Our moves.** Putting label m+1 next to 0 is an **L move at the top end of the line**, which stretches nothing: a *special case* of L. The complement is our reflection. Keeping 0 fixed is possible only when the leaf hangs at the 0-vertex itself. That is exactly the case our key sentence excludes.
2. **Place the four longest edges at the root (3.1)**, then the next h₀ longest edges (§7.4, pp. 18–19).
   - They sit on stars centred at set-aside vertices of degree at least 8, using labels near both ends of the line, from a fixed 28-column table.
   - **Our moves.** This is longest-first, in the spirit of our growth placement. But it works in final coordinates with every label 0..m fixed from the start. Nothing is inserted and nothing shifts: *different*.
3. **Randomly colour the labels and the lengths (§7.2, p. 14)** in three colours with probabilities q, 2q, 1−3q.
   - Colour 0 is reserved for attachment labels.
   - Colour 1 is reserved for the pendant paths' labels and lengths.
   - Colour 2 is for everything else.
4. **Label the bounded components of the pruned forest** by a hypergraph matching of "piece labellings" (§7.4, pp. 20–21).
   - The tool is fractional matching plus rounding (Lemma 7.1, p. 13; Appendix A).
   - The two sides of each component's bipartition go to opposite ends of the line.
5. **Label the remaining vertices greedily** in order of distance from o (proof of Proposition 6.2, p. 12).
   - Each vertex has at most k labelled neighbours when its turn comes.
   - Lemma 7.4 (p. 18) provides many labels x whose distances to the neighbours' labels N are distinct and unused.
6. **Finish with the set-aside pendant paths (Lemma 6.1, p. 11; Lemma 7.2, p. 15).**
   - Let A be the attachment labels, P the 2p unused labels and D the 2p unused lengths.
   - Find a perfect matching of rows (a; x, y; |a−x|, |x−y|). That gives the labelling.
   - Absorbers make this work after any greedy choice. A reserve is set aside before rounding (pp. 16–17).
   - The small cases that the rounding leaves uncovered are covered by a "switch": rows (a; x, y) and (c; y, x) with a + c = x + y realise the same two lengths. In our picture this is a reflection of a two-bracket pair about the midpoint (a+c)/2.

**Step 6 and our rule.** Delete the 2p path vertices and compress the labels, and you get our old labelling. Our stretched lengths are then exactly Dumas's lengths on C. A valid partial labelling of C is our condition that the stretched lengths are distinct. A partition into paths is our condition that the new edges take the missing lengths.

So Lemma 6.1 is **the same** as our rule for the P move, read in final coordinates and applied to p pendant paths simultaneously. The paper never phrases it as insertion.

Examples in the paper:
- P₅ labelled 0, 4, 1 is finished by the row (1; 3, 2; 2, 1) to give 0, 4, 1, 3, 2 (p. 11).
- P₆ with centre labels 0 and 4 is finished two ways (p. 13).

### A3. Small trees and the 0-vertex question

- **Valid at every size:**
  - Lemma 3.1 (the reduction);
  - (3.1), for m ≥ 7, that is n ≥ 8;
  - Lemma 6.1;
  - Lemma 8.3, for n ≥ 4.
- **Asymptotic only.** Everything else is. No hypothesis of Propositions 3.2/6.2 or Theorem 8.1 is shown to hold at any concrete n.
  - p = ⌊n/s⌋ ≥ 1 already needs n > 100 (s > 100).
  - The actual n₀ comes from ρ and is far beyond any computation. This is my inference from the formulas; the paper gives no number.
- **References.** Chung–Hwang is cited, for the term "0-rotatable". There is no mention of Van Bussel, the families D/D′, "0-ubiquitous" or "0-centred". No tree that fails to be 0-rotatable is exhibited. Theorem 8.2 only describes the shape a large exception must have.
- **Consistency check (my inference).** Van Bussel's D′ fits this shape:
  - it has at most one pendant 2-path attachment, so |A(T)| ≤ 1 and Theorem 8.1 does not apply;
  - it has at most one vertex in X(T), so d(T,𝓕) ≤ 1 by Lemma 8.3.

### A4. Lemmas that might bear on our key sentence

> Key sentence: for v not a leaf and with no leaf neighbour, some leaf elsewhere can be added last by an L move while 0 stays on v.

- **Lemma 3.1 handles the other side.** (∗) fails only at leaves, star centres, and degree-2 vertices with a leaf neighbour. A vertex v in our key sentence has at least two neighbours, none of them leaves, so it **always satisfies (∗)**.
  - The lemma confirms that the excluded vertices reduce: a leaf or a degree-2-with-leaf vertex can carry 0 if its non-leaf neighbour u can carry 0 in the branch at u. This is useful for organising the Observation.
  - It says nothing about our case. Its only "add a leaf while keeping 0" step puts the leaf at the 0-vertex.
- **The leaf version of Lemma 6.1 (my inference; not in the paper).** Rows would be (a; x; |a−x|). In this 3-partite hypergraph two coordinates fix the third, so there are far fewer rows than in the path version.
  - That is plausibly why Dumas finishes with 2-paths rather than leaves. A P move has two free choices; an L move has one.
  - Honest view: this **does not transfer** to an L-last statement. It does suggest that a "P last" version of the key sentence (some pendant 2-path elsewhere can be added last with 0 kept on v) is the natural relative of Dumas's method. It might be easier to test.
- **The switch a + c = x + y (p. 17).** This gives a concrete local move: two rows with swapped new labels realise the same lengths at different attachment labels. If an L move fails at one attachment, the reflected pair could serve as a repair step. This is a *special case* of a reflection inside our rule, and it may be worth adding to the bench.
- **Lemma 7.4 (p. 18), stated exactly.** With probability → 1, every set N of at most k labels has |C(N)| > ⌊θn⌋ ≥ K₀b. Here C(N) is the set of labels x in P∗ whose distances to every i ∈ N lie in D∗ and are pairwise distinct.
  - This is random and asymptotic, with labels taken from a random colour class. It does not transfer to small trees.

### A5. Open problems

- There is no section of open problems or conjectures.
- **Implicit questions:**
  - The last paragraph (p. 27) notes that an edge replacement does not preserve gracefulness. "Even if a graceful labelling of a nearby member of 𝓕 is given, a further argument is needed."
  - The abstract and Theorem 8.2 leave open the trees near 𝓕, and those of unbounded degree with e_k large.

---

## B. Alfalayleh, Brankovic, Giggins, Islam, "Towards the Graceful Tree Conjecture: A Survey"

**Identification.** The four authors are at the University of Newcastle, Australia. No date or venue is printed. The latest reference is 2003 (Gallian DS6, Oct 2003), and the text calls the conjecture "35 years old". I infer about 2004. It is **not** Van Bussel's thesis.

I read all 9 pages.

### B1. Statements reported (all credited to others; no proofs)

- **Rosa 1967/1977, paths (p. 3).** For a path P_n with n edges and any vertex v:
  - there is a graceful labelling with v = 0;
  - there is an α-labelling with v = 0 iff v is not the central vertex of P₄ (the path with 4 edges).
- **Huang–Kotzig–Rosa 1982 (p. 4).** Let T₁ have an α-labelling with 0 at u, and T₂ a graceful labelling with 0 at v. Then the tree obtained by identifying u and v is graceful.
  - The survey does not say where 0 ends up. Our README already credits this amalgamation (§7).
- **Rosa (p. 3).** Trees in ζ(2,4) have no α-labelling: diameter 4, base of base a single vertex, base not a path.
- **Theorem 1 (Kotzig 1973, p. 4).** Replace an edge e by a k-path to get T_e(k). Only finitely many T_e(k) lack an α-labelling.
- **Aldred–McKay (p. 4).** All trees on at most 27 vertices are graceful.
- **Lists of graceful classes (p. 4–5).** Caterpillars; firecrackers; at most four leaves; diameter at most 5; olive trees; symmetrical trees; subdivisions (Burzio–Ferrarese); Hegde–Shetty.
- **Conjecture 1 (Broersma–Hoede, p. 6).** Every tree with a perfect matching is strongly graceful, meaning a_u + a_v = |V|−1 on each matching edge. The survey states this is equivalent to the Graceful Tree Conjecture.
- **Relaxed labellings (pp. 6–7).**
  - Rosa–Širáň: 5m/7 ≤ α(m) ≤ (5m+4)/6.
  - Bonnington–Širáň and Brankovic–Rosa–Širáň: α₃(m) ≥ ⌊6m/7⌋ − 1 for maximum degree 3.
  - Van Bussel (EJC 9 (2002) R4): a vertex-relaxed labelling with more than m/2 distinct labels, and a range-relaxed labelling in 0..2n − diameter.

### B2. Construction

None is given. The paper is a survey.

### B3. The 0-vertex question

- Only Rosa's path result and the Huang–Kotzig–Rosa amalgamation touch it.
- There is no mention of 0-rotatable trees, Chung–Hwang, D/D′ or exceptions.

### B4. Use for the key sentence

- Nothing directly.
- The Huang–Kotzig–Rosa amalgamation is the only gluing-at-0 tool. Our notebook already has it.

### B5. Open problems (§5, p. 7), in the authors' order of increasing difficulty

1. paths of arbitrary lengths joined at a vertex (spiders);
2. all trees with 5 leaves;
3. all lobsters;
4. trees of diameter 6;
5. all trees of maximum degree 3.

---

## Where I inferred or skimmed

- In A, I skimmed:
  - the generating-function counting in §§2, 4 and 5;
  - the rounding appendix;
  - the details of the absorber construction in §7.2.
- Mine, not the paper's:
  - the year of B;
  - the D′ consistency check;
  - the comparison of a leaf-version and a path-version of Lemma 6.1;
  - the size of n₀.
