<!-- Helper hand-back, saved verbatim by the coordinator. -->

LITERATURE CHECK 4 (7 Dec 2026): stacking, band product, leaf removal, jumps, branchy blocks, attributions

No files were changed and nothing was committed. Downloads and extracted text are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/lit4/.

## Main finding: one paper the notebook does not cite

**J. R. Bell and D. F. Cummins, "Graceful pairings", Australas. J. Combin. 75(3) (2019) 343–356.** It is open access at https://ajc-new.maths.uq.edu.au/pdf/75/ajc_v75_p343.pdf. I read it in full. Gallian DS6 (29th ed.) cites it as [615] in its section on gracious labellings, not in §2.1 on trees, which is probably why earlier searches missed it. The notebook cites it nowhere (grep of README, INTUITION and every explore report).

- **Lemma 2.2 is our δ.** Their "graceful pairing of order k" is f(i) = −(k+i) for i ≤ 0 and f(i) = 1+k−i for i > 0. Its companion is g(i) = i − f(i) = 2i+k or 2i−k−1. These are exactly the δ and τ of Theorem 13 (README §15).
  - A graceful pairing in general is a bijection f of [−k, k] for which x − f(x) is also a bijection. That is an additive permutation of the kind used in Theorem 13A and Theorem PW. They do not consider f(0) = 0.
- **Theorem 3.1 contains the stacking idea.** Let G be any gracefully labelled graph with k edges. Take a "0-compatible collection" of 2k+1 gracefully labelled bipartite graphs, each with n edges. Identify all of them at their 0-vertices. The result is graceful.
  - Any 2k+1 copies of one labelled graph form a 0-compatible collection.
  - In the proof, the relabelled copies H′ have vertex labels {0} ∪ [k+1, k+mn] and edge labels exactly [k+1, k+mn], where m = 2k+1. That is precisely a top block (branchy block) at offset k. It is glued onto an arbitrary graceful G at its 0-vertex, which is Lemma G.
- **Corollary 4.3** glues 2k+1 copies of a path onto a spider with k edges and centre 0. That is our "Stacking" consequence at the level of gracefulness.
- **What they do not have:**
  - the decreasing (growth/deal) property;
  - any count other than exactly 2k+1;
  - leaves as filler;
  - mixed lengths, since all graphs in a collection must have the same number of edges.
- They also cite **Koh–Tan–Rogers, "Two theorems on graceful trees", Discrete Math. 25 (1979) 141–148, Theorem 2.** It glues copies of (G, θ) at their 0-vertices under an extra condition on θ. I did not read it. Also unread: J. R. Bell, "Products of graceful bipartite graphs", Aequationes Math. 93 (2019) 1245–1260 (Gallian [614]).

What this means for the notebook:
- The top-block gluing framework is in print twice: Superdock 2013 (Def. 5.3, offset 0, already cited) and Bell–Cummins 2019 (offset k).
- Theorem 13, read only as a gracefulness statement, is the case of Bell–Cummins Theorem 3.1 with identical copies, and it uses the same pairing. The growth placement it produces is a different labelling (ours iterates δ with depth; theirs uses i or f(i) by bipartition class). What is ours is that it is a growth placement.
- Every case of our results with exactly 2m+1 equal arms and no leaves is a special case of their Theorem 3.1, as a graceful statement:
  - the k = 2m+1 case of Corollary 15.5 (legs of length 2 or 3);
  - the b = 2m+1, a = 0 cases of Theorem F, BP3 and BP4;
  - Theorem S at k = 2m+1;
  - 2m+1 forks.
- Recommendation: cite Bell–Cummins at Theorem 13, Theorem 13A, Lemma G, Corollary 15.5 and the branchy blocks, and reword "not found" there.

## Verdicts

**1. Stacking, top blocks, Lemma G, Theorem F.**
- Lemma G (gluing a block at the 0-vertex): **KNOWN** as a technique. Sources: Superdock 2013 (arXiv:1403.1564, Def. 5.3 and Lemma 5.4, offset 0), and Bell–Cummins 2019 (Thm 3.1 proof, offset k, read in full). Ours is the same object, named and stated for any arm shape.
- Theorem F, the exact threshold 2a+b ≥ 2m+1 (b odd) or ≥ 2m+2 (b even) for leaves plus legs of length 2: **NOT FOUND**. The case b = 2m+1, a = 0 is **KNOWN** (Bell–Cummins Thm 3.1), and m = 0 is Shan–Zhong 2026 (already cited).
- Theorem 13A (split fattening): **CLOSE**. Bell–Cummins also allow different graphs in one collection, but they need the same edge count and the same bipartition/orientation data. Ours splits the window into symmetric self-similar blocks instead.
- The other comparison points are different operations:
  - Stanton–Zarnke and Koh–Rogers–Tan Δ and Δ+1 constructions (read via Superdock Thms 2.17–2.19): a copy of T at every vertex of S, or hung by edges from a vertex u. These are multiples-of-n_T windows.
  - Huang–Kotzig–Rosa 1982 identification: needs an α-labelling.
  - Generalized spiders: see 15.5 in the README.

**2. Band product (Theorem BP), BP3, BP4: CLOSE.**
- Bell–Cummins Lemma 2.3 widens each label x into the band (2k+1)x + [−k, k] with a pairing shuffle. That is BP with spacing exactly b, i.e. fattening.
- BP's skeleton with spacing at least b, the leaf filler, and the iff for BP3 (a + b ≥ 2m+1) were **NOT FOUND**.
- The case b = 2m+1, a = 0 of BP3 and BP4 is in Bell–Cummins Thm 3.1.

**3. Leaf removal (Lemma LR), diamond lemma, unique core: NOT FOUND.**
- Only the two end cases are in print: a leaf at the vertex labelled 0 taking the top label, and the shift-by-one "extreme sprout". These are folklore, in Edwards–Howard 2006 and Jampachon et al. 2014 Lemma 2.2, both read in an earlier check.
- Dagal–Hugo 2021 (arXiv:2105.01514) inserts a length-1 diagonal, which is a different operation (earlier check).
- Nothing found on a confluence or core property.

**4. Jumps (equal-length edge exchange) and the leaf swing.**
- Leaf swing: **KNOWN**. It is the single-leaf case of Hrnčiar–Haviar 2001 (Discrete Math. 233, 133–150), Lemma on transfers, as restated in Superdock arXiv:1403.1564, Lemma 2.44 (read): "if 2f(u1) = f(u) + f(v) then f is a graceful labeling of T′". Our w = 2l − u is the same condition.
  - Their pair transfer f(u1) + f(u2) = f(u) + f(v) is two simultaneous equal-length exchanges.
  - Their branch version is Lemma 2.46.
  - A blog post (prideout.net, "Graceful graph moves") calls it the "leaf midpoint transfer".
  - What is ours: the remark that these are the only jumps of a leaf bracket.
- Rainbow / transversal viewpoint: **CLOSE**. Letzter–Pokrovskiy–Williams (arXiv:2511.11331, gracesize, rainbow trees in the distance-coloured complete graph) and S. Li (arXiv:2610.34877, Oct 2026, abstract read) treat graceful labellings as spanning trees of K_{N+1} with distinct lengths. Li uses a "swap injection" and removes cycles by changing O(c log N) edges, but only as a counting tool.
- Not found:
  - the graphic-matroid / length-partition-matroid common-base phrasing;
  - a graph or Markov chain of single equal-length exchanges;
  - Conjecture J;
  - same-tree connectivity.
  - Fang 2010 and the Aldred–McKay local search are search algorithms only.

**5. Branchy blocks.**
- The fork translation (Theorem L, a triple {x, y, x+y} read as a fork): **CLOSE**.
  - Morgan 2000, "Gracefully labeled trees from Skolem sequences", Congr. Numer. 142, 41–48; Morgan–Rees 2003, J. Combin. Math. Combin. Comput. 44, 47–63; Morgan MSc thesis, Memorial Univ. 2001 (Gallian [2550], [2551]).
  - These turn Skolem and hooked Skolem sequences into graceful trees on 2n or 2n+1 vertices (2-distant trees with perfect matchings). That is pairs as edges, not triples as forks, and not at a 0-vertex of an arbitrary tree.
  - The thesis PDF returned 403, and the papers are not online, so this is from abstracts and snippets.
- Theorem S: **NOT FOUND**, except its k = 2m+1 case, which is a special case of Bell–Cummins Thm 3.1 (a star K_{1,c+1} labelled with 0 at a leaf).
- Theorem Q (charge identity), Q1, B1, C1, Corollary F2 with its gap: **NOT FOUND**.
- Langford existence, verified from Huggan–Huntemann–Stevens arXiv:2510.24935, Thm 2.5 with its bibliography (read):
  - Skolem: order t exists iff t ≡ 0, 1 (mod 4). Th. Skolem, "On certain distributions of integers in pairs with given differences", Math. Scand. 5 (1957) 57–68.
  - Hooked Skolem: iff t ≡ 2, 3 (mod 4). E. S. O'Keefe, "Verification of a conjecture of Th. Skolem", Math. Scand. 9 (1961) 80–82.
  - Langford, order t and defect d: iff t ≥ 2d−1, with t ≡ 0, 1 (mod 4) for odd d and t ≡ 0, 3 (mod 4) for even d.
  - Hooked Langford: iff t(t−2d+1) ≥ −2, with t ≡ 2, 3 (mod 4) for odd d and t ≡ 1, 2 (mod 4) for even d.
  - Both Langford statements are J. E. Simpson, "Langford sequences: perfect and hooked", Discrete Math. 44 (1983) 97–104, doi:10.1016/0012-365X(83)90008-0.
  - The notebook's statement in branchy/REPORT.md is **correct** as written. One survey snippet also credits Bermond–Brouwer–Germa (1978) for part of the perfect case (not checked).

**6. Attributions.** Checked against Gallian DS6, 29th ed., 6 Nov 2026, §2.1 and its bibliography (local copy downloaded earlier in this session).
- Caterpillars: Rosa 1967, "On certain valuations of the vertices of a graph", Theory of Graphs (Rome 1966), 349–355. **Confirmed.**
- Diameter ≤ 5: Hrnčiar–Haviar, "All trees of diameter five are graceful", Discrete Math. 233 (2001) 133–150. **Confirmed.** Gallian credits diameter 4 to S. L. Zhao, "All trees of diameter four are graceful", Ann. New York Acad. Sci. 576 (1989) 700–706.
- Symmetrical trees: Bermond–Sotteau, "Graph decompositions and G-designs", Proc. 5th British Combin. Conf. 1975, Congr. Numer. 15 (1976) 53–72. **Confirmed.** Gallian also cites Poljak–Šura 1982 and Sandy et al. 2018. Stanton–Zarnke 1973 (root labelled 0, via Superdock Thm 2.22) is earlier.
- Spiders with 3 or 4 legs: **Confirmed** as "trees with at most 4 end-vertices". Huang–Kotzig–Rosa, "Further results on tree labellings", Util. Math. 21c (1982) 31–48; Gallian adds Zhao and Jin–Meng–Wang 1993.
- Olive trees: Pastel–Raynaud, "Numérotation gracieuse des oliviers", Colloq. Grenoble (1978) 218–223. **Confirmed.** Also Abhyankar–Bhat-Nayak 2000.
- Firecrackers: **Confirmed**, with the title made explicit: W. C. Chen, H. I. Lü, Y. N. Yeh, "Operations of interlaced trees and graceful trees", Southeast Asian Bull. Math. 21 (1997) 337–348.
- Banana trees: Sethuraman–Jesintha, "All banana trees are graceful", Adv. Appl. Discrete Math. 4 (2009) 53–64. **Confirmed.**
- At most 35 vertices: W. Fang, "A computational approach to the graceful tree conjecture", arXiv:1003.3045 (2010). **Confirmed.** It is an arXiv preprint in Gallian, with no journal given. Gallian also says Eshghi–Azimi "verify that all trees with 30, 35, or 40 vertices are graceful"; that is not read and probably not exhaustive.
- Lobsters open: **Confirmed.** Bermond 1979, "Graceful graphs, radio antennae and French windmills", Pitman, 18–37. Gallian still marks it "G?".
- Known lobster subclasses, per Gallian:
  - Morgan, "All lobsters with perfect matchings are graceful", Electron. Notes Discrete Math. 11 (2002);
  - Krop, almost perfect matching, Bull. ICA 74 (2015);
  - Superdock 2013;
  - Broersma–Hoede 1999 (contracting a perfect matching gives a caterpillar);
  - Mishra–Panigrahi, Comput. Math. Appl. 50 (2005) 367–380; Comput. Math. Appl. 56 (2008) 1382–1394; Math. Bohem. 135 (2010) 257–278;
  - Panigrahi–Mishra, Ars Combin. 87 (2008);
  - Mishra–Panda and coauthors (several, 2014 on);
  - Wang–Jin–Lu–Zhang, "The gracefulness of a class of lobster trees", Math. Comput. Modelling 20 (1994) 105–110;
  - Ng 1986; Ghosh, Ars Combin. 136 (2018); Sethuraman–Jesintha, JCMCC 67 (2008); Morgan–Rees 2003.

## Searches run
- Gallian DS6 local text, grepped for: caterpillar, diameter five / at most 5, olive, firecracker, 35 vertices, Fang, lobster, Langford, hooked, transfer, rainbow, Markov / switch, Bell / Cummins, and the bibliography entries listed above.
- Superdock arXiv:1403.1564, extracted and read: Lemmas 2.44 and 2.46, Defs 2.16–2.18, Thms 2.33–2.35, §5.1–5.2.
- Web searches:
  - Morgan Rees Skolem hooked-Skolem graceful trees
  - Simpson 1983 Langford perfect hooked existence
  - graph of graceful labelings edge exchange rainbow spanning tree
  - Markov chain on graceful labelings local moves
  - Hrnčiar Haviar transfer of leaves
  - graceful tree attach paths of length two at vertex labeled zero
  - spider legs of length three plus pendant vertices at centre 0
  - deleting a leaf from a gracefully labelled tree
  - graceful matroid intersection common base
  - graceful labelings reconfiguration
  - Langford / Skolem triples forks graceful
  - "Gracefully labeled trees from Skolem sequences"
  - O'Keefe 1961
  - stars attached at the vertex labelled 0 / Koh–Rogers–Tan attachment
  - Koh–Tan–Rogers "Two theorems on graceful trees"
  - stars at 0 with a parity condition
  - Bell "Products of graceful bipartite graphs"
- Pages opened: arXiv 2610.34877 (abstract), arXiv math/0503484 (abstract), prideout.net graceful-moves, the MaRDI page for Simpson 1983, arXiv 2510.24935 (full), AJC 75 p343 (full).
- Could not open: Morgan thesis (403), zbMATH (403), Koh–Tan–Rogers 1979, Bell 2019 (Aequationes).
