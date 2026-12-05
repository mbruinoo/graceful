<!-- Helper hand-back, saved verbatim by the coordinator. -->

LITERATURE CHECK FOR S(K,A,M) AND THE BUILD GAME (5 Dec 2026). No git commit was made and no repository file was changed.

HEADLINE
(a) That every S(K,A,M) is graceful is Classical, from at least four independent sources. Labellings with the centre at 0 are also in print for every K, A and M.
(b) I found no paper that gives, for any of these families, a graceful labelling with Horton's edge-search property (equivalently, growth or longest-first). I re-implemented two published constructions and tested them. Neither has the property except in trivial caterpillar cases.
(c) G(n) is not in OEIS. One new numerical identification: the total number of reachable positions in the game equals OEIS A036256(n-2) = sum_{i=0}^{n-2} C(i, floor(i/2)). This holds exactly for every n = 3..28 in the game report's table.
(d) Correction to the brief: S(K,2,M) with K >= 3 is NOT a lobster. Removing its leaves leaves a spider with K legs of length 2, which is not a caterpillar. So results on "graceful lobsters" do not apply. The correct names are "banana tree" (A=2), "generalized/extended banana tree" (A>=3), "symmetrical tree" and Rosa's class F.

Sources: OPENED means I read the full text or the relevant part. SECONDARY means the claim rests on the named restating source. Downloads are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/dl, dl2 and dl3, outside the repo.

== Q1. What is proved for S(K,A,M) ==
Identification: S(K,A,M) is
- the rooted symmetrical tree with daughter sequence (K,1,...,1,M);
- for A=2, the banana tree with K equal stars K_{1,M+1};
- for A>=3, the generalized banana tree of Hrnciar-Monoszova with h = A-1 and all m_i = M+1;
- a member of Rosa's class F: every branch at the centre is a caterpillar with the centre at maximum eccentricity, and all branches are isomorphic.
For M=1 it is the equal-leg spider with legs of A+1 edges.

Graceful (Classical):
1. Rosa, "On certain valuations of the vertices of a graph", 1967: class F is graceful.
   - SECONDARY: Superdock, The Graceful Tree Conjecture: a class of graceful diameter-6 trees, Princeton senior thesis 2013, arXiv:1403.1564, Def. 2.37 and Thm 2.38 (OPENED). His proof is a Delta+1 construction (copies of a caterpillar on a star), then complementing to put v at 0, then Cor. 2.35. When all branches are isomorphic this gives centre label 0.
2. Symmetrical trees:
   - Bermond & Sotteau, "Graph decompositions and G-designs", Proc. 5th British Combin. Conf. 1975, Congr. Numer. 15 (1976) 53-72, zbMATH 0331.05021. The HAL pdf https://inria.hal.science/hal-02361407/document opened, but it is a scan with no text layer and I could not OCR it, so the passage was NOT read.
   - Stanton & Zarnke, "Labeling of balanced trees", Proc. 4th SE Conf. 1973, 479-495 (not online). Superdock Thm 2.22 (OPENED) quotes it as "Let T be a symmetrical tree with root v. Then T has a graceful labeling f with f(v) = 0", proved by repeated Delta+1 with a star.
   - Poljak & Sura, "An algorithm for graceful labelling of a class of symmetrical trees", Ars Combin. 14 (1982) 57-66, zbMATH 0504.05029 (not opened). Superdock Thm 2.26: "All equidescendant, c-symmetrical trees are graceful."
   - Sandy, Rizal, Manurung, Sugeng, "Alternative construction of graceful symmetric trees", J. Phys. Conf. Ser. 1008 (2018) 012031. The IOP pdf was blocked.
   - Rofa, arXiv:2109.09511 (2021), algebraic labelling with root 0. Its Theorem 1 is restated and OPENED in Rofa, "0-rotatability of classes of rooted symmetric trees", arXiv:2312.16235.
3. Banana trees, with A=2 and unequal stars allowed:
   - Sethuraman & Jesintha, "All banana trees are graceful", Adv. Appl. Discrete Math. 4(1) (2009) 53-64, zbMATH 1175.05035. Only the zbMATH summary was read; the publisher page returned 403.
   - Sethuraman & Jesintha, "All extended banana trees are graceful", Proc. Internat. Conf. Math. Comput. Sci. 1 (2009) 4-8. This covers A>=3.
   - Jesintha & Sethuraman, "All arbitrarily fixed generalized banana trees are graceful", Math. Comput. Sci. 5(1) (2011) 51-62, doi:10.1007/s11786-011-0083-4 (not opened).
   - Earlier special classes: Bhat-Nayak & Deshmukh, "New families of graceful banana trees", Proc. Indian Acad. Sci. Math. Sci. 106 (1996) 201-216 (zbMATH 0862.05091; the ias.ac.in pdf returned 403); Murugan & Arumugam, "Are banana trees graceful?", Math. Educ. 35 (2001) 18-20; Vilfred, Internat. J. Management and Systems 15 (1999).
   - Equal-star banana trees B(k,...,k): Cavalier, MS thesis "Graceful Labelings", Univ. South Carolina 2009, Thm 4.15, https://people.math.sc.edu/czabarka/Theses/Graceful.pdf (OPENED).
4. Generalized banana trees (any fixed path length h):
   - Hrnciar & Monoszova, "A new family of graceful trees", preprint 2007. It is not in zbMATH, and its URL http://www.savbb.sk/mu/articles/30_2007_monoszova.ps now returns 404.
   - SECONDARY via Superdock, "New graceful diameter-6 trees by transfers", arXiv:1402.6570v2 (OPENED): Theorem 1, "Let T be a generalized banana tree, with apex v of odd degree. Then T has a graceful labeling f with f(v) = 0", and Theorem 2, "All generalized banana trees are graceful". The method is transfers 0 -> n -> 1 -> ... (type-1, switching to type-2 at the last level) from a star with centre 0. For even apex degree, one branch is deleted and re-attached as a caterpillar at the vertex labelled 0 (Cor. 2.35, Hrnciar-Haviar / Huang-Kotzig-Rosa).
   - The same paper's (a) and (c): a diameter-2r complete tree whose internal vertices outside the last two levels have an odd number of children has a graceful labelling with root 0, provided the number of vertices at distance r-1 with an even number of children is not 3 mod 4.
5. Centre at 0, and 0-rotatability:
   - Rofa 2023, arXiv:2312.16235 (OPENED), Corollary 4: "Symmetric banana trees are 0-rotatable." This covers S(K,2,M) with label 0 at any vertex.
   - Same paper, Corollary 2: (k1,1,...,1,k_{q-1}) symmetric trees, i.e. every S(K,A,M), are "0-rotatable within its first two and last two of its levels".
   - Same paper: open question whether all rooted symmetric trees are 0-rotatable.
   - Rofa arXiv:2611.29448 covers equal-leg spiders with legs of length 4, i.e. S(K,3,1) (abstract only).
6. Not relevant to S: Zhenbin, "The labelings of a variation of banana trees", Ars Combin. 94 (2010) 175-181. Sekar, PhD thesis, Madurai Kamaraj 2002, "regular bamboo trees" = equal branches ending in equal stars, i.e. the S family again (not online). Mishra-Panda diameter-six papers: their D6 trees have each a_i the centre of a diameter-4 tree; EJGTA 5(1) (2017) 94-111 (OPENED) says "As far as diameter six trees are concerned, only banana trees are graceful [...]".

Edge-search / growth property:
- Horton 2003 (OPENED) and Brankovic-Reynolds 2022 (OPENED) state the edge-search conjecture but prove it for no family other than Cahit's caterpillars. Horton §2.2.6 says banana trees "have not been proved graceful" (2003). Horton §4.7 says edge search "performs very poorly on tightly clumped chandelier-like trees".
- Arnold-Vitor 2026 (OPENED earlier) mention symmetrical trees only through Rofa's algorithm.
- I tested published labellings with scripts in the scratchpad (not committed):
  - Rofa's Theorem 1 labelling (root 0), /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/chk/rofa.py: graceful for every S(K,A,M) with K=2..6, A=1..4, M=1..5. Lengths decrease away from the root only for K=2, A=1 (caterpillars). Example: (2,3,4) has root edges 32 and 16, then 16-17 of length 1, then leaves of 17 at lengths 2..5.
  - Cavalier Thm 4.11/4.15 construction (Delta+1 type), /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/chk/cav.py: graceful, never growth except p=2, k=1 (the path P5).
  - Root-free check of Horton's condition (H), /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/chk/hcheck.py: Rofa's labelling for K=2..7, A=1..4, M=1..6, and Cavalier's for p=2..7, k=1..7. Only the caterpillar cases satisfy (H). Run with: python3 -I hcheck.py from chk/.
  - Reason: every Delta/Delta+1-type labelling gives the root edges lengths that are multiples of the copy size (n_T, 2n_T, ...), so a copy hanging below a short root edge contains longer edges.
  - The Hrnciar-Monoszova transfer labelling and Sethuraman-Jesintha's labellings were NOT tested, because their papers could not be opened.
- Terms searched and found only with other meanings or not at all: "edge search conjecture" (web engines return nothing; known only from Horton's thesis), "every edge label ... adjacent to ... greater label", "heap", "longest-first", "decreasing from root" with banana/symmetrical.
- MathSciNet was not consulted. In zbMATH, title search found no graceful/symmetric-trees or graceful/bamboo titles; it found the four banana titles above, Poljak-Sura, Bermond-Sotteau and the diameter-six papers.

== Q2. Is "banana trees are graceful" settled? ==
Yes, in print:
- Sethuraman & Jesintha 2009 (Adv. Appl. Discrete Math. 4, 53-64) for all banana trees, and 2009 Proc. ICMCS for extended banana trees.
- Jesintha & Sethuraman 2011 (Math. Comput. Sci. 5, 51-62) for arbitrarily fixed generalized banana trees.
- Independently, the Hrnciar-Monoszova 2007 preprint (never found published) for generalized banana trees, by subtree rearrangement plus transfers.

Gallian 29th edition, Nov 6 2026 (OPENED), §2.1: "Chen, Lü, and Yeh [795] define a firecracker as a graph obtained from the concatenation of stars by linking one leaf from each. They also define a banana tree as a graph obtained by connecting a vertex v to one leaf of each of any number of stars (v is not in any of the stars). They proved that firecrackers are graceful and conjecture that banana trees are graceful. Before Sethuraman and Jesintha [3431] and [3430] (see also [1599]) proved that all banana trees and extended banana trees (graphs obtained by joining a vertex to one leaf of each of any number of stars by a path of length of at least two) are graceful, various kinds of banana trees had been shown to be graceful by Bhat-Nayak and Deshmukh [642], by Murugan and Arumugam [2596], [2594] and by Vilfred [4098]."

References: [795] Chen, Lü, Yeh, Southeast Asian Bull. Math. 21 (1997) 337-348.

Brankovic-Reynolds 2022 Thm 3.8 (OPENED) also lists banana trees as graceful. Its Table 1 gives α-labelling "?" for bananas and "N" for symmetrical trees.

For equal stars, gracefulness was already known from the symmetrical-tree results (1973/1976), so the equal case was never the open part.

== Q3. The game ==
- G(n) = 2, 4, 12, 32, 116, 412, 1764, ...: OEIS JSON search on 5 Dec 2026 returned no match for these windows:
  - 2,4,12,32,116,412,1764
  - 4,12,32,116,412,1764,7888
  - 12,...,40220
  - 116,...,214600
  - 1764,...,1275368
  - 40220,214600,1275368
  - 214600,1275368,7926160
  - 7926160,53623768
  - 2,4,...,214600
  - the halves 1,2,6,16,58,206,882,...
  - the quarters 1,3,8,29,103,441,1972,10055
  - the shifted 1,1,2,4,12,32,116
  - the n=28 value 305997973759312461024
  Web searches for the terms also found nothing. Verdict: not found.
- Total reachable positions: 21,091,711 (n=28) hits OEIS A036256, "a(n) = Sum_{i=0..n} binomial(i,floor(i/2))". Checking the whole column of src/attack2/explore/game/REPORT.md: total positions at n = A036256(n-2) for every n = 3..28 (2, 4, 7, 13, 23, 43, ..., 21,091,711). This is an Observation (n <= 28), not yet connected to the layer argument. It is worth stating in the README with the OEIS number.
- Layer sizes Catalan(j+1) and the ballot numbers C(n-1,k)-C(n-1,k-1) are classical numbers. Their appearance as the reachable used-label sets of longest-first graceful labelling was not found. Searches: graceful + Catalan / ballot / lattice path / Dyck. The only lattice-path hit is Mehendale math/0503484, a different encoding (unrefereed proof claim).

== Q4. Gallian DS6, 29th ed. (Nov 6, 2026), §2.1, quoted ==
- Symmetrical trees: "symmetrical trees (i.e., a rooted tree in which every level contains vertices of the same degree) [633], [2845], [3297]". [633] Bermond-Sotteau 1976; [2845] Poljak-Sura 1982; [3297] Sandy et al. 2018.
- Regular bamboo trees: "regular bamboo trees [3337] (a rooted tree consisting of branches of equal length the endpoints of which are identified with end points of stars of equal size)". [3337] Sekar, PhD thesis 2002.
- Olive trees: "olive trees [2789], [16]".
- Generalized banana trees: "Jesintha and Sethuraman [1622] proved that all arbitrary fixed generalized banana trees are graceful." Also: "Jesintha and Sethuraman [1641] call the rooted tree obtained by merging an end-vertex adjacent to the penultimate vertex of fixed even degree of each caterpillar an arbitrarily fixed generalized banana tree. They prove that such trees are graceful. From this it follows that all banana trees are graceful and all generalized banana trees are graceful."
- Banana trees and firecrackers: the Q2 paragraph above.
- Diameter six: "In [2518], [2519], [2752], [2520], and [2515] Panda and Mishra and Panda, Mishra, and Dash give graceful labelings for some new classes of trees with diameter six."
  - [2518] J. Advances Math. 9(5) (2014)
  - [2519] IJMTT 9(1) (2014)
  - [2752] TWMS J. Appl. Eng. Math. 5(2) (2015)
  - [2520] British J. Math. Comput. Sci. 21(1) (2017)
  - [2515] Internat. J. Math. Sci. Appl. 1(2) (2011)
- Lobsters: "In 1979 Bermond [629] conjectured that lobsters are graceful ... Mishra and Panigrahi [2521] and [2757] found classes of graceful lobsters of diameter at least five." Plus Morgan, Krop, Ghosh, Broersma-Hoede, and Superdock [3811] on perfect matchings.
- Rofa: "It has been known since 1975 [633] that rooted symmetric trees are graceful ... In 2021 Rofa [3191] provided a graceful labeling for any given rooted symmetric tree in the form of a direct algebraic function".
- Table 1: "G if symmetrical [633]", "G firecrackers [795]", "G bananas [3431], [3430]", "G? lobsters [629]".
- Gallian on Horton: "The edge search algorithm developed by Horton [1451] can solve graceful labeling for unrooted trees..." Nothing in Gallian on edge-search labellings of specific families.

== Verdicts for today's results (src/attack2/stems/LOG.md) ==
1. Theorems K3, K4, K5 and Rule E (growth placements of S(3,2,M), S(4,2,M), S(5,2,M)).
   - As graceful labellings: special case in print, Classical (banana trees with equal stars; Rosa class F; symmetrical trees).
   - Centre-at-0 graceful (K3 has centre 0): in print (Rofa 2023 Cor. 4; Stanton-Zarnke via Superdock Thm 2.22).
   - With the edge-search/growth property: NOT FOUND. Searches: the edge-search phrasings above; banana/symmetrical + decreasing/longest-first; zbMATH titles. Sources opened: Horton, Brankovic-Reynolds, Arnold-Vitor, Gallian, Superdock x2, Rofa, Cavalier. Two published constructions tested and fail.
   - The closed forms (residue-class "deals") differ in shape from every published labelling I could read: those put each copy in a block of consecutive labels with root lengths n_T, 2n_T, ....
2. Parity remark and "why the natural opening fails for three stems": not found (growth-specific).
3. Reduction "opening works for S(K,A,M) iff S(K-1,A,M) has a centre-0 growth placement".
   - The graceful "if" direction is in print in another form: re-attaching a caterpillar branch at the vertex labelled 0 (Huang-Kotzig-Rosa 1982 / Hrnciar-Haviar 2001, Superdock Cor. 2.35, used in Hrnciar-Monoszova's even case).
   - The iff and the growth version: not found.
4. Centre-0 closed forms for S(2,4,M), S(2,3,M), S(3,3,M), S(3,4,M) as growth placements: not found. Centre-0 graceful labellings of these trees are Classical (root-0 labellings of symmetrical trees).
   - "S(3,3,2) has none" and "two stems fail for A=2 except M=3": not found. These are growth obstructions only; Rofa/Stanton-Zarnke give centre-0 graceful labellings of these trees.
5. Game: G(n) to n=28; the reachability rule; the dead-end characterization; no traps; random-play statistics: not found. Layer counts are classical numbers in a new setting (not found). Total positions = A036256(n-2): an OEIS identification found here (Observation, n <= 28).
6. Earlier A=1 equal-hub theorem (growth for S(K,1,M), M >= K-2): graceful Classical (diameter 4, Zhao 1989; symmetrical). Centre 0: Van Bussel 2004 and Rofa Cor. 1. Growth: not found.

== Could not access ==
- Bermond-Sotteau text (scan only)
- Stanton-Zarnke 1973
- Rosa 1967 original (class F taken from Superdock)
- Poljak-Sura 1982
- Sethuraman-Jesintha 2009 x2 and 2011 (only the zbMATH summary)
- Hrnciar-Monoszova preprint (404)
- Bhat-Nayak-Deshmukh 1996 (403)
- Chen-Lü-Yeh 1997
- Sekar 2002 thesis
- Sandy et al. 2018 (blocked)
- Murugan-Arumugam; Vilfred
- MathSciNet
So "not found" means not in the sources listed, and a growth-type labelling could be hidden in one of the unopened banana-tree papers, most plausibly Sethuraman-Jesintha. If someone can get those papers, testing those labellings is the remaining check.
