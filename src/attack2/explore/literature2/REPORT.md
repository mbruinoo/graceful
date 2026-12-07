<!-- Helper hand-back, saved verbatim by the coordinator. -->

Literature search 2: blocks at the vertex labelled 0, punctured windows, one-gap moves, growth

Searched 7 Dec 2026. Queries used only mathematical terms and published authors' names.

## Summary

| | Verdict | Closest published statement |
|---|---|---|
| R1 | Partly known | Same framework in Superdock 2014 (Def. 5.3, Lemma 5.4, Thm 5.1). The m = 0 case is Bahls–Lake–Wertheim 2010. Jin et al. 1993 Thm 21/22 may give T + an even number of P3s at the 0-vertex, but I could not read it. |
| R2 | Not found | Only the m = 0 case: BLW 2010, odd number of legs with lengths in {2,3}, centre labelled 0. |
| R3 | Not found | Only the m = 0 case: BLW 2010, odd number of legs with lengths in {4,5}. |
| R4 | Not found | It is the same as an *additive permutation* of [−m,m] with π(0)=0 (Abrham–Kotzig 1981; Donovan–Grannell 2018; OEIS A002047). The counts with π(0)=0 are not in OEIS. |
| R5 | Not found | Only the m = 0 case: Shan–Zhong 2026, Thm 4. A "leaves at the 0-vertex" threshold appears in Superdock 2014, Cor. 5.10. |
| R6 | Partly known | The case where every edge crosses the cut is Huang–Kotzig–Rosa 1982 (α-labelling, shift the upper part). Shan–Zhong 2026 Thm 2 is another shift-and-attach move. The parity-cut and clean-cut conditions were not found. |
| R7 | Not found | Dagal–Hugo 2021 (different operations, no counts). Leaf-at-0 and "complement, then leaf" steps are folklore (Edwards–Howard 2006; Jampachon et al. 2014, Lemma 2.2). |

Main findings:
1. **Superdock (2014) already has the "top block" idea at offset 0.** A labelling whose vertex-label set equals its edge-label set plus {0} is his *consistent range-relaxed graceful labelling*. His Theorem 5.1 builds spider legs at the vertex labelled 0 with labels 2^j(2i−1), so lengths decrease outward and the length set equals the label set. Our top block at offset m is the same object with label set {0} ∪ [m+1, m+N]. Cite it next to R1–R5.
2. **R4 has a clean reformulation in known language, but I found no instance of it.** It is an additive permutation fixing 0, which is the same as a Z-transversal of the addition table of Z_{2m+1} through the centre cell. In Nordh's terms it is a permutation of [1, 2m+1] with displacement set exactly [−m, m] whose 0-displacement sits at the centre.
3. **One possibly prior result I could not read:** Jin, Liu, Lee, Liu, Lu, Zhang, *The joint sum of graceful trees* (1993). Edwards–Howard quote its Thm 21/22: for graceful T and R, joining the 0-labelled vertices of T and 2μ copies of R gives a graceful tree. If R = K2 and the joins form a star at T's 0-vertex, that is "T + any even number of pendant P3s at the 0-vertex". This would partly overlap R1, with no threshold. I could not check this reading; it needs the paper.

---

## R1. T graceful with m edges, plus k ≥ 2m+1 pendant P3s (also odd k ≥ 2m+1 pendant P4s) at the 0-vertex

**Verdict: Partly known.** The framework and the m = 0 case are in print. The statement for general T, with the threshold k ≥ 2m+1, was not found.

- **M. Superdock, *The Graceful Tree Conjecture: a class of graceful diameter-6 trees*, senior thesis, Princeton 2013; arXiv:1403.1564 (2014). https://arxiv.org/abs/1403.1564 . Read, §5.1–5.2.**
  - Def. 5.3: a *consistent range-relaxed graceful labelling* has V_f = E_f ∪ {0}.
  - Lemma 5.4: if T has such a labelling with f(v) = 0, then attaching enough leaves at v gives a graceful tree.
  - Thm 5.9 / Cor. 5.10: every tree has such a labelling at every vertex. So attaching sufficiently many leaves at any vertex of any tree gives a graceful tree.
  - Thm 5.1: a spider with leg lengths m_i ≤ max(1, log2(n/(2i−1)+1)) is labelled with the centre at 0 and legs 2^{m_i−1}(2i−1), …, 2(2i−1), (2i−1). Each leg's edge labels equal its vertex labels.
  - *How it differs:* this is the same "label set = length set" block, but at offset 0, with leaves or doubling legs. It does not cover legs of length 2 or 3 at offset m, and it has no linear threshold.
- **P. Bahls, S. Lake, A. Wertheim, *Gracefulness of families of spiders*, Involve 3(3) (2010) 241–247, doi:10.2140/involve.2010.3.241, https://msp.org/involve/2010/3-3/involve-v3-n3-p01-p.pdf . Read in full.** Proof of Thm 1, l odd: the labelling φ has φ(v*) = 0 for any spider with an odd number l of legs, all of lengths in {m, m+1}. Thm 2 covers even l, but does not keep the centre at 0. The authors say Thm 1 follows from Poljak–Šúra 1982.
  - *How it differs:* this gives R1 and R2 only for m = 0 (T a single vertex) and odd k, legs of length 2 and/or 3.
- **T. Niu, *Graceful labelings of spiders with three-edge legs and pendant leaves at the center*, arXiv:2605.02303 (withdrawn v2). Read the abstract page only.** S(k,3) with centre 0, plus leaves at 0. Per the reviewer note it duplicates BLW Thm 1 plus a routine pendant lemma.
- **D. J. Jin, S. Z. Liu, S. H. Lee, H. L. Liu, X. G. Lu, D. Zhang, *The joint sum of graceful trees*, Comput. Math. Appl. 26(10) (1993) 83–87, doi:10.1016/0898-1221(93)90027-S. NOT read** (403 errors). Known to me only from Edwards–Howard 2006, Thm 21–23 (read):
  - Thm 21: "Let T and R be two graceful trees. Then the joint sum ⟨T+2R⟩ by joining the vertices with the graceful label 0 is also graceful."
  - Thm 22: ⟨λT + 2μR⟩ is graceful.
  - Thm 23: joining the 0-vertex of T to a "joint vertex" of a glue tree R* (a graceful labelling that is an α-type split) gives a graceful tree.
  - *How it may differ:* with R = K2 this may give T + 2μ pendant P3s at the 0-vertex for every μ, which would cover even k with no threshold. The exact join pattern and whether T's labelling is kept could not be checked.
- **C. Barrientos, S. Minion, *New advances in Kotzig's conjecture*, Fundam. J. Math. Appl. 2(2) (2019) 186–194, doi:10.33401/fujma.563563** (already read by you; quoted from Gallian DS6, p. 70). If T is graceful of size n and 2k ≥ n+1, then attaching a P3 to k distinct vertices of T gives a tree with a **ρ-labelling**.
  - *How it differs:* ρ-labelling, not graceful, and the P3s go to distinct vertices. It is the only other "linear threshold in |E(T)|" statement I found.
- **Huang–Kotzig–Rosa 1982, Thm (as Superdock Thm 2.34 / Shan–Zhong Lemma 1).** If H has an α-labelling with v at 0 (or α) and T has a graceful labelling with u at 0, then identifying u and v gives a graceful tree.
  - *Why it does not give R1:* I checked by exhaustive search (my own script) that the spider with k ≥ 2 legs of length 2 has **no α-labelling with the centre at 0 or at α**, for k ≤ 7. For k = 2 this is Cattell's P5 exception. So HKR does not apply to a bundle of P3s.

## R2. Mixed P3/P4 legs with a+b = 2m+1; one P3 plus even b ≥ 2m P4s

**Verdict: Not found.**

- The only statement of this shape found is BLW 2010 for m = 0: any odd number of legs with lengths in {m', m'+1}, centre 0.
- Jampachon et al. 2014 and Saengsura–Poomsa-ard 2025 study other spider families.

## R3. 2m+2 or 2m+3 pendant paths of length 4 (or 5) at the 0-vertex

**Verdict: Not found.**

- For m = 0, BLW 2010 gives an odd number of legs of length 4 or 5 with centre 0.
- Shiue–Lu (quoted in Gallian DS6): K_{1,k} with every edge replaced by a P4 has an α-labelling iff k ≤ 4. So HKR gluing does not give the general case.
- Shan–Zhong 2026 Thm 2 attaches **one** path P_n at u when f(u) + ⌊n/2⌋ + 1 ≤ n and n ≢ 1 (mod 4). This gives one long leg at a 0-vertex, not 2m+2 short ones.

## R4. Punctured window: permutation ψ of S = [−m,m]∖{0} with {ψ(x) − x} = S

**Verdict: Not found as stated. Equivalent to a sub-case of a well-studied object.**

Reformulation (my own one-line argument). Extend ψ by ψ(0) = 0 and set π(x) = ψ(x) − x. Then π is a permutation of [−m, m], and x + π(x) = ψ(x) is again a permutation. So π is an **additive permutation** of [−m, m] in the Abrham–Kotzig sense, with π(0) = 0. The converse also holds.

Equivalent forms:
- a Z-transversal of the addition table of Z_{2m+1} (Cavenagh–Wanless) that passes through the cell (0,0);
- a 3 × (2m+1) zero-sum array (OEIS A002047) containing the column (0,0,0);
- a permutation of [1, 2m+1] with displacement multiset exactly {−m, …, m} whose fixed point is m+1 (Nordh's displacement patterns).

Sources:
- **D. M. Donovan, M. J. Grannell, *On the number of additive permutations and Skolem-type sequences*, Ars Math. Contemp. 14(2) (2018) 415–432, doi:10.26493/1855-3974.1098.ca0, https://amc-journal.eu/index.php/amc/article/view/1098/1170 . Read §1–2.**
  - Defines additive permutations on [−t, t] and the Z-transversal and zero-sum equivalence. Proves count > 3.246^{2t+1} for large t.
  - Notes z_{2t+1} also counts extremal Langford sequences with defect t+1.
  - *How it differs:* no condition π(0) = 0 or puncture appears in the parts I read.
- **J. Abrham, A. Kotzig, *Skolem sequences and additive permutations*, Discrete Math. 37 (1981) 143–146, doi:10.1016/0012-365X(81)90214-4. NOT read.**
- **A. Kotzig, J. Laufer, *When are permutations additive?*, Amer. Math. Monthly 85 (1978)** (cited on A002047 for "σ-permutations"). NOT read.
- **G. Nordh, *Perfect Skolem sets*, arXiv:math/0506155 (2005); published Discrete Math. (2008). Read §4.2.**
  - Thm 15 / Cor. 17: a permutation of S_n with distinct displacements a_1 > … > a_n exists iff {a_i + n} is a perfect extremal Skolem set.
  - Table 3 counts permutations with all displacements distinct, for n ≤ 13.
  - *How it differs:* there is no condition on where the 0-displacement sits.
- **OEIS A002047** (https://oeis.org/A002047, read): 1, 2, 6, 28, 244, 2544, 35600, 659632, …
  - My exhaustive count of additive permutations of [−m, m] with π(0) = 0, for m = 1..7: **0, 0, 4, 12, 48, 944, 14832**. The same script reproduces A002047's 2, 6, 28, 244, 2544, 35600, 659632.
  - OEIS search for "4,12,48,944,14832" and for "2,6,24,472,7416" (halved): **no match**.
  - This count comes from a computer search (script in my scratchpad, not committed). It is not a published number.
- Not checked in depth: orthomorphisms and complete mappings of Z_n. These are cyclic analogues; the integer, non-wrapping condition is what makes R4 the additive-permutation problem. "Graceful permutations" (|π(i+1) − π(i)| distinct) are a different object.

## R5. a leaves and b pendant P3s at the 0-vertex: block exists iff 2a+b ≥ 2m+1 (b odd) / 2m+2 (b even)

**Verdict: Not found.**

- **S. Shan, Y. Zhong, *Graceful labeling of two families of spiders*, arXiv:2605.14295; Graphs Combin. 42(5) (2026). Read §1 and the start of §3.**
  - Thm 4: a spider with one leg of arbitrary length and all other legs of length ≤ 2 has a graceful labelling with the centre at 0.
  - The proof first reduces to legs of length 2, adding leaves at 0 with labels |E| + i, then interleaves the long leg.
  - *How it differs:* with no long leg this is exactly R5 at m = 0, and it is consistent with R5. With a long leg, T = path, but the path's labels are rearranged rather than kept on [0, m]. So it is not a block result.
- Superdock 2014 Cor. 5.10 (leaves only, sufficiently many, at any vertex of any tree): a threshold result for leaves, with no explicit bound and no P3s.
- Side note: with b = 0, leaves labelled m+1, …, m+a always form a block, so R5's "iff" presumably assumes b ≥ 1. Worth checking how R5 is worded.

## R6. One-gap move (shift labels ≥ p up by 2k, hang k P3s at u)

**Verdict: Partly known.** The case where every edge crosses the cut is classical. Parity cut and clean cut were not found.

- **Huang, Kotzig, Rosa, *Further results on tree labellings*, Util. Math. 21 (1982) 31–48** (already read by you; also read as reproduced in Superdock Thm 2.33–2.34 and Shan–Zhong Lemma 1).
  - Take an α-labelling of G with boundary (critical) value α and u labelled α. Shift the labels above α up by |E(H)|, then put H (graceful, with v at 0) into the gap starting at α.
  - *How it differs:* this is R6's move with cut at α where **every** edge crosses, which is the clean cut with t = 0. H is any graceful tree with its 0 at u. R6's clean cut with t > 0 lets the short lengths stay on one side. The parity cut lets u sit at distance 2e−1 or 2e from the gap.
- **Shan–Zhong 2026, Thm 2 (read).** Given a graceful G and u with f(u) + ⌊n/2⌋ + 1 ≤ n, n ≢ 1 (mod 4), shift all labels of G by ⌊n/2⌋ and attach P_n at u (uses Cattell's labellings of paths).
  - *How it differs:* a whole-tree shift into the middle of a path labelling, not a gap at a cut p.
- **P. Hrnčiar, A. Haviar, *All trees of diameter five are graceful*, Discrete Math. 233 (2001) 133–150** (transfer lemmas read via Superdock Lemmas 2.44, 2.46 and Defs 2.47–2.48).
  - Moves leaves or branches from u to v when f(u1) + f(u2) = f(u) + f(v). Also their Lemma 4 (via Edwards–Howard): a caterpillar at a vertex labelled 0 or n.
  - *How it differs:* labels are not shifted; edges are re-hung.
- **Eshghi, holey α-labelling** (Gallian DS6, p. 70): an α-type labelling whose edge labels miss one value k. Not read; may be related to labellings with a gap.
- **Barrientos–Minion** (Gallian DS6, p. 57): G ∪ P_m is graceful if G has an α-labelling that does not use λ+2 (λ = boundary value). They also study α-labellings of T_{v+2} and T_{v+4} with v labelled λ−1, … . These are gap and boundary-value conditions in the same spirit. Not read in the original.
- Also scanned in Gallian DS6 and Edwards–Howard: Koh–Rogers–Tan Δ-construction and "attachment construction", Stanton–Zarnke, Burzio–Ferrarese, Mavronicolas–Michael "gracefully consistent" trees, Wu ⊕_w constructions. All combine copies or use α-type splits; none matches the parity-cut or clean-cut conditions.
- **I. N. Suparta, I. D. M. A. Ariawan, *Expanding graceful trees*, EJGTA 8(2) (2020) 217–232, https://www.ejgta.org/index.php/ejgta/article/view/936 . Skimmed** (theorem list): interlaced-tree (Koh–Rogers–Tan) expansions. Not a gap move.

## R7. Reachability by leaf insertion (shift larger labels by one) and P3 insertion

**Verdict: Not found.**

- **K. A. Dagal, K. K. Hugo, *Propagating graceful graphs and trees*, arXiv:2105.01514 (2021). Read in full.**
  - Alg. 2.1 inserts a new length-1 diagonal: every old edge length grows by 1 and one new edge of length 1 is added. Thm 2.2 says all graceful graphs arise this way, but the intermediate objects need not be trees.
  - Alg. 3.1 adds a leaf anywhere and relabels; it generates all trees, but not gracefully.
  - No counts.
  - *How it differs:* neither operation is our leaf or P3 insertion that keeps every step graceful.
- **Edwards & Howard, *A survey of graceful trees*, Atlantic Electron. J. Math. 1 (2006) 5–30, http://euclid.trentu.ca/aejm/V1N1/Edwards.v1n1.pdf . Read the relevant sections.** The iterated "complement f ↦ n − f, then add a leaf labelled n+1 at the 0-vertex" construction (p. 19–20).
- **Jampachon, Nakprasit, Poomsa-ard 2014, Lemma 2.2 (read).** If the leaf of the length-k leg is labelled 0, the leg can be extended to any p ≥ k by repeating "leaf at 0 with the new top label, then complement".
- **prideout.net "Graceful graph moves" (blog, read via summary):** "extreme sprout" (leaf at the 0-vertex with label q+1; or shift all labels by 1 and hang a 0-leaf on the q-vertex) plus the HH transfers.
  - *How it differs:* our leaf insertion at threshold 0 or q is exactly this; general thresholds are not covered.
- Not found: any count of trees reachable from K2 by these moves.

## Wanted paper: Jampachon, Nakprasit, Poomsa-ard (found and read)

**P. Jampachon, K. Nakprasit, T. Poomsa-ard, *Graceful labeling of some classes of spider graphs with three legs greater than one*, Thai J. Math. 12(3) (2014) 621–630. Read in full.** Article page: https://thaijmath.com/index.php/thaijmath/article/view/477 ; PDF at https://thaijmath.com/index.php/thaijmath/article/download/477/473 (the old in.cmu.ac.th URL given in Gallian returns 404).

- S_n(k,l,m) is a spider with n legs, all of length 1 except three of lengths k, l, m.
- Lemma 2.2: if S_n(k,l,m) has a graceful labelling with the leaf of the k-leg at 0, then S_n(p,l,m) is graceful for all p ≥ k (extend at 0, complement, repeat).
- Thm 2.3: spiders with at most two legs longer than 1 are graceful.
- Thm 3.2: S_n(m, m+2, l), l ≥ m+1.
- Thm 3.6: S_n(k,l,m) with 1 < m ≤ k ≤ l, for n "large enough".
- *Relevance:* uses many leaves at the centre, plus a 0 at a leg end to grow legs. No "block at the 0-vertex" statement.

## Searches run (all by mathematical terms or published authors)

- graceful tree attaching pendant paths of length 2 to vertex labelled 0 / "vertex labeled 0" "paths of length two"
- "graceful" "pendant paths" length 2 attached arbitrary graceful tree; "sufficiently many" pendant leaves graceful
- Jampachon Nakprasit Poomsa-ard (several variants; found via Gallian DS6 ref [1568])
- Panpa Poomsa-ard spiders; Bahls Lake Wertheim; Van Bussel 0-centred / relaxed; Hrnčiar Haviar transfers; Superdock diameter-6
- Barrientos Minion Kotzig's conjecture; joint sum of graceful trees (Jin et al.)
- Gallian dynamic survey DS6: downloaded the **29th edition, 6 Nov 2026** (https://www.combinatorics.org/ds6). Grepped §2.1 and the α-labelling section for: pendant, attach, labeled 0, spider, P3, subdivision, identif, holey, boundary value, gap.
- additive permutations [−t,t] Abrham; permutation σ(x)−x bijective, Skolem/hooked; "distinct displacements" permutation; OEIS A002047 and value searches
- leaf insertion shifting labels / graceful tree reachability; Dagal Hugo; growing graceful trees (Gnang–Wass arXiv:1808.05551: abstract only; determinantal enumeration, not growth moves)
- Crossref lookups for the DOIs listed below

Also seen but judged irrelevant after reading: Letzter–Pokrovskiy–Williams, *On the gracesize of trees*, arXiv:2511.11331 (abstract); Mishra–Panigrahi, graceful lobsters, Math. Bohem. 135 (2010) (first page); Cavalier, USC MS thesis 2009 (grep).

## COULD NOT ACCESS

- **The joint sum of graceful trees**
  - Jin, Liu, Lee, Liu, Lu, Zhang, Comput. Math. Appl. 26(10) (1993) 83–87.
  - DOI 10.1016/0898-1221(93)90027-S. It resolves to linkinghub.elsevier.com; ScienceDirect and core.ac.uk/download/pdf/82770208.pdf both returned 403.
  - **Highest priority.** Thm 21/22 (per Edwards–Howard) may give T + 2μ pendant P3s at the 0-vertex for every μ: an even-k version of R1 with no threshold.
- **The radical product of graceful trees**
  - Liu, Jin, Lee, Liu, Lu, Zhang, Comput. Math. Appl. 26(10) (1993) 89–93.
  - DOI 10.1016/0898-1221(93)90028-T (found via Crossref, not opened; same publisher block expected).
  - Relevant for "glue trees" and gluing at a root labelled 0.
- **Skolem sequences and additive permutations**
  - Abrham, Kotzig, Discrete Math. 37 (1981) 143–146.
  - DOI 10.1016/0012-365X(81)90214-4 (Crossref). ScienceDirect blocked (403).
  - May treat additive permutations with prescribed values such as π(0)=0, which bears on R4.
- **When are permutations additive?**
  - Kotzig, Laufer, Amer. Math. Monthly 85 (1978).
  - DOI not verified; not found open.
  - "σ-permutations"; may characterise R4.
- **0-Centred and 0-ubiquitously graceful trees**
  - F. Van Bussel, Discrete Math. 277 (2004) 193–218.
  - DOI 10.1016/S0012-365X(03)00152-3 (Crossref). Elsevier; known only via Superdock Thm 2.53–2.57.
  - Says which trees can take label 0 at the centre, which is the precondition for hanging blocks.
- **Two theorems on graceful trees**
  - Koh, Rogers, Tan, Discrete Math. 25 (1979).
  - DOI 10.1016/0012-365X(79)90016-5 (Crossref). Elsevier, not opened.
  - Classical attachment constructions (R6).
- **Further results on tree labellings**
  - Huang, Kotzig, Rosa, Util. Math. 21 (1982).
  - No DOI and not online; you already have it.
- **Graceful graphs with pendant edges**
  - C. Barrientos, Australas. J. Combin. 33 (2005) 99–107.
  - https://ajc.maths.uq.edu.au/pdf/33/ajc_v33_p099.pdf downloads (HTTP 200), but pdftotext output is unreadable (font encoding).
  - Pendant-edge constructions, possibly for graphs only.
- **Common techniques in graceful tree labeling with a new computational approach**
  - M. Guyer, MS thesis, Duquesne Univ., 2016. Record https://dsc.duq.edu/etd/609 verified via search.
  - The PDF returned 403; a second download attempt was refused by this session's permission system.
  - A method for trees with sufficiently many leaves: a threshold analogue.
- **D. Morgan, MUN thesis on graceful labellings (year not verified)**
  - https://research.library.mun.ca/1278/1/Morgan_David.pdf redirects to memorial.scholaris.ca, which returned 403.
  - A search snippet says it builds graceful trees by attaching P3s to the vertices of a caterpillar.
- **Exponential lower bounds for the number of Skolem and extremal Langford sequences**
  - J. Abrham, Ars Combin. 22 (1986) 187–198. No DOI; not online.
  - Additive-permutation constructions (R4).
- **Every spider with at most six legs is graceful**
  - K. Rhys, preprint, https://zenodo.org/records/22837484 (from Gallian; not opened).
  - Recent spider labelling techniques, possibly with centre-0 variants.
- **Niu, arXiv:2605.02303**
  - The abstract page was read; the PDF download returned HTML (the paper is withdrawn).
  - A duplicate of BLW Thm 1 plus the pendant lemma.

## What was read versus inferred

- **Read (full text or the relevant sections):**
  - Shan–Zhong arXiv:2605.14295 (§1, the theorems, start of §3)
  - Bahls–Lake–Wertheim 2010 (full)
  - Jampachon–Nakprasit–Poomsa-ard 2014 (full)
  - Superdock arXiv:1403.1564 (Ch. 2 §2.4–2.8, §5.1–5.2)
  - Edwards–Howard 2006 (sections on Cahit, Hrnčiar–Haviar, Stanton–Zarnke, Jin et al.)
  - Gallian DS6, 29th ed. (§2.1 trees; α-labelling constructions pp. 56–61; ρ-labelling p. 70)
  - Donovan–Grannell 2018 (§1–2)
  - Nordh arXiv:math/0506155 (§4.2)
  - Dagal–Hugo arXiv:2105.01514 (full)
  - Suparta–Ariawan 2020 (theorem list)
  - OEIS A002047
- **From abstracts or survey entries only:** Jin et al. 1993 (via Edwards–Howard); Barrientos–Minion 2019 ρ result (via Gallian); Eshghi holey α; Shiue–Lu; Koh–Rogers–Tan; Mavronicolas–Michael; Wu; Gnang–Wass; Letzter–Pokrovskiy–Williams; Van Bussel 2004 (via Superdock).
- **Computed by me, not from the literature:**
  - The non-existence of α-labellings with the centre at 0 or α for spiders S(2^k), k = 2..7.
  - The counts 0, 0, 4, 12, 48, 944, 14832 of additive permutations with π(0)=0, m = 1..7.
  - Both came from short brute-force Python scripts in my scratchpad; neither is in the repo.

Nothing was committed and no repository files were edited. Downloaded papers and the scripts are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/ (subfolders dl1–dl10, gallian, code).
