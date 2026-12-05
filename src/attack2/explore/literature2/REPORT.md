<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Literature check 2: Skolem sequences and growth placements of S(J,2,M) (5 Dec 2026)

Nothing was committed and no existing repo file was edited. New code is in `/home/user/graceful/src/attack2/explore/literature2/` (all of `src/attack2/` is gitignored). Downloads are in the scratchpad, one new directory each: `morgan3/`, `mr1/`, `blw/`, `ok3/`, `vb2/`. Earlier downloads in `dl/` were reused.

## Verdict per README §20 result

**None of the §20 results appears in print as a growth (edge-search) placement.** The closest source is Morgan (MSc thesis 2001; Morgan–Rees, JCMCC 44 (2003) 47–63). I opened and re-implemented it. Morgan uses the same basic move as Thm 20.1: the Skolem pairs are the shortest edges (lengths 1..n), and longer edges are added above them. But he applies it to a different class of trees, and his trees are never S(J,2,M) for J ≥ 3.

| README result | Verdict |
|---|---|
| Thm 20.1 (oriented Skolem → growth placement of S(J,2,M)) | **Not found.** Same basic move as Morgan, different trees. The two sequences printed for J = 4, 5 are exactly Skolem's own small sequences reversed: (1,1,4,2,3,2,4,3) and (1,1,5,2,4,2,3,5,4,3), as quoted in Morgan's thesis p. 10. |
| Prop 20.2 (layered ⇒ J ≡ 0,1 mod 4) | Not found. It is a parity count in the style of Skolem's necessity proof. |
| Thm 20.3, Lemma 20.4, Cor 20.5 | Not found as growth placements. Graceful and centre-0 labellings of these trees are Classical (previous report). |
| Thm 20.6, 20.7, 20.8 (hub-set rule, explicit families) | **Not found.** The leaf pairing of 20.6 is a Skolem sequence, i.e. a Skolem-graceful labelling of J·K₂ (Gallian §3.5). The slot pairing has no counterpart in anything I read. Our family sequences are **different** from Skolem's (details under Q3). |
| Lemma 20.10, Thm 20.11 (hooked, M = 1) | **Not found.** The leaf pairing is a hooked Skolem sequence. Ours **differ** from O'Keefe's 1961 sequences. |
| Cor 20.9 / 20.12 (equal-leg spiders, legs of length 3, centre 0) | Graceful with centre 0: **Classical** (Bahls–Lake–Wertheim 2010 Thm 1; Poljak–Šura 1982 as they cite; Rofa). The BLW labelling **fails** the growth property (tested). Growth property: **not found.** |

**New Observation (Q3), worth recording.** The classical sequences can be used directly in our rules, with a suitable choice of hub ends and slot pairing:
- Skolem's 1957 sequences in Thm 20.6;
- O'Keefe's 1961 hooked sequences in Lemma 20.10.

This was found by search for every J = 4..18 (J ≠ 6). Each resulting tree was checked to be a growth placement of S(J,2,1) with the centre at 0. No general rule for choosing hubs is known. If one existed, it would give a second, more classical proof of the M = 1 case.

## Sources

### Q1. Skolem sequences used to label trees

**Morgan, D., "Gracefully labelled trees from Skolem and related sequences", MSc thesis, Memorial University of Newfoundland, June 2001. OPENED.**
- Link: https://memorial.scholaris.ca/bitstreams/27fe4ca3-1bc3-45dd-8aa4-62e9613a38fe/download (61-page microfilm scan; read as page images).
- Thm 1.9: "The existence of a Skolem sequence of order n implies the existence of a graceful tree on 2n vertices which exhibits a perfect matching or a matching on 2n − 2 vertices."
- Thm 1.19 is the hooked analogue (2n + 1 vertices).
- Method: vertices 0..2n−1; the Skolem pairs give a perfect matching with lengths 1..n. Lengths n+1..2n−1 are added as "maximal connections": edge {0,i} if i > n, otherwise {i, 2n−1}. Which vertices get one is decided by tracing secondary orbits.
- Shape of the output trees, as Morgan states it: "In the case where there is a perfect matching, the tree obtained is always a 2-star, having central vertex 0, with the following graphs attached. A P1, by identifying one of its vertices with 0. A 2-star, by identifying its central vertex with 2n − 1, which is adjacent to 0."
  - In the 2n − 2 case the shape is a double 2-star plus a P1 and a P2 attached at n + l.
  - The hooked case is analogous: either two P1's at 0, or a P1 at 2n − 1 − l.
- §3 (pp. 29–32) gives explicit families for orders 4k (k ≥ 3) and 4k+1 (k ≥ 4): "a 2-star … onto which are attached four additional graphs".
- §3 of Ch. 3 lists the results; Ch. 2 is about lobsters via periodic odd sequences. Nothing on banana trees, symmetrical trees or spiders.

Re-implementation and tests:
- `morgan.py`: the Thm 1.9 algorithm (Skolem case). It reproduces the thesis example of Fig. 1.6 edge for edge.
  - Over all Skolem sequences of order n = 4, 5, 8, 9: every output is a graceful tree (10/10 at n = 5; 2656/2656 at n = 9).
  - **Perfect-matching case: always growth from root 0.** Counts: 6, 10, 432, 2264 at n = 4, 5, 8, 9.
  - Reason (an argument, not only the check): every long edge is at 0 or 2n−1, the edge {0, 2n−1} is the longest, and the Skolem edges (length ≤ n) hang below.
  - **2n − 2 case: not always growth.** n = 8: 32 of 72 trees have a growth root; n = 9: 136 of 392.
  - Counterexample: Morgan's own Fig. 1.6 tree has the path 13–8–12–0 with lengths 5, 4, 12.
  - Hooked case: not re-implemented. The perfect-matching shape is decreasing from root 0 by the same argument (taken from Morgan's shape description).
- `morgan_families.py`: the §3.1 and §3.2 tables as typed. Graceful for k = 3..39 and k = 4..39. **No root satisfies Horton's condition** for any k. Example (k = 6): path 47–18–3–28 has lengths 29, 15, 25.
- **Morgan's trees are never S(J,2,M) with J ≥ 3.**
  - Morgan needs a matching on at least 2n − 2 of the vertices. S(J,2,M) has matching number J+1, which forces J·M ≤ 3 (Skolem case) or J·M ≤ 4 (hooked case).
  - That leaves only S(3,2,1): no Skolem output at n = 5 is a 3-leg spider (computed).
  - And S(4,2,1): in both hooked shapes the vertex carrying a pendant P1 has degree ≥ 3, so it would be a spider centre with a leg of length 1. Not a spider with legs of length 3.
- Side finding for Q4: Morgan's perfect-matching trees ("double 2-stars", not caterpillars) are a published infinite family whose published labellings satisfy Horton's condition. Morgan does not mention this.

**Morgan & Rees, "Using Skolem and Hooked-Skolem sequences to generate graceful trees", JCMCC 44 (2003) 47–63. OPENED.**
- Link: https://combinatorialpress.com/article/jcmcc/Volume%20044/vol-044-paper%205.pdf
- The same algorithm and theorems as thesis Ch. 1 §§1–2.
- Abstract: "a Skolem sequence of order n ≡ 0,1 (mod 4) implies the existence of a graceful tree on 2n vertices which exhibits a perfect matching or a matching on 2n−2 vertices …"
- Intro: "All graphs that will be generated in this paper will be lobsters."
- Gallian (29th ed.) also says they "generate classes of graceful lobsters".

**Morgan, "Gracefully labeled trees from Skolem sequences", Congr. Numer. 142 (2000) 41–48. NOT ACCESSIBLE.** Probably thesis §3.

**Morgan, "All lobsters with perfect matchings are graceful", ENDM 11 (2002). SECONDARY** (thesis Ch. 2 abstract; Gallian). It uses periodic odd sequences and is not relevant, since S(J,2,M) is not a lobster.

**Hajnal & Nagy, "Simply sequentially additive labelings of 2-regular graphs", Discrete Math. 310 (2010) 922–928, doi:10.1016/j.disc.2009.10.010. NOT ACCESSIBLE** (403; a second download attempt was refused by this session's permission check).
- A search snippet attributes to it: "Label the i-th son of the root by a_i+b_i and its sons by a_i and b_i to get an ordered graceful labeling."
- That is Skolem's triples (r, a_r+n, b_r+n), which O'Keefe 1961 p. 80 recalls (OPENED). Read as a tree, it gives a growth placement with the root at 0 of "root, n children, two leaves each" (S(n,1,2) in README notation) for n ≡ 0,1 (mod 4).
- I checked this construction from the classical sequences for n ≤ 41 (`skolem_triples.py`): graceful, with lengths decreasing from the root.
- This is the A = 1 analogue of Thm 20.1 and is essentially classical. Compare it with the repo's A = 1 theorem before claiming anything there.

**Nowakowski & Whitehead, "Ordered graceful labellings of the 2-star", Discrete Math. 233 (2001) 183–191. NOT ACCESSIBLE.** Per the Hajnal–Nagy search snippet, "ordered graceful" is Cahit's notion: every vertex has in-degree 0 or out-degree 0 when edges point from larger label to smaller (an α-type property). That is not the growth property.

**Francetić & Mendelsohn, "A survey of Skolem-type sequences and Rosa's use of them", Math. Slovaca (2009), doi:10.2478/s12175-008-0110-3. NOT ACCESSIBLE** (405).

### Q2. Spiders with equal legs

**Bahls, Lake & Wertheim, "Gracefulness of families of spiders", Involve 3 (2010) 241–247. OPENED.**
- Link: https://msp.org/involve/2010/3-3/involve-v3-n3-p01-p.pdf
- Thm 1: "Let T be a spider with l legs, each of which has length in {m, m+1} for some m ≥ 1. Then T is graceful." They note: "Theorem 1 is not a new result. It follows from [Poljak and Šura 1982]."
- The labelling has φ(v*) = 0 and "alternates between the highest and the lowest remaining unused labels, spiraling away from the center." Section 3 gives a family φ_d, one for each divisor d of m.
- `blw.py` implements their Thm 1 formulas (odd l, equal legs). Graceful for l = 3..25 (odd), m = 2, 3, 4. **Horton's condition fails at every root in all 36 cases.** Example: the centre edge 0–1 is followed by 1–20.

**Niu, arXiv:2605.02303 (withdrawn 14 May 2026). SECONDARY** (abstract page). "Spiders with three-edge legs and pendant leaves at the center"; the base case is the centre-0 labelling of S(k,3) "implicit in Bahls, Lake, and Wertheim". Withdrawn as a duplicate. Nothing on decreasing lengths.

**Rofa, arXiv:2611.29448. OPENED** (local copy). T(k,4) is 0-rotatable, and it states that Rofa proved regular spiders with legs of length ≤ 3 are 0-rotatable. So centre-0 labellings of S(J,2,1) are in print. Rofa's root labelling was already found not to be growth (previous report).

**Dumitru & Nacu, arXiv:2607.12597. OPENED.** Alternating-extreme walks on arms (0, n−1, 1, n−2, …, so lengths decrease along that one arm only), a self-matched packing theorem, and a six-arm reduction. No equal-leg growth result.

**Shan & Zhong, arXiv:2605.14295. OPENED** (abstract and theorem list). Two other spider families; centre labelled 0. Not ours.

**Van Bussel, "Relaxed graceful labellings of trees", EJC 9 (2002) R4. OPENED.** Nothing on spiders or 0-centred labellings. The 0-centred work is Van Bussel 2004, not re-opened.

**SECONDARY via Gallian 29th ed. §2.1:**
- Panpa–Poomsa-ard 2016 (at most four legs longer than 1, so J ≤ 4 only);
- Panpa–Imnang–Wasuanankul (five legs);
- Rhys (six legs);
- Huamaní–Bravo–Poma;
- Saengsura–Poomsa-ard 2025.

**NOT ACCESSIBLE:** Jampachon–Nakprasit–Poomsa-ard 2014 (citation not even located); Huang–Kotzig–Rosa 1982 (only as restated by Shan–Zhong).

### Q3. Our sequences against the classical ones

Script: `compare_classical.py`. Each sequence is compared as a set of pairs; the reversal x → 2J+1−x is also tried for Skolem sequences.

**Sources:**
- **O'Keefe, "Verification of a conjecture of Th. Skolem", Math. Scand. 9 (1961) 80–82. OPENED.**
  - Link: https://journals.msp.org/mscand/article/download/2721/2720/2752
  - Theorem: "For n ≡ 2 or 3 (mod 4), the numbers 1, 2, …, 2n−1, 2n+1 can be distributed into n disjoint pairs (a_r, b_r) such that b_r = a_r + r." Pair lists A–G for n = 4m+2 and n = 4m−1 were typed in and check as valid.
- **Skolem 1957: SECONDARY**, via Morgan thesis p. 10 ("constructions of Skolem's", orders 4k and 4k+1, plus the k = 1 sequences). Typed in; valid for every order tested.
- **Shalaby's Handbook chapter and Nordh's survey: NOT ACCESSIBLE** (not attempted after the primary sources opened). So "classical" here means Skolem 1957 and O'Keefe 1961 only.

**Results:**
- **20.8 Families 1 and 2 (J ≡ 0,1):** different from Skolem's sequences for every J from 5 to 41 (and from their reversals); J = 4 coincides with Skolem's k = 1 sequence. Family 1 (J ≡ 1) shares exactly (J−1)/2 pairs with Skolem's sequence reversed (4/9, …, 20/41). Family 2 shares at most J/4 pairs either way.
- **20.11 (hooked, J ≥ 7):** different from O'Keefe's sequence for every J tested. Pairs shared: 0 of J when J ≡ 2 (mod 8); otherwise at most 10/39.
- **20.8 Families 3 and 4** are not pairings (hub J+1 gets two first leaves), so they have no classical counterpart to compare.
- **Classical sequences inside our rules** (`classical_as_rule.py`, J = 4..18): as stated in the verdict, every classical sequence admits a hub choice with the forced sum (J² for Thm 20.6, J² − 2 for Lemma 20.10) and a slot pairing. Each resulting S(J,2,1) passed the definition check with growth from 0. This is an Observation, not a theorem.

### Q4. Edge-search property for families beyond caterpillars

- Nothing found after Horton 2003 / Brankovic–Reynolds 2022.
- Searches tried: edge search / Horton conjecture / "every edge label … adjacent … larger"; "flexible edge search" (one search summary mentioned it, but no paper with that term was found); "ordered graceful"; decreasing or heap phrasings.
- The 2026 arXiv papers I had locally (Li; Okechukwu; Dumitru–Nacu; Letzter–Pokrovskiy–Williams) do not mention it.
- Families in print whose published labellings happen to satisfy the property, without the authors saying so:
  - Morgan's perfect-matching double 2-stars (argument above; checked n ≤ 9);
  - the Skolem-triple trees S(n,1,2) (argument; checked n ≤ 41).

### Q5. Gallian, Dynamic Survey DS6, 29th ed. (6 Nov 2026). OPENED (local copy).

- §2.1: "Morgan [2550] has used Skolem sequences to construct classes of graceful trees. Morgan and Rees [2551] used Skolem and Hooked-Skolem sequences to generate classes of graceful lobsters."
- §3.5: "Lee and Wui … have shown that a connected graph is Skolem-graceful if and only if it is a graceful tree … It follows from the work of Skolem … that nP2 … is Skolem-graceful if and only if n ≡ 0 or 1 (mod 4)."
- Spiders: "Bahls, Lake, and Wertheim [438] proved that spiders for which the lengths of every path from the center to a leaf differ by at most one are graceful." It also lists Panpa–Poomsa-ard (≤ 4 legs longer than 1), five-leg and six-leg results (Rhys), and Shan–Zhong's "explicit graceful labelings … such that the center is labeled by 0".
- No mention of edge-search or decreasing labellings for any family.

## Could not access
- Morgan, Congr. Numer. 142 (2000)
- Hajnal–Nagy 2010 (search-engine snippet only)
- Nowakowski–Whitehead 2001
- Francetić–Mendelsohn 2009
- Skolem 1957 original (used Morgan's quotation)
- Shalaby's Handbook chapter; Nordh's survey
- Jampachon–Nakprasit–Poomsa-ard 2014
- Panpa–Poomsa-ard 2016 full text
- Huang–Kotzig–Rosa 1982
- Poljak–Šura 1982
- Sekar 2002 ("regular bamboo trees")
- Sethuraman–Jesintha banana-tree papers (still unopened, as in the previous report)
- Morgan's hooked-sequence algorithm was read but not re-implemented.

## Files in `/home/user/graceful/src/attack2/explore/literature2/`
- `morgan.py` (Thm 1.9 algorithm; `MODE=top` matches the thesis)
- `morgan_families.py`
- `blw.py`
- `compare_classical.py`
- `classical_as_rule.py`
- `skolem_triples.py`

Importing `../m1hook/coord_m1.py` prints "checked 1497 failures []"; that line comes from that file, not from these scripts.
