<!-- Helper hand-back, saved verbatim by the coordinator. -->

Equal hubs, S(J,A,M) for every J, A ≥ 1, M ≥ 1: Classical, on two independent routes.**
- **Symmetrical-tree route.** Root the tree at the centre. The degrees by level are J, 2, …, 2, M+1, 1, so the number of children by level is (J, 1, …, 1, M, 0). Every vertex at a given level has the same degree, which is exactly the definition used by Gallian ("a rooted tree in which every level contains vertices of the same degree"), Superdock (Def. 2.21, "same number of children"), Rofa (daughter sequence) and Jesintha–Sethuraman 2008 (quoting Bermond–Sotteau). So S(J,A,M) is a symmetrical tree. A root-at-0 graceful labelling is in print:
  - Rofa, arXiv:2109.09511, Theorem 1 (opened and read): an explicit formula with f(root) = 0 for every rooted symmetric tree.
  - Superdock, arXiv:1403.1564, Thm 2.22 (opened), citing Stanton–Zarnke 1973 (not opened): every symmetrical tree has a graceful labelling with the root at 0.
  - **Attribution warning.** Gallian [633], Rofa and JS 2008 credit this result to Bermond–Sotteau 1976, "Graph decompositions and G-designs". I OCR'd and visually read every page of the HAL scan (hal-02361407; 12 PDF pages, mostly two-up spreads). It is a survey of G-designs: §I definitions, §II complete graphs, stars, paths, cycles, circuits, TT3 and K_{k1,k2}, §III differences, §IV composition, then references. I found no statement about graceful labellings, trees or symmetrical trees. The reference list has no Ringel, Kotzig or tree papers; Rosa 1967 is cited only for designs. Rofa 2023 (arXiv:2312.16235) also cites Bermond 1979, "Graceful graphs, radio antennae and French windmills" (not opened), which may be the real source. **Recommendation:** in §20 and §22 the README should cite Stanton–Zarnke 1973, Poljak–Šura 1982, Rofa 2021 and Sandy et al. 2018 for symmetrical trees, and say that the claim is attributed to Bermond–Sotteau in Gallian but that the opened scan does not contain it.
- **Banana route.**
  - Hrnčiar–Monoszová (preprint 2007; restated by Superdock arXiv:1403.1564 Def 2.43, Thm 2.49, and arXiv:1402.6570 Thms 1–2, both opened). A generalized banana tree is any collection of stars K_{1,m_i}, each joined by one leaf to an apex by a path of fixed length h ≥ 0. All of them are graceful, and with apex 0 when the apex degree is odd. That is S(J, h+1, (m_i − 1)).
  - "Regular bamboo trees" (Sekar, PhD thesis 2002, per Gallian; not online, not opened) are the equal-star version.
- Diameter results do not cover A ≥ 2. S(J,1,M) has diameter 4 (Zhao 1989; Hrnčiar–Haviar 2001), and S(J,A,M) has diameter 2A+2 ≥ 6 for A ≥ 2.
- The listing of Wang–Yang–Hsu–Cheng 2015 under "diameter ≤ 7" is easy to misread (abstract read; PDF opened, only Theorem 4.6 checked). The actual theorem (Th. 4.6) covers only trees of diameter ≤ 7 *with a perfect matching*, showing them strongly graceful. It is not "all trees of diameter ≤ 7" and does not cover S(J,A,M).

**(2) Unequal hubs S(J,A,(M_1..M_J)), any A including A ≥ 3: Classical.**
- Hrnčiar–Monoszová, generalized banana trees as above. The stars have arbitrary sizes and the path length h is fixed. Seen via Superdock's restatement, with a proof sketch by transfers; the preprint itself is not reachable (the savbb.sk .ps returns 404, there is no Wayback copy and no zbMATH entry).
- Jesintha–Sethuraman, "All arbitrarily fixed generalized banana trees are graceful", Math. Comput. Sci. 5 (2011) 51–62, doi 10.1007/s11786-011-0083-4. I could not open it (closed access; zbMATH review withheld). It is seen through Gallian and Superdock Def 2.51 / Thm 2.52, where "taking d = 0 gives a generalized banana tree". Gallian states that from it "all generalized banana trees are graceful". This agrees with what README §21 records from the copy the author supplied (Cor 2.7).
- Sethuraman–Jesintha, "All extended banana trees are graceful", Proc. ICMCS 1 (2009) 4–8. Not opened, and nowhere online. Gallian defines extended banana trees as stars joined to a vertex "by a path of length at least two" and does not say the lengths are equal. With unequal lengths allowed, the class would contain every spider, which is open, so equal lengths must be intended. That is my inference, not checked against the source.
- Banana case A = 2: Sethuraman–Jesintha 2009 (zbMATH 1175.05035; summary read: "we prove that all banana trees are graceful"). The standard definition matches A = 2: Chen–Lü–Yeh, via Gallian and Superdock Def 2.42, have a vertex v joined to one leaf of each star, so centre → leaf → star centre (the hub). Earlier partial banana results: Bhat-Nayak–Deshmukh 1996, Murugan–Arumugam, Vilfred (not opened).
- Jesintha–Sethuraman 2008 (JDMSC 11:421–435; I opened the first 3 pages) proves a different class: rooted trees with pendant vertices at every level and equal internal degrees within a level. S(J,A,M) with A ≥ 2 is not in it, because levels 1..A−1 have no pendant vertices.

**(3) Equal-leg spiders, which are S(J,A,1) = J legs of length A+1: Classical.**
- Bahls–Lake–Wertheim, Involve 3 (2010) 241–247, Theorem 1 (first two pages opened and read): every spider whose legs all have length m or m+1 is graceful. The centre gets 0 in the odd-legs case, by explicit formulas. They state that the result "is not a new result. It follows from [Poljak and Šura 1982]" (Poljak–Šura not opened).
- They are also symmetrical trees, so the root-0 symmetrical-tree labellings above apply.
- Sekar 2002 (via Gallian only) covers paths of a fixed length joined at their endpoints, except when the length is 4r+1 (r > 1) and the number of paths is 4m with m > r.
- Spiders in general: up to 6 legs, by Panpa–Poomsa-ard 2016, Panpa–Imnang–Wasuanankul 2025 and Rhys (all via Gallian; not opened). Open in general.

## Opened and read (by me, this session)
- Gallian DS6, 29th ed. (6 Nov 2026), downloaded fresh: §2.1 trees text and references.
- Bermond–Sotteau HAL scan (all pages, OCR and visual).
- Superdock arXiv:1403.1564 §2.3 and §2.7.
- Superdock arXiv:1402.6570 §1.2.
- Rofa arXiv:2109.09511 (definitions and Thm 1).
- Rofa arXiv:2312.16235 (introduction and references).
- Bahls–Lake–Wertheim (pp. 241–242).
- Jesintha–Sethuraman 2008 (first 3 pages only).
- Wang–Yang–Hsu–Cheng 2015 (scispace PDF; theorem list).
- EJGTA 2017 "Some new graceful generalized classes of diameter six trees" (introduction).

## Seen only as citations, snippets or abstracts
- Jesintha–Sethuraman 2011 (paywalled).
- Sethuraman–Jesintha 2009, both papers (zbMATH summary only for the banana one).
- Hrnčiar–Monoszová (404).
- Stanton–Zarnke 1973.
- Poljak–Šura 1982.
- Bermond 1979.
- Sandy et al. 2018 (abstract only; the IOP PDF was blocked).
- Sekar 2002 thesis.
- Bhat-Nayak–Deshmukh 1996 (ias.ac.in returned 403).
- Panpa–Poomsa-ard 2016 (Hindawi/Wiley blocked).
- Gabow 1975 SIGACT note (ACM blocked).
- Robeva 2011 thesis (not found).

## Queries run
- **zbMATH API:**
  - title searches: graceful & banana; graceful & symmetrical; graceful & spider; graceful & rooted & trees; graceful & bamboo (error); graceful & olive (error)
  - author search: Monoszová
  - documents 1175.05035, 1254.05174, 0862.05091, 0331.05021, 0504.05029
- **OpenAlex:**
  - search: "extended banana trees graceful", "regular bamboo tree graceful", "symmetrical trees graceful", "generalized banana tree graceful", "banana tree graceful path stars", Robeva survey, Wang et al.
  - full-text search: "extended banana tree(s)", "regular bamboo tree"
- **Semantic Scholar:** the same four family queries (they returned nothing, probably rate-limited), "graceful spider equal legs", JS 2011 DOI.
- **Crossref:** JS 2011, JS extended banana, Gabow, Sandy.
- **Wayback:** availability check for the Hrnčiar–Monoszová .ps.

## Caveats
Absence of evidence is not evidence of novelty. MathSciNet and Google Scholar were not used, and several primary sources above were seen only second-hand. Gracefulness of all three families is Classical either way, so nothing in §20–22 should claim it. What those sections add is the growth placement with the centre at 0, and this search did not look for that.

No repository files were edited. Scratch downloads are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/dl2 (Bermond–Sotteau scan bs.pdf, OCR in bsimg/) and /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/dl3 (the Rofa, Bahls–Lake–Wertheim, Jesintha–Sethuraman 2008 and Wang et al. PDFs). The Gallian text is at /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/dl/gal.txt.
