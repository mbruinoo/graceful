<!-- Helper hand-back, saved verbatim by the coordinator. -->

Literature check for conjecture U ("every leaf is removable in some labelling")

**Main result: the vertex form of U is already stated and checked by computer to order 22 on MathWorld.** It has no proof and I found no peer-reviewed source for it. I found no counterexample or obstruction. Nothing was committed. Notes are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/ (the Gallian survey text is `ds6/ds6.txt`, the MathWorld text is `lit/mw/mw.txt`, the Arnold–Vitor text is `lit/av/av.txt`).

### Findings

**1. Leaf-extension and inductive forms: KNOWN (computational only).**
- **Source:** E. W. Weisstein, "Graceful Tree Conjecture", MathWorld, https://mathworld.wolfram.com/GracefulTreeConjecture.html (page "Last Updated: Sun Dec 6 2026"; read in full).
- **What it says:** The page sets out the induction "delete a leaf, root the tree at its former neighbour". It says it would suffice that "every rooted tree having a graceful labeling admits an extension by one leaf at its root vertex". It credits E. Pegg, Jr. (pers. comm., Aug. 12, 2026) with how to do it: "insert a gap at L in the graceful labeling by increasing every label greater than or equal to L by 1, then attaching a new leaf labeled L to the root vertex".
- **This is exactly the vertex form of U.** Gap insertion is the reverse of Lemma LR, and L = m+1 is the folklore top-label case.
- **Computation:** "every rooted tree type through order 22 has a gap and a graceful labeling for which adding the new leaf gives a graceful tree … all 97,055,181 types of rooted trees on 22 vertices (E. Weisstein, Aug. 20, 2026)". The method is described as "exhaustive enumeration through 15 vertices, followed by certificate closure and targeted exact searches".
- I checked from memory, not online, that 97,055,181 is the number of rooted trees on 22 vertices (OEIS A000081). So the claim covers every (T, w) with |T| ≤ 22, which is U for every S with at most 23 vertices. That is well beyond the notebook's n ≤ 14.
- **Caveats:**
  - The page states no conjecture, gives no proof, and calls itself "not yet an inductive proof".
  - There is no reference-list entry for Pegg or for the computation, so the numbers cannot be reproduced from the page.
  - It adds that a stronger property fails already for rooted trees on 6 vertices: one labelling cannot always support a prescribed second extension without relabelling.
- **Suggested record (MathWorld is not peer-reviewed):** "Vertex form stated with the gap construction (Pegg, pers. comm. 2026) and checked for all rooted trees of order ≤ 22 (Weisstein 2026, MathWorld, unpublished computation)". Under the notebook's own words, U stays a **Conjecture**, with an external Observation to order 22.
- **Search terms with no hits:** "leaf-extendable", "ubiquitously graceful" as a general k-notion, "graceful labellings closed under adding a pendant vertex at every vertex". "Strongly graceful" exists, but it means an α-labelling (Broersma–Hoede; Gallian §3.1), not U.

**2. Van Bussel 2004 and the papers citing it: CLOSE (U is weaker; his conjecture concerns label 0 only).**
- **The paper itself (not read):** F. Van Bussel, "0-Centred and 0-ubiquitously graceful trees", Discrete Math. 277 (2004) 193–218, doi:10.1016/S0012-365X(03)00152-3. The Elsevier API marks it open archive, but ScienceDirect returned 403 here. What follows is what three secondary sources report.
- **Superdock** (arXiv:1403.1564, read, Defs 2.53–2.55, Thms 2.54–2.57):
  - 0-centred means the centre vertex, or an end of the central edge, gets 0.
  - Thm 2.54 is the diameter-4 arithmetic criterion: m1 = (m2+2−x)(r−1) − x, with x and r not both odd, 2 ≤ r ≤ n/2 and 0 ≤ x ≤ min(r−1, m2).
  - D is the set of diameter-4, two-branch trees that fail this criterion. D′ is D with a path hung at the centre.
  - For diameter ≤ 4: 0-centred iff T ∉ D, and 0-rotatable iff T ∉ D′.
  - "van Bussel conjectures, based on empirical evidence: D contains all trees that are not 0-centered graceful; D′ contains all trees that are not 0-rotatable."
- **Statements about labels other than 0:** none found in the secondary sources. The notebook's label "Conjecture 6" for this conjecture could not be confirmed, because the paper was not opened.
- **Later papers:**
  - **Arnold & Vitor**, "A flexible edge search algorithm for graceful tree labeling", IJCSMT 12(3) (2026) 295–333 (read).
    - They call the D/D′ trees "scorpions". Every root that cannot carry 0 was found "at the end of a scorpion tail, or at the center of a scorpion itself if the tail had length zero", in tests on all 7,741 trees with 15 nodes.
    - Their prediction of which tailless scorpions are graceful from the centre was tested on all tailless scorpions with ≤ 50 nodes, with no disagreement ("these are empirical results only").
    - They credit "0-rotatable" to Chung–Hwang 1981 and "0-ubiquitous" to Van Bussel, and cite Cahit 2002 (a working paper, "On zero-rotatable small graceful trees: Caterpillars") for earlier scorpion classes.
  - **Rofa**, arXiv:2312.16235 (read): proves 0-rotatability of rooted symmetric trees with ≤ 3 levels, symmetric spiders with legs ≤ 3, and symmetric banana trees. Conjectures that all spiders are 0-rotatable and asks whether all symmetric rooted trees are.
  - **Luiz, Campos, Richter**, "On 0-rotatable graceful caterpillars", Graphs Combin. 36 (2020) 1655–1673 (abstract only): proves caterpillars of diameter 5 and 6 are 0-rotatable and supports the conjecture that all caterpillars of diameter ≥ 5 are.
  - **arXiv:2611.29448** (search snippet only): every regular spider with legs of length 4 is 0-rotatable.
- **Chung & Hwang**, "Rotatable graceful graphs", Ars Combin. 11 (1981) 239–250: downloaded, but it is a scan and OCR did not finish, so not read. Superdock reports their definition of 0-rotatable, that all t-toe caterpillars are 0-rotatable, and that the Δ-construction preserves 0-rotatability.
- **Rosa 1977**, "Labelling snakes", Ars Combin. 3, 67–74: not opened. Per Superdock and Rofa, paths are 0-rotatable.
- **Cattell**, "Graceful labellings of paths", Discrete Math. 307 (2007) 3161–3176: not opened. Gallian (read) reports that for a path, any label i can go at any vertex v except when n ≡ 3 (mod 4) or n ≡ 1 (mod 12), v is in the smaller part, and i = (n−1)/2. Superdock gives Cattell's α-labelling depth sets, and Flandrin–Fournier–Germa: any vertex, any label, for paths with n ≥ 8.
- **Superdock's "attainable" sequences** (§3.2–3.3) are about sequences of leaf transfers between vertices of a labelled tree. They are not about which labels a vertex can carry, so they do not bear on U.
- **Anick**, "Counting graceful labelings of trees: a theoretical and empirical study", Discrete Appl. Math. 198 (2016) 65–81: not opened. Per Gallian, it defines k-ubiquitously graceful ("k-rotatable": every vertex can get label k) and gives two new families of trees that are not k-ubiquitously graceful.

**3. Gallian's Dynamic Survey, 29th edition (6 Nov 2026), §2.1, §3.1, §3.4, read in full: U not found. Related open or settled strengthenings, and how U relates to each:**
- **Sethuraman–Ragukumar** (Ars Combin. 132 (2017) 27–47), as reported by Gallian: "If G is a graceful tree and v is any vertex of G of degree 1, is it true that G − v is graceful?" A yes would prove the Graceful Tree Conjecture through their embedding. **CLOSE.** U is stronger: it asks for G − v's labelling to come from some labelling of G by closing a gap. U implies the conjecture, which implies a yes here.
- **Broersma–Hoede 1999:** "every tree with a perfect matching is strongly graceful (α)" is equivalent to the conjecture. Wang–Yang–Hsu–Cheng give infinitely many equivalent versions. **Not related** to leaf insertion.
- **0-rotatable or k-ubiquitous:** fails (Van Bussel's D′; Anick's families). U is weaker: a vertex that carries 0 or m always admits insertion with the new top label.
- **Yao et al.:** every tree is k-graceful for some k > 1 (open). **Unrelated.**
- **Every tree has an α-labelling:** false (from memory: Rosa 1967; the survey only says α-graphs are bipartite). **Unrelated.**
- **Superdock Cor. 5.10** (read): for any tree T and vertex v there is N such that attaching k ≥ N leaves at v gives a graceful tree. **CLOSE.** It adds many leaves and says nothing about removable labels; U adds one leaf.
- **Ringel–Lladó–Serra:** some vertex plus m leaves gives a bigraceful tree. **CLOSE** in form only; it is a different labelling.
- **Arnold–Vitor 2026:** in the survey; see item 2.

**4. Counterexample-style obstructions: NOT FOUND.**
- If w carries 0 or m, insertion at w is trivially possible (new top label, the folklore end case). So U can fail only at a vertex that can carry neither 0 nor m.
- If Van Bussel's conjecture holds, those vertices are exactly the D′ "stingers". This is an Observation on all trees to 15 vertices (the notebook's zero/REPORT; Arnold–Vitor), and on tailless scorpions to 50 nodes (Arnold–Vitor).
- So a counterexample to U would most likely be some D′(a,b,L) end vertex whose arithmetic blocks every gap, not only gap 0. The MathWorld computation covers every such pair up to order 22, and I found no published analysis of larger ones.
- No parity obstruction is known. From memory: Rosa's parity condition applies to Eulerian graphs and is vacuous for trees. Vietri's counting conditions (Util. Math. 89 (2012)) were not opened, and the survey does not mention leaves in connection with them.
- The only known arithmetic exclusions for a prescribed label are Cattell's path exception, Van Bussel's diameter-4 criterion and Anick's k-families. Each forbids one label at one vertex. None forbids every gap position, and U needs only one.
- **Suggested next step:** an exact check of U at D′(a,b,L) ends past order 22, using the divisor rule. This is the only place a failure seems structurally possible.

### Searches run (web search; generic terms only)
1. Van Bussel "0-centred and 0-ubiquitously graceful trees"
2. graceful tree add pendant vertex any vertex graceful labeling extended "every vertex" tree conjecture
3. "0-rotatable" graceful tree
4. "ubiquitously graceful" tree
5. graceful labeling tree "adding a leaf" OR "attaching a leaf" every vertex inductive graceful tree conjecture equivalent (extended mode)
6. Gallian dynamic survey graph labeling pdf DS6
7. "0-centred and 0-ubiquitously graceful trees" sciencedirect
8. Anick "Counting graceful labelings of trees" k-ubiquitously graceful families
9. graceful tree leaf deletion "G - v is graceful" Sethuraman Ragukumar question pendant vertex removal
10. "Polynomial Thresholds for Graceful Leaf Extensions of Arbitrary Trees" (no hit)
11. graceful labeling "gap" insert new leaf root "one-step extension" rooted tree graceful
12. "k-rotatable" OR "k-ubiquitous" graceful tree label vertex every vertex
13. Luiz Campos Richter "0-rotatable graceful caterpillars" conjecture
14. Anick graceful labelings trees "ubiquitously" scorpion caterpillar … arXiv
15. Vietri "Necessary conditions on graceful labels" trees
16. "graceful" tree labeling "extendable" new pendant edge at prescribed vertex shift labels
17. Crossref title lookups for Van Bussel 2004 and Anick 2016

### Pages and files opened
- **Read:**
  - mathworld.wolfram.com/GracefulTreeConjecture.html (full text, with references)
  - mathworld.wolfram.com/GracefulTreeTheorem.html (a redirect stub)
  - Gallian DS6, 29th ed., combinatorics.org/ojs/index.php/eljc/article/download/DS6/pdf/ (§2.1, §3.1 opening, §3.4, intro p. 5, reference entries)
  - arXiv:1403.1564 (Superdock thesis: §2.1, §2.8, §5.2, references)
  - arXiv:2312.16235 (Rofa: abstract, introduction, conjectures)
  - iiardjournals.org Arnold & Vitor PDF (abstract, §2, §6, references)
  - api.elsevier.com metadata for doi 10.1016/S0012-365X(03)00152-3 (open-archive flag only)
- **Not read:**
  - ScienceDirect for Van Bussel 2004 (403)
  - mathweb.ucsd.edu/~fan/…/fc22rotatable.pdf (Chung–Hwang; scanned, OCR did not finish)
  - core.ac.uk/download/54304408.pdf (Vietri; 403)
  - Anick 2016 (no open copy found)
  - Cattell 2007 and Rosa 1977 (not opened)
  - Younso's "Polynomial Thresholds for Graceful Leaf Extensions" (listed on MathWorld, hexagonmath.org/2611.01141v1, not opened). Per MathWorld it is about adding many prescribed leaves at each vertex once the tree has ≥ 3955201·n⁷ edges, not one removable leaf.
