<!-- Helper hand-back, saved verbatim by the coordinator. -->

Literature check: leaf insertion (README §15, "Where a leaf can go in")

### Main findings
1. **Barrientos 2005 already contains the leafy report's "corona by doubling."** C. Barrientos, "Graceful graphs with pendant edges", *Australas. J. Combin.* 33 (2005) 99–107, https://ajc.maths.uq.edu.au/pdf/33/ajc_v33_p099.pdf. I read pp. 99–101 as page images; the PDF text layer is garbled.
   - **Theorem 1:** "Let G be a graceful graph of order m and size m−1. The corona G ⊙ nK1 is graceful."
   - **Proof:** multiply every label by (n+1). A vertex with label t(n+1) gets n leaves with consecutive labels, the largest being mn+m−1−t(n+1).
   - For n = 1 this is exactly the map in `leafy/REPORT.md` §7 ("label x goes to 2x, its new leaf to 2(m0−x)+1").
   - p. 100 also says the constructions of Stanton–Zarnke 1973, Koh–Tan 1979 and Grace 1983 "can be used to prove that the corona T ⊙ nK1 … is graceful when T is a graceful tree."
   - That dead end should be credited to Barrientos (Classical).
2. **The caterpillar half of Theorem G is Classical.** Huang–Kotzig–Rosa, "Further results on tree labellings", *Util. Math.* 21c (1982) 31–48, Thm 2.34. Read via Superdock arXiv:1403.1564, Thm 2.34 and Cor. 2.35, which credits it to "see Hrnčiar–Haviar 2001".
   - Statement: a graceful T with u at 0, joined to a caterpillar H at a vertex v that has maximum eccentricity or is next to one, is graceful.
   - This is "caterpillar grafted at z as first spine vertex", but for plain gracefulness, not buildability.
3. **The gap-insertion move itself is in print without its criterion.** Lemma IC's "crossing lengths are exactly r..m" condition was not found anywhere.

### Item by item

**1. Insertion catalogue (Lemma IC): CLOSE. The criterion was NOT FOUND.**
- **MathWorld, "Graceful Tree Conjecture"** (re-fetched, last updated 6 Dec 2026). It has the move: "insert a gap at L … increasing every label greater than or equal to L by 1, then attaching a new leaf labeled L to the root vertex" (Pegg, pers. comm., 2026). It gives no condition on which gaps work and does not mention coronas or caterpillars.
- **K. A. Dagal and K. K. Hugo, "Propagating Graceful Graphs and Trees", arXiv:2105.01514 (math.GM, 2021)**, read in full.
  - Algorithm 3.1 adds a vertex as a new row and column of the adjacency matrix, relabels it into a slot and shifts the higher labels. This is a gap insertion stated in matrix form.
  - They state that it "generates all trees but not necessarily graceful". There is no gracefulness criterion.
  - Their Algorithm 2.1 (insert new ±1 diagonals) re-derives the count (n−1)! of graceful graphs (Bloom). It changes every edge length, so it is not our move.
- **Sheppard 1976** (*Discrete Math.* 15, 379–388) and **Barrientos–Minion 2015**, "Enumerating families of labeled graphs", *J. Integer Seq.* 18, Art. 15.1.7 (opened and grepped). These count q! graceful graphs using sequences and "graceful triangles". There is no insertion or leaf statement.
- **Whitty** (Möbius-strip rook placements, via Gallian) and **Haviar–Kurtulík 2021** ("graph chessboards", via Gallian): not opened.
- **Special cases.**
  - (i) End insertion is folklore. It is also restated in arXiv:2605.02303 (search snippet only).
  - (ii) The r = 1 case is Rosa's α-labelling (Classical); the insertion statement itself was not found.
  - (iii) See item 2.
- **Not opened:** Koh–Rogers–Tan, Burzio–Ferrarese and Stanton–Zarnke were not opened; secondary sources (Superdock Thms 2.17–2.29, read) show them as copy or subdivision constructions, not a single-leaf gap rule. Graceful permutations (Adamaszek) are about paths and are not relevant. Anick 2016 was not opened; the Gallian summary of it has no insertion statement. Mehendale math/0503484 (abstract only) is a disputed claimed proof of the conjecture, using lattice paths, with no gap rule.

**2. Nested brackets: 2^(m−1) labellings, exactly the caterpillars. CLOSE (the content is classical; the "nested" characterisation was not found).**
- D. E. Knuth, "Amazing grace" (note, 23 Jan 2021), https://cs.stanford.edu/~knuth/papers/amazing.pdf, caterpillar section read. Credits Rosa 1965 thesis Lemma 3.1 and Rosa 1967 Thm 2.
  - Every (s,t)-caterpillar's α-labelling is encoded by a binary edge vector of length s+t = m−1.
  - Consecutive edges u_i–v_j have i+j = 0..m−1, so they share an endpoint and get shorter by one each step. That is the nested chain, so there are 2^(m−1) of them.
  - Knuth does not state the count 2^(m−1), nor that "nested ⇔ caterpillar labelling" (grepped for "nest" and "2^": no hits).

**3. Theorem G: CLOSE.**
- The caterpillar graft at 0 is Huang–Kotzig–Rosa 1982 (see above).
- Extra "twin" leaves at vertices with a removable leaf: not found. Earlier repo notes (`lit4`) credit the leaf swing to Hrnčiar–Haviar's transfer lemma. Whether the twin step is a transfer case was not checked.
- The combined statement was not found. Buildability is stronger than gracefulness and was not found anywhere.

**4. Conjecture L and coronas.**
- **T ⊙ nK1 with T graceful: KNOWN.** Barrientos 2005 Thm 1, read. Also Broersma–Hoede 1999 ("Another equivalent of the graceful tree conjecture", Ars Combin. 51), read via Superdock Thm 2.31: if a tree has a perfect matching and its contracted tree (the contree) is graceful, the tree is graceful. T⊙K1 has contree T.
- **Corona of an arbitrary tree: open as far as found.** No source proves it unconditionally. Every source assumes T is graceful.
  - Broersma–Hoede: the Graceful Tree Conjecture is equivalent to "every tree with a perfect matching is strongly graceful" (Gallian §2.1, read).
  - Gallian (29th ed.) has corona results only for cycles, paths (combs), K_{m,n} and similar, plus Barrientos.
- **The wider class (every non-leaf vertex has a leaf neighbour, unequal numbers of leaves): NOT FOUND.**
  - Barrientos, dergipark article 892672 (search snippet only): adding pendants to r vertices of a graceful tree gives a ρ-labelling, not a graceful one.
  - Superdock Cor. 5.10: many leaves at one vertex.
  - Searches for "hairy", "bristled" and "spike" trees found nothing for trees; "hairy cycle" exists for cycles.

**5. Sequence 1, 2, 4, 10, 26, 76, 224, 694, 2148, 6826, 21580, 69270, 221404: NOT FOUND in the OEIS.**
- I used the OEIS JSON search with seven windows of the sequence (e.g. `1,2,4,10,26,76,224,694,2148`, `2,4,10,26,76,224`, `6826,21580,69270`, `21580,69270,221404`, `4,…,6826`). All returned nothing.
- I also tried the halved sequence (1,2,5,13,38,112,347,…, two windows) and the sub-window `1,3,5,19,56,174,537`: nothing.
- Control: `1,2,4,10,26,76,232,764` returns A000085 (involutions), so the API works.

### Searches run (web search, generic terms only)
1. corona of a tree graceful "T ⊙ K1" … pendant edge at each vertex
2. Barrientos "Graceful graphs with pendant edges" Australasian 2005
3. graceful tree labeling insert new label shift labels add pendant vertex … gap … crossing edges (extended mode)
4. Broersma Hoede "Another equivalent of the graceful tree conjecture" …
5. "every tree" corona "graceful" open problem pendant vertex … (extended mode)
6. graceful tree "every internal vertex" / "each non-leaf vertex" "adjacent to a leaf"
7. graceful labeling tree "arbitrary number of pendant" vertices …
8. "hairy tree" OR "bristled tree" OR "spike tree" graceful
9. graceful labeling adjacency matrix … "inserting" row and column …
10. Sheppard 1976 "factorial representation …"
11. gracefully labeled trees built by adding leaves … caterpillar 2^(n-2) nested
12. graceful labeling caterpillar "2^{n-2}" / "2^{m-1}" …
13. Anick 2016 "Counting graceful labelings of trees …"
14. graceful labeling "pendant edge" new vertex label "between" existing labels … alpha … critical number

I also grepped the local Gallian DS6 text (`scratchpad/ds6/ds6.txt`) for: corona, ⊙, Sheppard, hairy, spike, bristle, pendant, Broersma, perfect matching, strongly graceful, insert, shift, chessboard, adjacency matrix, Anick, graceful permutation.

### Pages and files opened
- **Read:**
  - Barrientos 2005 PDF, pp. 1–3, as images (`scratchpad/litleaf/barr/`)
  - arXiv:2105.01514 in full (`litleaf/a2105/`)
  - Superdock arXiv:1403.1564 §§2.4–2.6 (`litleaf/sd/`)
  - Barrientos–Minion JIS 2015 (grepped, `litleaf/mb/`)
  - Knuth "Amazing grace" intro and caterpillar section (`litleaf/knuth/`)
  - MathWorld Graceful Tree Conjecture (via the fetch tool)
  - Gallian DS6 §2.1, corona paragraph p. 21, §3.1 strongly graceful (local copy)
- **Abstract or metadata only:** arXiv:2610.34877 (Li, rainbow maps; no insertion content), arXiv math/0503484 (Mehendale).
- **Failed:** Springer s00010-012-0184-4 (redirect to login), core.ac.uk 191355863 (403).
- **Not opened:** Broersma–Hoede 1999, Koh–Rogers–Tan 1979, Stanton–Zarnke 1973, Burzio–Ferrarese, Anick 2016, Haviar–Kurtulík 2021, Whitty, Sheppard 1976 (original), Hrnčiar–Haviar 2001 (original).

### Suggested credit lines for the README
- "Corona by doubling" → Barrientos 2005 Thm 1 (Classical).
- The caterpillar-at-0 part of Theorem G → Huang–Kotzig–Rosa 1982 (gracefulness only).
- Lemma IC's crossing-set criterion, the twin step, the 2^(m−1) "nested" characterisation and the count sequence were not found. That is not a novelty claim; the sources listed as not opened above remain unchecked.

Nothing was committed or pushed. Downloads are under `/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/litleaf/`, and only `python3 -I` was run on downloaded data.
