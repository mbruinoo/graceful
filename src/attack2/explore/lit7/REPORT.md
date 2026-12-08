<!-- Helper hand-back, saved verbatim by the coordinator. -->

Literature check: transfers, diameter 4/5, leaf insertion (README §15)

### Findings
1. **The README credits diameter 4 to the wrong paper.** README §15 says so twice: line ~1820, "Gracefulness of diameter-4 trees is Classical (Hrnčiar–Haviar 2001…)", and line ~1894 in "Bands".
   - Diameter 4 should be credited to **S. L. Zhao, "All trees of diameter four are graceful", Ann. New York Acad. Sci. 576 (1989) 700–706** (Graph Theory and its Applications: East and West, Jinan 1986). Gallian also lists **D. J. Jin, F. H. Meng, J. G. Wang, "The gracefulness of trees with diameter 4", Acta Sci. Natur. Univ. Jilin. (1993) 17–22**.
   - **P. Hrnčiar, A. Haviar, "All trees of diameter five are graceful", Discrete Math. 233 (2001) 133–150** proves diameter 5.
   - Hrnčiar–Haviar also contain a transfer-built labelling of diameter-4 trees. Mishra–Panigrahi quote it as their Lemma 2.4, citing H–H: if the centre has odd degree 2k+1, there is a graceful labelling with the centre at 0 and its neighbours at 1..k and q−k..q. Those neighbours are used in the order q, 1, q−1, 2, …, odd branches first, then even branches, then the centre's own leaves.
   - Source for all of this: Gallian DS6, 29th ed. (6 Nov 2026), §2.1, refs [4329], [1781], [1453].
2. **The transfer method does not give buildable sequences.** A transfer moves leaves (or branches) u→v and keeps every label fixed. It is allowed when two leaves x, y satisfy x+y = f(u)+f(v), or one leaf x satisfies 2x = f(u)+f(v). Starting from the labelled star, every intermediate is a *different tree with the same number of vertices*. Run forwards or backwards, it never adds or removes a vertex. So it is not leaf-by-leaf, and buildability is not in print.
3. **But the transfer labellings appear to be buildable** (my own quick computation, not in the repo, so a lead rather than a result).
   - I rebuilt diameter-4 labellings from the star using only H–H's transfer lemma. The order was 0 → q → 1 → q−1 → …, keeping each arm's leaves from the outside of the remaining pool and using pairs when needed. Then I tested buildability by removing leaves and closing up the labels, which is the exact reverse of Lemma IC insertion.
   - **Exhaustive search:** all 563 labellings this scheme produces for centre-leaf count β ≤ 3, up to 5 arms, arm sizes ≤ 5 and q ≤ 17 edges are buildable. My scheme is cruder than H–H's full method: 2764 arm vectors in that range got no labelling from it, many of them even centre degree, which the scheme does not handle.
   - **Random greedy removal** (no backtracking) always reached a single edge. That held for 60 random unequal-arm trees with q up to 68, and for all 312 equal-arm F(β,s,k) with β ≤ 6, k ≤ 11, s ≤ 8, odd β+k and q ≤ 120.
   - This includes **even k with β odd and the centre at 0**, e.g. F(1,2,4): centre neighbours {1,2,11,12,13}, arms 13:{3,7}, 1:{10,6}, 12:{8,4}, 2:{9,5}. That is the case of README's open *Conjecture* in "Bands" (even k, centre at 0). The H–H labelling is a different labelling from the BR recipe, with an "onion" layout: arm q keeps the outermost leaves of the pool, the next arm the next layer, and so on. Example F(2,3,3): 14:{3,4,11}, 1:{5,9,10}, 13:{6,7,8}.
   - **Worth doing in the repo:** check this exhaustively with the repo's tools, and look for the reason, since transfer labellings may be a ready-made source of buildable placements with the centre at 0.
   - Scripts: `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/litdiam/code/hh.py`, `hh2.py`, `hh3.py`, `hh4.py`.
4. **No analogue of the band lemma, Lemma IC's criterion, the conveyor/ladder lemma, Theorem 3A or "buildable" was found.** The nearest relative is H–H's pairwise *transfer* condition (sums of labels). Superdock formalises it as "transfer contexts" and "transferable sets", but it concerns moving leaves, not removing them.

### Q1. Diameter 4 and 5, and the transfer method
- **Attribution.** Diameter 4: Zhao 1989; Jin–Meng–Wang 1993. Diameter 5: Hrnčiar–Haviar 2001. Gallian also lists "Lü 2000, Graceful trees whose diameters are four", which per a search snippet reduces diameter 4 to "dandelions"; I did not see it.
- **Method** (H–H as described by Superdock):
  - Transfer lemma (Superdock Lemmas 2.44 and 2.46): a leaf pair x+y = f(u)+f(v), or a single leaf 2x = f(u)+f(v), may be moved u→v with no labels changed. The same holds for whole branches, using the labels of the branch roots.
  - Type-1 transfer: an interval k..k+m with k+(k+m) = f(u)+f(v). It leaves an odd number behind.
  - Type-2 transfer: two intervals k..k+m and l..l+m with k+l+m = f(u)+f(v).
  - Standard order 0 → n → 1 → n−1 → …; H–H also use a "backwards double 8" order.
  - Diameter 5: take a banana-type tree with odd apex degree and the apex at 0, add a leaf n+1 at the apex, and transfer pairs of branches to it.
  - An even centre degree is handled by grafting a caterpillar (H–H Lemma 2; Huang–Kotzig–Rosa).
- **Later transfer papers:**
  - Hrnčiar–Monoszová, "A new family of graceful trees" (preprint c. 2007, savbb.sk .ps, not opened): generalized banana trees are graceful, with the apex at 0 when its degree is odd. With h = 0 this class is exactly the trees of diameter ≤ 4.
  - Jesintha–Sethuraman, Math. Comput. Sci. 5 (2011) 51–62: arbitrarily fixed generalized banana trees.
  - Sethuraman–Jesintha 2009: all banana trees.
  - Mishra–Panigrahi lobsters ("component moving transformation" = transfer): Comput. Math. Appl. 50 (2005) 367–380; Ars Combin. 81 (2006); Math. Bohem. 135 (2010) 257–278 (read); and others.
  - Superdock: senior thesis arXiv:1403.1564 (2013; diameter-6 classes, not "≤ 7"), and arXiv:1402.6570 (2015, read).
  - All of these produce one final labelling through same-size intermediates. None is leaf-by-leaf.
- **Comparison:** different, and weaker in that sense (gracefulness only). H–H's diameter-4 construction implies gracefulness, with the centre at 0 for odd centre degree, of every tree in Theorem D, the band theorem and Theorem 3A. It says nothing about buildability.

### Q2. Band lemma
- **Not found.** Gallian 29th ed. has no "removable leaf", "leaf deletion" or graceful "gap" statement for trees (grepped).
- **Interlaced** = α-labelling = strongly graceful (Koh–Rogers–Tan 1979; Chen–Lü–Yeh, Southeast Asian Bull. Math. 21 (1997) 337–348, read only via snippets). That is the r = 1 case, already credited.
- **0-centred / 0-rotatable** (van Bussel, Discrete Math. 2004, via Superdock Thms 2.54–2.57) is the nearest structural notion. Van Bussel characterises the diameter-4 trees with two branches at the centre that have the centre at 0. This is relevant to "centre at 0", but it is not removability.

### Q3. Conveyor, ladder lemma, Theorem 3A and the families
- **Not found** as sequential insertion statements.
- Families:
  - The README's star-armed trees (Theorem D, F(β,s,k), Theorem 3A) are all diameter ≤ 4. They are graceful by Zhao, H–H, and Hrnčiar–Monoszová (generalized banana trees with h = 0).
  - Banana trees (Chen–Lü–Yeh's definition, diameter 6) are a different family: Sethuraman–Jesintha 2009.
  - Firecrackers: Chen–Lü–Yeh 1997.
  - Olive trees: Pastel–Raynaud 1978; Abhyankar–Bhat-Nayak 2000.
  - Symmetrical trees (would cover F(0,s,k); the README requires β ≥ 1): Bermond–Sotteau 1976; Poljak–Šura 1982.
  - All by explicit labellings or transfers, none buildable.

### Q4. Notions equivalent to "buildable"
- **MathWorld, "Graceful Tree Conjecture"** (re-fetched, last updated 6 Dec 2026). It has the gap insertion (Pegg, pers. comm. 12 Aug 2026), with no criterion, and reports the one-step extension checked through order 22 (Weisstein, 20 Aug 2026). It says the stronger "second extension without relabelling" fails for rooted trees on 6 vertices.
  - Its Younso reference "arXiv:2611.01141v1" resolves to an unrelated computer-vision paper, and an exact-title search found nothing. Treat it as unverified.
- **prideout.net "Graceful Graph Moves"** (read): only end insertions ("extreme sprout") and the H–H transfers. No interior insertion.
- **Gallian DS6, 29th ed. (local copy, §2.1 and §3.1):** nothing on leaf-removability.
- **Okechukwu arXiv:2611.01340** (abstract only): graceful supertrees. Not this.

### Found in print / not found
- **Found:**
  - Diameter 4: Zhao 1989, Jin–Meng–Wang 1993.
  - Diameter 5: Hrnčiar–Haviar 2001.
  - Transfers with the centre at 0 for odd centre degree: H–H 2001 and Hrnčiar–Monoszová.
  - The family results listed under Q3.
  - Gap insertion without a criterion: MathWorld.
- **Not found** (searched: Gallian 29th ed. grep for remov, leaf delet, gap, interlaced, rotatable, banana, dandelion, height 2; web searches on removable leaf, pendant deleted plus a graceful sequence, 0-rotatable/0-centred, interlaced, Hrnčiar–Monoszová, the diameter-4 attribution, and the Younso title):
  - the band lemma;
  - Lemma IC's criterion;
  - the conveyor, ladder lemma and Theorem 3A as insertion statements;
  - any notion of buildable or leaf-by-leaf graceful sequences.

### Corrections for the README
- "Classical (Hrnčiar–Haviar 2001)" for diameter 4, at lines ~1820 and ~1894 → "Classical (Zhao 1989; also Jin–Meng–Wang 1993; with the centre at 0 for odd centre degree by transfers, Hrnčiar–Haviar 2001 and Hrnčiar–Monoszová)".
- "Bands" says "no literature search has been made": replace with a pointer to this check.

### Could not access
- Hrnčiar–Haviar 2001 and Zhao 1989 originals. ScienceDirect returned 403 to WebFetch, and a curl attempt was blocked by the permission classifier, so I read H–H only through Superdock and Mishra–Panigrahi.
- Not opened: Hrnčiar–Monoszová preprint, Jin–Meng–Wang, Lü 2000, Chen–Lü–Yeh, van Bussel 2004, the Duquesne thesis "Common Techniques in Graceful Tree Labeling" (403).

### URLs visited
- https://arxiv.org/pdf/1402.6570
- https://dml.cz/bitstream/handle/10338.dmlcz/140703/MathBohem_135-2010-3_3.pdf
- https://mathworld.wolfram.com/GracefulTreeConjecture.html
- https://prideout.net/blog/graceful-moves/
- https://repository.ipb.ac.id/handle/123456789/130966 (2010 IPB undergraduate thesis restating both theorems)
- https://arxiv.org/abs/2611.01340
- https://arxiv.org/abs/2611.01141 (unrelated paper)
- Local copies already in the scratchpad: Superdock arXiv:1403.1564 and Gallian DS6.

Downloads are in `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/litdiam/`, one subfolder per file. Nothing in the repo was changed or committed.
