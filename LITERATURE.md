# Literature lookup

What the notebook's literature passes found, in one place. Each line says what the source is used for here and
how it was read. "Quoted" means read only through another paper's quotation; "not opened" means wanted and not
reached. The passes are ledger rows 75, 86, 101, 103 and 106 of
[`tools/meet/FINDINGS.md`](tools/meet/FINDINGS.md); quotes there were collected by search agents and not
re-verified by hand. The papers read on 22 and 23 December 2026 have [their own table](#read-on-22-and-23-december-2026). Nothing here is a claim of novelty.

PDFs are not kept in this repository (see "Where the papers live" at the end).

## Used as Classical in the README

| Source | What it gives | How read |
|---|---|---|
| Rosa, *On certain valuations of the vertices of a graph*, 1967 | graceful and α-labelings; caterpillars; no α-labelling at diameter 4 unless a caterpillar (Thms 2, 3) | **read 22 Dec 2026** from the OCR text layer, figures and some formulas not legible (ledger row 190) |
| Huang, Kotzig, Rosa, *Further results on tree labellings*, Utilitas Math. 21C (1982) 31–48 (**read in full 23 Dec 2026**, ledger row 204: Lemma 2.1 gluing at 0; Thm 2.5 at most 4 leaves; Thm 3.2 subdivided double stars; Thm 3.3 parity; Thm 4.1 diameter 4) | gluing an α-labeled tree and a graceful tree at the right labels is graceful (README §29, throat and gluing lemmas) | read, see the table below; first known here through [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Lemma 1 and [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Thm 2.34 |
| Fang, *A computational approach to the graceful tree conjecture*, [arXiv:1003.3045](https://arxiv.org/abs/1003.3045) | every tree on at most 35 vertices is graceful | opened |
| Hrnčiar, Haviar, *All trees of diameter five are graceful*, Discrete Math. 233 (2001) | transfers of leaves; diameter ≤ 5 | read, [notes](notes/papers_read_1.md) A2; also quoted in [arXiv:1402.6570](https://arxiv.org/abs/1402.6570), [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) |
| Gnang, Wass, *Growing graceful trees*, [arXiv:1808.05551](https://arxiv.org/abs/1808.05551); Gnang, [arXiv:2202.03178](https://arxiv.org/abs/2202.03178), [arXiv:1811.07614](https://arxiv.org/abs/1811.07614), [arXiv:2409.01981](https://arxiv.org/abs/2409.01981) | the permutation "vertex label ↦ induced edge label" (permutation basis γ), which is π of README §30; the Composition Lemma | opened |
| Gallian, *A dynamic survey of graph labeling* (DS6), [Electron. J. Combin.](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6) | the survey; searched by keyword in each pass | opened (grep) |

| Koh, Rogers, Tan, *Products of graceful trees*, Discrete Math. 31 (1980) 279–292 | Thm 5 with Cor. 7a: the rule of the shell lemma ([`src/two`](src/two/WRITEUP.md)) and of the piece layout ([`src/layout`](src/layout/WRITEUP.md)) | read, [notes](notes/papers_read_5.md) §1; not reopened when the credit was found (ledger row 214); our notes on p. 284 are unclear (row 217) |
| Koh, Tan, Rogers, *Interlaced trees: a class of graceful trees*, Springer LNM 748 (1979) 65–78 | Thm 8, the joining rule with labels; Thm 7, gluing | read, [notes](notes/papers_read_5.md) §3 |

## Read on 22 and 23 December 2026

Library scans and copies supplied by the author, read by helper agents. "Row" is the row of the [ledger](tools/meet/FINDINGS.md) with the details.
Theorem J and Corollary V (README §39) were found in none of the papers below that were checked for them.

| Source | What it gives here | How much was read | Row |
|---|---|---|---|
| Kotzig, *On certain vertex-valuations of finite graphs*, Utilitas Math. 4 (1973) 261–290 | depth and the depth set (p. 269); **the joining rule** (Lemma 5, p. 273); depth set of the end node of a path (Thm 4); the degree-weighted count inside two proofs (pp. 276, 281) | in full, every numbered item on the page images; Lemmas 9 to 13 and Thm 6 read twice on the page images; their proofs not refereed | 221 |
| Kotzig, *Recent results and open problems in graceful graphs*, Congr. Numer. 44 (1984) 197–219 | Conjecture 1 (single edge exchanges connect all labellings), Thms 5, 6, 7 (README §3) | read; pp. 197, 199–202, 204 on page images, the rest OCR text | 197 |
| Huang, Kotzig, Rosa, *Further results on tree labellings*, Utilitas Math. 21C (1982) 31–48 | gluing (Lemma 2.1), parity (Thm 3.3), diameter 4 (Thm 4.1) | in full; pp. 31–42, 44–47 on page images | 204 |
| Rosa, *On certain valuations of the vertices of a graph*, Rome 1966 (1967) 349–355 | α- and β-valuations; Thms 2, 3 (diameter 4); Thm 5 (paths, any node on 0) | OCR text only; figures and some formulas not legible | 190 |
| Rosa, *Labeling snakes*, Ars Combin. 3 (1977) 67–74 | any path node on 0, in an α-labelling except the centre of the path of 5 nodes | in full, pp. 67–73 on page images | 212 |
| Flandrin, Fournier, Germa, *Numérotations gracieuses des chemins*, Ars Combin. 16 (1983) 149–181 | any path node on any label, with the exact exceptions (n counts edges) | abstract, definitions and every numbered statement on page images; annex tables not entry by entry | 215 |
| Cattell, *Graceful labellings of paths*, Discrete Math. 307 (2007) 3161–3176 | restates Kotzig's depth set and joining rule; depth sets of all path nodes (Thm 2). As printed Thm 2 **Fails** at the centres of the paths of 5 and 9 nodes | text layer; figures not seen | 206, 208, 218 |
| Chen, Lu, Yeh, *Operations of interlaced trees and graceful trees*, Southeast Asian Bull. Math. (1997) 337–348 | the joining rule with a second tree that is only graceful (Thm 1) | all 12 pages, OCR text; displayed formulas garbled, figures not seen | 181 |
| Brinkmann, Crevals, Mélot, Rylands, Steffen, *α-labelings and the structure of trees with nonzero α-deficit*, DMTCS 14:1 (2012) 159–174 | the balance rule modulo 2 (Thm 1.1); counts of trees with no α-labelling; Question 6.2.1 | in full, text layer; figures not readable | 184 |
| Shiue, Lu, *Trees which admit no α-labelings*, Ars Combin. 103 (2012) 453–463 | the balance count for the s shortest edges (eq. (3)); other obstructions (Thms 2.2, 2.3) | OCR text; several proofs garbled | 189 |
| Rosa, Širáň, *Bipartite labelings of trees and the gracesize*, J. Graph Theory 19 (1995) 201–215 | the degree-weighted sum inside one proof (Thm 7) | all 15 pages, 7 as images, 8 by OCR | 187 |
| Van Bussel, *0-centred and 0-ubiquitously graceful trees*, Discrete Math. 277 (2004) 193–218 | Conjecture 6 and the tables compared with A373721 | in full, second reading | 188 |
| Golomb, *How to number a graph* (1972) | coined "graceful"; reference [5] of Rosa 1977 | **not opened** | |

## Readable copies

On 23 December 2026 every paper in the author's private folder was copied out as text, page by page, so a statement can be
quoted from the page and not from OCR. **Every page was read from its image**; the text layer or OCR was only a second
witness. Drawn graphs are lists of nodes and edges, and a script checked the labellings the papers call graceful or α. The
copies are private and are not in this repository. The brief is [here](notes/briefs/2026-12-23_pdf_pass.md). An
[inventory of 27 December](notes/readings_inventory_27dec.md) lists every paper, its readings and where we lean on it. Each copy lists
the paper's misprints and its counting convention (does n count nodes or edges?).

Five more papers were added on 24 December ([report](notes/pdf_batch5_24dec.md)).

"Read twice" (24 December 2026, [brief](notes/briefs/2026-12-23_pdf_verify.md)): a second reader typed the page's statements from the image before
seeing the copy, then proofread every line. It says that the copy says what the page says; the papers' proofs were not refereed.

| Paper | How read | What n counts, and what to watch |
|---|---|---|
| Rosa 1967 | 7 of 7 pages by image, **read twice** (32 statements typed blind, 0 corrections) | n = edges; C_n is a path. Replaces our OCR reading |
| Kotzig 1973 | 30 of 30 by image, **read twice** (79 typed blind, no statement misread; 11 small corrections) | n = edges. Lemma 13 prints q > 4r+4, its proof gives q ≥ 4r+4 |
| Rosa 1977 | 8 of 8 by image, **read twice** (20 typed blind, 0 corrections) | P_n has n edges |
| Huang, Kotzig, Rosa 1982 | 18 of 18 by image, **read twice** (62 typed blind, no statement misread; 6 small corrections) | P_n has n edges. T(q1,q2,q3;0) in Thm 4.2: a centre with three neighbours, which carry q1, q2, q3 ≥ 1 leaves; the theorem puts 0 on the centre. Its proof misses (1, even, 1); [one line closes the gap](notes/hkr42.md) |
| Flandrin, Fournier, Germa 1983 | 35 of 35 by image (33 printed pages), **read twice** (177 typed blind, no statement misread in the French; 9 corrections, 3 of them gaps in the added English version) | P_n has n edges. All 89 annex rows checked graceful by script; six edges in Annex 2 reconstructed. The case "path of 4h+1 edges, second node on h", used for all h ≥ 4 in Thm 1, is supported there only by drawings for h = 2 to 15 |
| Kotzig 1984 | 23 of 23 by image, **read twice** (93 typed blind; one corrected: Remark 2 points to Fig. 2; 2 figure notes) | n = edges. Lemma 1 says "natural number > 1", Thm 7 "integer > 1" |
| Rosa, Širáň 1995 | 15 of 15 by image (screenshots), **read twice** (43 typed blind, no statement misread; 4 small corrections) | n = edges. Thm 14 says n ≥ 3 edges; Cor. 16 and the abstract leave it out |
| Chen, Lu, Yeh 1997 | 12 of 12 by image, **read twice** (41 typed blind, no statement misread; 3 small corrections) | "Banana tree" (p. 344): the i-th star has exactly i−1 edges, so Thm 5 is not about arbitrary stars |
| Gallian, survey, 1st edition 1998 | 43 of 43 by image, **read twice** (43 of 43; every page typed blind, 0 disagreements in substance) | P_n has n nodes |
| Van Bussel, MSc thesis 2000 | 168 of 168 by image, **read twice** (427 typed blind; one differed, a typeface only; 31 misprints marked) | n = nodes, m = edges. Its own slips: p. 33, k-graceful cycles with n ≡ 3 (mod 4): the bound is too large (the triangle is not 3-graceful); p. 39, line-graceful: m printed for n; p. 65, Lemma 3.1(a): the bound is one too small for its own definition of k-graceful |
| Van Bussel 2004 | 26 of 26 by image, **read twice** (87 typed blind, no statement misread; 1 misprint marked) | P_k has k nodes |
| Cattell 2007 | 16 of 16 by image, **read twice** (35 typed blind, no statement misread; 5 small corrections) | P_n has n nodes. **Note added in proof**, p. 3176. Thm 2 as printed misses labels at the centres of the paths of 5 and 9 nodes; Thms 3 and 5 fail at the centre of the path of 5 nodes |
| Shiue, Lu 2012 | 11 of 11 by image, **read twice** (41 typed blind, no statement misread; 2 misprints marked) | in the comet S_{k,q}, q counts the edges of a leg. Thm 2.2 says q ≥ 2, Thm 2.3 says size q ≥ 2 and takes c to be the centre of the tree |
| Brinkmann and others 2012 | 16 of 16 by image, **read twice** (47 typed blind, no statement misread; 2 slips marked) | n = nodes |
| Vietri 2012 (preprint) | 14 of 14 by image, **read twice** (25 typed blind, no statement misread; 4 small corrections) | α there is not an α-labelling |
| Superdock 2013 | 90 of 90 by image, **read twice** (293 typed blind, no statement misread; 11 misprints marked) | P_n has n edges. Lemma 3.15 (2) prints "parity as j"; i is meant. Thm 2.8 (quoting Cattell) mixes conventions and leaves cases out |
| Ghosh, *On certain classes of graceful lobsters*, [arXiv:1306.2932](https://arxiv.org/abs/1306.2932) | 27 of 27 by image, **read twice** (56 typed blind, no statement misread; 4 notes added) | m is edges in one place, matrix rows in another. Prop. 3.7 gives a wrong critical number in general (two stars with 3 and 2 edges: classes of 4 and 3 nodes, the number asks for 5 and 2); that an α-labelling exists is not affected |
| Rosa, *Anton Kotzig, the founder of graph theory in Slovakia*, Bull. ICA 93 (2021) 16–44 | 30 of 30 by image, **read twice** (120 typed blind, no statement misread; 12 small corrections) | history; no theorem used here |
| Gallian, survey, 28th edition 2025 | 805 of 805 by image, one reader per page (publisher's open-access file); second reading by image not done | P_n has n nodes. More than 1,000 misprints marked: check the cited paper. P. 10 says Cattell showed certain labels cannot be had on a path; Cattell says only that these cases are in doubt |
| Gallian, survey, 29th edition, 6 Nov 2026 | 826 of 859 by image, of which **read twice** 510 (pp. 1-85, 137-148, 181-202, 225-235, 269-279 and the whole reference list, pp. 467-835); 33 pages are raw PDF text only (391-400, 420-422, 431-444, 461-466) | P_n has n nodes. Reference numbers differ from the 28th edition. Flandrin, Fournier, Germa 1983 is not in the reference list |
| Arnold, Vitor 2026 | 39 of 39 by image, **read twice** (62 typed blind, no statement misread; 14 misprints marked) | n changes meaning between sections. Algorithm 6.1, line 5 prints \<; its own Tables 6 and 7 need ≤. The failing roots are found by search, not proved |
| Shan, Zhong 2026 | 17 of 17 by image, **read twice** (52 typed blind, no statement misread; 1 slip marked) | P_n has n nodes; leg lengths count edges |
| Liu 2026 | 77 of 77 by image, **read twice** (290 typed blind, 0 corrections) | N = edges of the final tree, n = nodes of the core |
| Cahit 2002 (working paper) | 9 of 9 by image, **read twice** (13 typed blind, 0 corrections) | t(p,r) has p + r + 3 nodes. **Thm 2 Fails** (first at 10 nodes, t(4,3) and t(6,1)) and so does Lemma 1 as printed: use Van Bussel 2004, Thm 3 ([check](notes/pdf_batch5_24dec.md)) |
| Chung, Hwang 1981 | 12 of 12 by image, no text layer, **read twice** (36 typed blind, 0 corrections) | a t-toe caterpillar counts the two spine ends as neither feet nor toes. P. 247, case (iii), j even, last line: "+ 2" must go. The rule misses the second of 3 or 4 spine nodes |
| Makadia, Karavadiya, Kaneria 2019 | 10 of 10 by image, **read twice** (15 typed blind, 0 corrections) | "graceful center" = the node gets 0 or q in some graceful labelling. **Thm 5 as worded Fails** (it needs an α-labelling there); Thm 1 fails for the paths of 2 and 3 nodes |
| Barrientos, Minion 2017 | 13 of 13 by image, **read twice** (48 typed blind, 0 corrections) | "size" = edges; P_n has n nodes. Thm 4.3 prints a shift with i−2 for i−1; Cor. 2.3 is false for two paths of 2 nodes |
| Barrientos, Minion 2018 | 11 of 11 by image, **read twice** (35 typed blind, 0 corrections) | "size" = edges; P_{a,b} is b paths between two nodes. "Analogous" needs diameters of the same parity (p. 39), which the abstract leaves out |
| Anick 2016 | 17 of 17 by image, **read twice** (27 Dec; statements typed blind, 0 corrections) | n = edges. g(T) counts labellings up to automorphism. Lemma 2 and Theorem 3 also checked by program to 10 edges |
| Hrnčiar, Haviar 2001 | 18 of 18, **read twice** (27 Dec blind check, 0 corrections) | "nearly graceful" allows one repeated edge number. Fig. 24 needs k ≥ 2 |
| Wang, Jin, Lu, Zhang 1994 | 6 of 6, **read twice** (27 Dec; 1 symbol corrected: s ≥ 0) | see the copy's header |
| Mishra, Panigrahi 2006 | 18 of 18, **read twice** (27 Dec; small corrections, none in a numbered statement) | see the copy's header |
| Morgan 2005 | 12 of 12, **read twice** (27 Dec blind check, 0 corrections) | see the copy's header |
| Krop 2014 | 4 of 4, **read twice** (27 Dec blind check, 0 corrections) | **Proposition 2.5 Fails** (first at 5 nodes) |
| Broersma, Hoede 1999 | 10 of 10, **read twice** (27 Dec, 0 corrections) | n = nodes; "strongly graceful" is about a perfect matching |
| Lapierre, McGuinness 2015 | 9 of 9, **read twice** (27 Dec, 0 corrections) | n, m = edges; "strongly graceful" is a property of a rooted tree. Proof of Theorem 1.2 has a gap at μ_0 = 1 ([inventory](notes/readings_inventory_27dec.md)) |
| Younso, hexagon 2611.01156v1 | 7 of 7, **read twice** (27 Dec, 0 corrections) | n = nodes; the table is in a supplement not in the PDF |
| Barrientos 2025; Barrientos, Minion 2016, 2020; Luiz 2018; Luiz, Campos, Richter 2020; McGill, Ollis 2019 | **read twice** (25 and 26 Dec) | see each copy's header |
| Barrientos, Minion 2019 | **one reading**, from screenshots; the scan is over the connector's size limit | size = edges |

The five statements that [`lean/Graceful/Printed.lean`](lean/Graceful/Printed.lean) marks `AsQuoted` (Shiue–Lu Thms 2.2 and 2.3,
Rosa–Širáň Thm 14, Kotzig 1984 Lemma 1 and Thm 7) all print the condition our notes had dropped (n > 1, q ≥ 2 or n ≥ 3): the fault was in our
notes, not in the papers. Not in the folder, so not copied: Koh, Rogers, Tan 1979 and 1980.

## Close relatives of results in README §24–30

| Source | Relative of | Difference |
|---|---|---|
| MathWorld, [Graceful Tree Conjecture](https://mathworld.wolfram.com/GracefulTreeConjecture.html), "Leaf extensions" (Pegg) | the sorted-gap insert (§24) | states the shift-and-insert move; no exact criterion, no statement about which leaves stay removable |
| Younso, hexagon [2612.01478v1](https://hexagonmath.org/2612.01478v1), [2612.01473v1](https://hexagonmath.org/2612.01473v1) | suffix criterion (§24); obstruction to leaf insertion | credited in §24; marked AI-generated and not human-checked by its host |
| Van Bussel, *0-centred and 0-ubiquitously graceful trees*, Discrete Math. 277 (2004) 193–218; MSc thesis *Towards the Graceful Tree Conjecture*, Toronto 2000 | PD (§29): which vertex can carry label 0 | **opened** (ledger row 108). His Conjecture 6: the only trees with a vertex that cannot be labelled 0 are a class D′ (a path hung on the centre of certain diameter-4 trees with centre degree 2); proved for diameter ≤ 4, computer-checked n ≤ 14 (0-centred form n ≤ 18). In every exception the stuck vertex has degree 1 or 2 and the largest degree is ≥ 3, so Conjecture 6 implies the label-0 half of PD. The 6-node example of §29 is his Fig. 1 ("well known"). Nothing on interior leaves coming off; only sprouting and pruning the leaf labelled m next to 0. Closed configurations (Def. 10, Lemma 11) are a relative of the twin and clone lemmas. No permutation or cycles. |
| Hua, Krop, Raridan, [arXiv:1412.6984](https://arxiv.org/abs/1412.6984) | the 6-node failure of PD for degree one less than largest | a 6-vertex tree that is not 0-centred |
| [arXiv:2312.16235](https://arxiv.org/abs/2312.16235) §1 | clone lemma (§29) | only leaves with top labels on the vertex labelled 0 |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), [arXiv:1402.6570](https://arxiv.org/abs/1402.6570) | clone lemma, loop move | transfers move leaves with labels fixed under a sum condition; no permutation, no cycles |
| Gnang, Composition Lemma ([arXiv:2202.03178](https://arxiv.org/abs/2202.03178) Lemma 25) | loop move (§30) | re-hangs every vertex on its grandparent, allows relabelling, an inequality |
| Vietri, Util. Math. 89 (2012) 275–287 (preprint, 14 pp.) | the identity of §30 | **opened** (ledger row 108): elementary symmetric functions of the edge differences mod 2, applied to spiders; no exact integer identity; the §30 identity reduces mod 2 to Rosa's degree-1 condition, not to his degree-2 one. His Australas. J. Combin. 73 (2019) 261–273: not opened |
| Dumitru, Nacu, [arXiv:2607.12597](https://arxiv.org/abs/2607.12597); Sethuraman, Ragukumar 2017 (via DS6) | fixed-end lemma, two-end form (§27) | found in pass 3 as relatives; see ledger row 75 |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Lemma 3.34; [arXiv:1402.6570](https://arxiv.org/abs/1402.6570) Thm 4; Balbuena, García-Vázquez, Marcote, Valenzuela, Appl. Math. Lett. 20 (2007) 370–375 (**not opened**, via DS6) | the no-search class and two-stack lemma (§31) | simplest case (all leaves at one depth, odd child counts) is theirs; leaves above the last two levels, and leaf siblings there, are not covered; the two-stack machine is the Hrnčiar–Haviar first-type transfer chain |
| Adamaszek, [arXiv:math/0608513](https://arxiv.org/abs/math/0608513); [OEIS A006967](https://oeis.org/A006967) | graceful labelings of paths | counts; nothing on cycles of π |
| Younso, hexagon [2611.01156v1](https://hexagonmath.org/2611.01156v1) | spine theorem, ring lemma (§35), gluing lemma (§29) | **opened, read in full.** All lobsters of degree at most 3, by a ring lemma and a finite table (4 of our 8 bushes, depths 0–3). His table (Zenodo 23932907) checked here: 6,104 rows, 0 wrong, it closes, not refereed; Lean files read, not compiled ([check](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/younso_table_check.md)). Degree 4 left open there; the degree 4 claim seen as a snippet is GitHub issue 59 of `sparklesviii23/solved-conjectures`, by someone else, not opened, unverified |
| Younso, hexagon [2612.01789v4](https://hexagonmath.org/2612.01789v4) | exact depth law (§35) | **opened, pp. 1–7 of 79**; rest via [notes](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_8.md). Its Lemma 2 ("tip identity", p. 4) is the depth law in other letters. Main claim: all trees from some unstated size on are graceful |
| Younso, hexagon [2612.01471v1](https://hexagonmath.org/2612.01471v1) | two-bracket step (§33) | **opened, read in full.** One of the two brackets can always be the length 1 one, and long brackets can be frozen; v on slot 0 is not kept |
| Younso, hexagon [2612.01478v1](https://hexagonmath.org/2612.01478v1), second reading | path law, ring rule (§29, §34); many arms at a centre | **opened, read in full** (supplement and Lean not opened). Path end depths add to ⌈n/2⌉−1 (p. 6); exact test for inserting equal even paths; any number of long, nearly equal arms |
| Younso, hexagon [2612.01473v1](https://hexagonmath.org/2612.01473v1), second reading | obstruction to leaf insertion | **opened, read in full** |
| Younso, hexagon [2611.01141v1](https://hexagonmath.org/2611.01141v1), [2612.01813v1](https://hexagonmath.org/2612.01813v1) | nothing here; leaves in large numbers | **opened, read in full** (Lean modules not opened, packing estimates not checked). A tree with enough leaves for its core is graceful, any degree |
| Younso, hexagon [2612.01470v1](https://hexagonmath.org/2612.01470v1), [2612.01472v1](https://hexagonmath.org/2612.01472v1) | two-end form (§27), PD (§29) | **opened, read in full.** An edge at both ends, given many leaves, with a parity condition; a leaf at any node modulo 2m+1; the 6-node exception |
| Younso, hexagon [2612.01814v1](https://hexagonmath.org/2612.01814v1) | induction candidates | **opened, read in full.** Doubling with free shape; asks for a halving J of every T whose graceful lines all lift; reported for all trees on 3–16 nodes |
| Rhys, *The Reconfiguration Geometry of Graceful Tree Labelings*, [Zenodo 25661114](https://zenodo.org/records/25661114), 26 Dec 2026 | walls between labellings ([notes](notes/walls_dimensions_26dec.md)) | **abstract and pp. 1–3 read.** Fixed tree, moves change numbers of nodes; states that no fixed number of changed nodes per move connects all labellings (a diameter-4 family) |
| Grannell, Griggs, Holroyd, *Modular gracious labellings of trees*, Discrete Math. 231 (2001) 199–219 | gracious = two levels; the conjecture that every tree has one ([notes](notes/three_levels_literature_27dec.md)) | **read in full 30 Dec 2026** ([notes](notes/papers_read_9_gracious.md); transcribed and second-read, all labelling lists pass, [log](notes/transcriptions_30dec.md)): the conjecture, all trees of at most 20 edges; k-gracious for k = 2 to 5 |
| El-Zanati, Kenig, Vanden Eynden, *Near α-labelings of bipartite graphs*, Australas. J. Combin. 21 (2000) 275–285 | near α = two levels; same conjecture; cyclic decompositions of K_{2nx+1} ([notes](notes/three_levels_literature_27dec.md)) | **read in full 30 Dec 2026** ([notes](notes/papers_read_10_near_alpha.md); transcribed and second-read, all labellings pass, [log](notes/transcriptions_30dec.md)): Conjecture 6; leg-of-2 spiders and three-star trees by formula. Earlier via Gallian, OEIS and [arXiv:2603.05662](https://arxiv.org/abs/2603.05662), which prints it as Conjecture 1 and says Grannell, Griggs, Holroyd checked every tree to 20 edges (21 nodes) |
| Van Bussel, MSc thesis 2000, Def. 2.5, Thms 3.5, 3.7, 3.12, Conj. 5.1 | "locally bipartite graceful" = two levels; checked to 19 nodes ([notes](notes/three_levels_literature_27dec.md)) | passages, verified transcription |
| Rosa, Širáň, *Bipartite labelings of trees and the gracesize*, J. Graph Theory 19 (1995) 201–215 | α-size; not about levels ([notes](notes/three_levels_literature_27dec.md)) | **read in full** (verified transcription) |
| [OEIS A394273](https://oeis.org/A394273), [A342225](https://oeis.org/A342225) | counts of two-level labellings of trees and of all graphs | entries read; A394273 to 10 terms re-counted by brute force |
| MathWorld, Graceful Tree Conjecture, "Leaf extensions" (Pegg, Weisstein) | the leaf clause without levels, through 22 nodes ([notes](notes/three_levels_literature_27dec.md)) | section read 27 Dec 2026 |
| Bunge, Chantasartrassmee, El-Zanati, Vanden Eynden, J. Graph Theory 2013 | tripartite labellings; a relative of the three-level divisor argument | **snippet** |
| Bell, Cummins, *Graceful pairings*, Australas. J. Combin. 75 (2019) 343–356 | 2k+1 compatible equal-size graceful pieces glued at 0 to a graceful graph with k edges; keeps gracious | **read** 30 Dec ([notes](notes/papers_read_12_graceful_pairings.md)); re-programmed; [transcribed](notes/transcriptions_30dec.md) 30 Dec |
| Beck, Zaslavsky, *Inside-out polytopes*, [arXiv:math/0309330](https://arxiv.org/abs/math/0309330) | regions and walls ([notes](notes/walls_dimensions_26dec.md)) | search summary only: counts integer points off a set of planes |
| Younso, hexagon [2612.01815v1](https://hexagonmath.org/2612.01815v1), [2612.01855v1](https://hexagonmath.org/2612.01855v1), [2612.01856v1](https://hexagonmath.org/2612.01856v1) | completion and repair of partial lines | **opened, read in full** (estimates of 01855 not checked). The shape of the old tree is free or changes |
| Younso, hexagon [2612.01858v1](https://hexagonmath.org/2612.01858v1), [2612.02571v1](https://hexagonmath.org/2612.02571v1) | counting; reflections x to m−x | **opened, read in full.** Different maps from the loops of §30 |
| Younso, hexagon [2612.02566v1](https://hexagonmath.org/2612.02566v1), [2612.02567v1](https://hexagonmath.org/2612.02567v1), [2612.02570v1](https://hexagonmath.org/2612.02570v1) | cyclic and fractional versions | **opened, read in part** (opening sections and results) |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) §5.2, Cor. 5.10 | [Theorem A of `src/leg3`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/WRITEUP.md): many leaves at v | **opened, this section read in full.** Enough leaves at any fixed node make a tree graceful, that node on 0 by the proof; no bound stated |
| Liu, *A linear threshold for graceful leaf extensions of trees*, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069) | the same | **opened in part** (pp. 1–8, 23–24). Cor. 1.9: explicit bound of order n log n, all new leaves at u, u on 0; Cor. 1.5: linear, huge constant. Not peer reviewed |
| Younso, hexagon [2612.01789v4](https://hexagonmath.org/2612.01789v4) App. J, K, second reading | the leg of three of `src/leg3`; the same | **opened in part** (pp. 59–61). Lemma 10 has the same three moves; Theorem 11: 2³¹²·n, root on 0 |
| Younso, hexagon [2612.01789v4](https://hexagonmath.org/2612.01789v4) main theorem, dependency map | all large trees; [the map](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/large_trees_claim_map_27dec.md) | **read in part by AI models, not peer reviewed, no verdict.** 1 of 4 cases (bounded skeleton, Lemma 5) followed to the end, with program checks at shrunken constants; positive leaf density stops at App. I.4; the two long-chain cases rest on parts not worked through. The map is of v4. **v5 (30 Dec, 98 pp.) corrects a connector in App. P.4 and states no cutoff**: abstract only, 1 Jan |
| Long, *An explicit order bound for graceful trees*, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), 27 Dec 2026 | **claim: every tree with n ≥ 10^550000 is graceful**; also N ≥ 10^1900 and N ≥ 10^1320·(stretches), which contains README §56 ([search](notes/explicit_size_search_1jan.md)) | **opened in part** ([map](notes/long_bound_map.md), about a third read; its pair theorem followed step by step, [no gap found](notes/proofs/pair_theorem.md)); most of the live text read for its numbers, 184 inequalities recomputed, none found that breaks it ([table](notes/long_constants.md)); the count of five its numbers rest on agrees with ours; the arguments otherwise not checked, no verdict on the whole. Primarily AI-generated, not refereed or formally verified |
| T. Choi, *Positive consistent labelings of rooted trees with span at most 2^17·n*, [repository](https://github.com/supertaejun544-cell/GracefulTreeConjecture-positive-consistent-labelings), 28 Dec 2026, MIT licence | claim: 131,072 leaves for each other node, at any node v of any tree, make it graceful with v on 0; contains Lemma 1 of README §57 with a far smaller constant | **read in part** ([note](notes/one_pile.md)); AI-written by its own statement; nothing run; not checked |
| P. J. Slater 2012, Problem 2c (as quoted by T. Choi's repository above) | asks how small the largest number can be when 0 is on a chosen node and numbers and lengths are the same set; *at most the number of nodes* would imply the conjecture ([one leaf](notes/briefs/2027-01-01_one_leaf.md)) | **not read**: host blocked; do not cite before opening |
| P. Csikvári, *On a poset of trees*, Combinatorica 30 (2010) 125–137, and [part II](https://doi.org/10.1002/jgt.21693) | the tree shift: an order on trees of n nodes with the path lowest and the star highest; used in [the path has the fewest](notes/shift_order.md) | **not read**; the order, with path lowest and star highest, as quoted in search results |
| B. Correll, [Graceful-Permutations](https://github.com/bcorrell/Graceful-Permutations) (programs for a paper, "Upper bounds for the number of graceful permutations"; AI-written code; no licence shown) | number of graceful labellings of the path at most 2·∏(1+⌊√j⌋), j < n−1; the j longest arcs form at most ⌊√j⌋ paths ([use](notes/path_outside_in.md)) | **README read only**, 1 Jan 2027; the paper is not there, no proof seen; nothing run or copied |
| Wu, Yan, Zhang 2014, [arXiv:1411.7458](https://arxiv.org/abs/1411.7458) | matchings in the complement of a tree; gives our Theorem B on a missed length for d ≥ n/2 when one edge or a leg is moved ([proof](notes/proofs/path_mean_B.md)) | **read in part** (pages 1 to 9) |
| Czabarka, Székely, Wagner, [arXiv:1512.06526](https://arxiv.org/abs/1512.06526) | Lemma 5: a tree of diameter at least 2q has at least n/2 paths of q edges; ours has n − q under the same condition ([proof](notes/proofs/longest_lengths_B.md), step 5) | **read in part** (abstract, Lemmas 4 and 5) |
| P. Dankelmann 2011, [On the distance distribution of trees](https://doi.org/10.1016/j.dam.2011.02.010) | pairs of nodes at a given distance in a tree; likeliest place for the n − q bound | **not read**: host not reachable |
| Younso, [hexagon 2612.12998v1](https://hexagonmath.org/2612.12998v1), 31 Dec 2026 | claim: paths joining α-labelled pieces, graceful once the longest is polynomially long in the number of paths; constant not stated | **abstract, §1 and part of §2**; not checked; no part understood by a human |
| Gnang, *A formally verified asymptotic proof of the Kotzig–Ringel–Rosa conjecture*, [arXiv:2202.03178v4](https://arxiv.org/abs/2202.03178) (27 Dec 2026; the versions before v4 were a different argument) | all large trees; would contain [both theorems on distinct lengths](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/proofs/distinct_B_31dec.md) for n ≥ n₀ | **opened in part** (abstract, §§1–2, §11). Claims a Lean 4 proof that every tree with n ≥ n₀ nodes is graceful, n₀ not computed, following Younso and correcting an endpoint error. Lean files not found with the arXiv source, so not looked at; not peer reviewed as far as found; no verdict |
| Okechukwu, [arXiv:2611.01340](https://arxiv.org/abs/2611.01340); Sethuraman, Ragukumar, Slater 2017 (via DS6); Acharya, Rao, Arumugam (via DS6) | the same | first **opened in part**. Every tree inside a graceful tree (at most 2m − diameter edges, fewer than 4m, no bound); new nodes not at one chosen node |
| Dumitru, Nacu, [arXiv:2607.12597](https://arxiv.org/abs/2607.12597) Cor. 3.6 | the same, spiders | **opened in part.** Enough 1-legs, centre on label 1, no bound |
| Barrientos, Minion, *Folding trees gracefully*, [AKCE 17 (2020) 796–800](https://www.tandfonline.com/doi/full/10.1016/j.akcej.2019.10.001) | four unlike caterpillar arms (§36) | **not opened** (DS6 and a search snippet). Four caterpillars of equal size and about equal diameter at a root: α-labelling. The two descriptions differ |
| Rosa 1967 classes F, U3; Sethuraman, Jesintha 2008–2011 (via Superdock Thm 2.38–2.41, DS6) | caterpillar arms (§36) | arms alike but one; two bare arms and a caterpillar; equal diameter with inner degrees of one parity |
| Hossain and others, J. Discrete Math. 2014; Pakpahan and others 2017 | the same | **not opened** (snippet, DS6). Equal sizes with equal or uniform colour classes |
| Sethuraman, Murugan, Electron. Notes Discrete Math. 53 (2016) 133–147; Venkatesh, Balasubramanian, Int. J. Eng. Tech. 7(4.10) (2018) 570–572 | the same | first **read** 30 Dec ([notes](notes/papers_read_11_recursive_attachment.md)), second **abstract only.** Copies of one caterpillar at every non-leaf; no arms of unequal lengths |
| Guruswamy, Varadhan, Ars Combin. 151 (2020) 25–36 | none | **title only**: unicyclic graphs, not the caterpillar paper README §36 took it for |
| Lapierre, McGuinness, *Constructing trees with graceful labelings using caterpillars*, JCMCC 94 (2015) 313–321 | [`notes/new_trees_from_placement_26dec.md`](notes/new_trees_from_placement_26dec.md); caterpillar arms (§36) | **read in full** 26 Dec 2026 (§7 of that note). Thm 1.2: rooted trees glued at every node of an α-labelled tree, an even number of edges at each node but one, total at least 2\|Y\| over the smaller side, all of them together *strongly graceful*; Thm 3.1: the caterpillar case; Cor. 1.3: leaves only. Contains none of the four theorems of the note, nor the 36-node tree of §36 |
| Barrientos, Minion, *New α-trees and graceful unions of α-graphs and linear forests*, JCMCC 108 (2019) 205–220 | the same note | **read in full in AI transcription** 26 Dec 2026 (§8 of that note; also [`notes/literature_inner_25dec.md`](notes/literature_inner_25dec.md) §12). Chains of α-trees glued at nodes on 0 and at the gap: single trees in common with Theorem 2 of the note, no statement for any node |
| Broersma, Hoede, *Another equivalent of the graceful tree conjecture*, Ars Combin. 51 (1999) 183–192 | the same note, Theorem 5 | **read in full** 26 Dec 2026 (§9 of that note). Doubling of a contree; reaches part of Theorem 1 when both trees have a perfect matching (with Cattell 2007) |
| Luiz, Campos, Richter 2019, *On α-labellings of lobsters and trees with a perfect matching* | the same, Theorem 5 | article: **search results only**. **Report version IC-17-14 (2017) read** 27 Dec ([note](notes/ic_17_14_read_27dec.md)): its Thm 14 is thesis Thm 4.13. Thesis version read: Thm 4.13, pp. 106–108, doubling keeps α on a balanced contree; with pp. 67–68 it gives part (a) of Theorem 5 in a few lines |
| Shan, Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Thm 2–5; Panpa and others 2025, Rhys (via DS6); Dumitru, Nacu, hexagon [2612.05303v1](https://hexagonmath.org/2612.05303v1) | spiders (§35) | first and last **opened in part**. Spiders with 5, 6 and, claimed, 11 legs |
| Luiz, Campos, Richter, Graphs Combin. 36 (2020) 1655–1673 | which node can carry 0 (§29, §32) | **read in full** 17 Dec 2026 ([`notes/papers_read_4.md`](notes/papers_read_4.md)); Conjecture 2: "All caterpillars with diameter at least five are 0-rotatable." Caterpillars of diameter 5 and 6, and larger ones with enough leaves, have 0 on every node |
| Rofa, [arXiv:2312.16235](https://arxiv.org/abs/2312.16235); [arXiv:2611.29448](https://arxiv.org/abs/2611.29448) | the same, symmetric spiders | **opened in part.** 0 on every node for legs up to 3, then 4 |
| Arnold, Vitor, IJCSMT 12(3) (2026) 295–333; Dumas, aiXiv 2612.03218 (via Liu) | the same, all trees | **first: read in part** (publisher's PDF, per `src/attack2/explore/lit5/REPORT.md`: all 7,741 trees with 15 nodes; failing roots only on "scorpions"); the DOI in older notes does not resolve to the paper (author, 22 Dec 2026). **Second: read** 31 Dec ([second read](notes/dumas_second_read_31dec.md)): claimed, not complete as written (Lemma 7.2 is an outline). A search whose impossible roots lie in one class; the claim that almost all trees have 0 on every node. The second is not peer reviewed |
| Müyesser, Pokrovskiy, *On the Graham–Sloane harmonious labelling conjecture*, [arXiv:2509.05280](https://arxiv.org/abs/2509.05280) | a chosen node on a chosen number (§41, §42), on a circle | **opened in part** (26 Dec 2026, [`notes/rainbow_26dec.md`](notes/rainbow_26dec.md)). Lemma 4.9: exact, bounded degree, n large, any small set of nodes placed first under one sum condition; sums mod n, not lengths on the line |
| Knuth, quoted in Li, [arXiv:2610.34877](https://arxiv.org/abs/2610.34877); [OEIS A033472](https://oeis.org/A033472) | Kotzig 1984 (§33) | **opened in part.** Kotzig counted gracefully labelled trees by hand for n ≤ 6. The paper itself: read since, table above |

The rows from Superdock §5.2 down to Kotzig 1984 are compared in [lit9.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/lit9.md).

The Younso rows of 22 December 2026 are compared item by item in [younso_read.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/younso_read.md). The host marks all of them
as AI-generated and not human-checked.

## Not found, after a partial search

Fixed-end lemma and two-end form (§27); sibling lemma (§28); survival rule, the peel-preserving half of the throat
and gluing lemmas, path law, two-stars lemma, clone lemma, PD (§29); loop move, any bound on the cycles of π,
the leaf bound (§30).

From [lit9.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/lit9.md): three or more unlike caterpillar arms of any lengths at one root (§36); a prescribed label
other than 0 at the first spine node of a caterpillar with leaves (§36); a leaf that comes off with v kept on 0 (candidate E, §32).

## Wanted and not reached

Suparta and Ariawan, *Expanding graceful trees*, Electron. J. Graph Theory Appl. 8 (2020) 217–232 (both use the piece layout rule, from search summaries) · Golomb 1972 · Chung, Hwang, Ars Combin. 11 (1981) ·
Balbuena et al. 2007 · Koh, Rogers, Tan, *Two theorems on graceful trees*, Discrete Math. 25 (1979) · Barrientos, Australas. J. Combin. 33 (2005); Barrientos, Minion 2017; **Barrientos, Minion 2020** (free, host blocked; open first); Hossain and others 2014; Barrientos 2020 · Vietri 2019 · Sheppard, Discrete Math. 15 (1976) · McGill, Ollis, Discrete Math. 342 (2019) · Luiz, Campos, Richter on
0-rotatable caterpillars · Horton's thesis · MathSciNet and zbMATH (no access) · a systematic arXiv sweep (listing API blocked).

## Where the papers live

* This file: citations, links and what each source was used for. Public.
* PDFs: not in this repository. Open-access papers are linked; paywalled papers must not be committed to a
  public repository.

## Public work survey, 26 December 2026

Rows from [`notes/public_work_survey_26dec.md`](notes/public_work_survey_26dec.md), which has the statements, licences and the
full list. "Credit" means the README should name it where the result is stated.

| Source | What it gives here | How much was read |
|---|---|---|
| Luiz, thesis 2018, Thm 4.4 (pp. 92, 105); Luiz, Campos, Richter, [Discrete Appl. Math. 268 (2019) 137–151](https://doi.org/10.1016/j.dam.2019.05.004) | α for part of the class of §43.3. Credit | thesis: read 25 Dec; article: **snippet of the abstract only**. Report version Unicamp IC-17-14 (2017), 15 pp.: **read twice** 27 Dec ([note](notes/ic_17_14_read_27dec.md)); it has Thm 4.4, 4.5, 4.6, Cor. 4.7 and 4.13, so these are Luiz, Campos and Richter's; its Lemma 9 is stated without proof (proved in the thesis, Lemma 4.10) |
| Khalladi, [Zenodo 21959907](https://zenodo.org/records/21959907), 16 Aug 2026, CC BY 4.0 | the leaf-insertion test of §24 (Thm 3). Credit; earlier than Younso 2612.01478. Also: a leaf added through a gap can be followed by another on the same node (Thm 7) | **read in full** (7 pp.; code and data not seen) |
| Mishra, Panigrahi, [Math. Bohemica 135 (2010) 257–278](https://dml.cz/handle/10338.dmlcz/140703) | graceful lobsters with branches in even numbers; no chosen places ([PAIRS.md](src/lobster/PAIRS.md) §5) | **abstract only** (28 Dec) |
| Panigrahi, Mishra, Southeast Asian Bull. Math. 33 (2009) 509–525 | joins of lobsters keeping α with an end-label condition (§43, §44) | **not opened**; second-hand through the next row |
| Zhu, [Zenodo 24082641](https://zenodo.org/records/24082641), 9 Nov 2026, CC BY 4.0 | α for uniform lobsters; map of the joining literature | pp. 1–12 and related-work passages |
| sparklesviii, [solved-conjectures, degree-four lobsters](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/graph-theory/bermond-degree-four/PROOF.md), Dec 2026, all rights reserved | claims graceful for lobsters with at most 4 edges per node; blocks with chosen end labels | proof notes in full; checker not run; not refereed |
| Sheppard, Discrete Math. 15 (1976) 379–388, via [OEIS A338987](https://oeis.org/A338987) | "rooted graceful" = the growth property | OEIS entry; paper **not opened** |
| Younso, [Zenodo 23932907](https://zenodo.org/records/23932907), no licence stated | rule table and Lean files for 2611.01156 | table checked (ledger row 324); Lean read, not compiled |
| [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Wikipedia/GracefulLabeling.lean), Apache-2.0 | Lean statement of the conjecture | summary |
| Levinstein, [Zenodo 24536097](https://zenodo.org/records/24536097), 25 Nov 2026, CC BY 4.0 | claims all equal-leg spiders are 0-rotatable; not peer reviewed | full (by a helper) |

## The linear diagram, 27 December 2026

Full account and per-source reading depth: [`notes/linear_diagram_search_27dec.md`](notes/linear_diagram_search_27dec.md).

| Source | What it gives here | How much was read |
|---|---|---|
| Alemany-Puig, Esteban, Ferrer-i-Cancho, [arXiv:2312.04487](https://arxiv.org/abs/2312.04487) (2023); also [arXiv:2206.06924](https://arxiv.org/abs/2206.06924) (2022) | the linear diagram of a graceful tree, label = length. Credit | the figure on the page image; the passages |
| Li, [arXiv:2610.34877](https://arxiv.org/abs/2610.34877) (2026) | graceful tree with arcs marked by length | §§1–2, Figure 1 |
| Frucht, Scientia 5 (1992–93) 47–59, via Gallian's survey (1998 pp. 21–22; 29th ed. p. 76) | α = all edge intervals share a unit interval. Credit | the survey's passage; paper **not reached** |
| Knuth, [pre-fascicle 7A](https://cs.stanford.edu/~knuth/fasc7a.ps.gz) | Sheppard's positions (p. 23); Elkies' line with all arcs (ex. 105) | those passages |
| Younso, [graceful-tree-reconfiguration](https://github.com/Aky-lab/graceful-tree-reconfiguration), 12 Dec 2026 | claims connectivity under exchange of the unit edge and at most one other; near Kotzig's Conjecture 1 | first two pages; **not checked**, not refereed |

## Long arms, 29 December 2026

Comparison and what each hit contains: [`notes/literature_long_arms_29dec.md`](notes/literature_long_arms_29dec.md).

| Source | What it gives here | How much was read |
|---|---|---|
| Pakpahan, Mursidah, Novitasari, Sugeng, [AIP Conf. Proc. 1862, 030121](https://doi.org/10.1063/1.4991225) (2017) | states that three arbitrary caterpillars at one node are graceful (Thm 2); the labelling given is graceful only when one arm is a single node or the sizes satisfy one equation ([check](notes/literature_long_arms_29dec.md#pakpahan-2017-theorem-2)) | **read**, 4 of 4 pages on the images; copy supplied by the author |
| Barrientos, Minion, J. Algorithms Comput. 48 (2016) 117–125, Thm 4.1 | α, any number of caterpillar arms of one size on a chain | §4 **read** (verified transcription) |
| Barrientos, [Utilitas Math. 123 (2025) 195–204](https://doi.org/10.61091/um123-15) | α, equal-sized α-trees at adjacent path nodes | statements **read** in part (verified transcription) |
| Kotzig 1973, Lemmas 10–13, Thm 6, Remark 13 | one edge lengthened; **conjecture**: finitely many trees of one shape lack an α-labelling | **read** pp. 284–287 (verified transcription) |
| [Sethuraman, Murugan 2016](https://doi.org/10.1016/j.endm.2016.05.012), Electron. Notes Discrete Math. 53, 133–147 | a copy of one caterpillar merged at every non-leaf, repeated: α | **read** 30 Dec ([notes](notes/papers_read_11_recursive_attachment.md)); re-programmed; transcribed and second-read, one Fig. 9 label and a gap in the proof of Theorem 2.2 ([log](notes/transcriptions_30dec.md)) |
| Burzio, Ferrarese, Discrete Math. 181 (1998) 275–281 | paths of one length for every edge of a graceful tree | read, [notes](notes/papers_read_5.md) §2 |
| Barrientos, Minion, refs. 536, 543 of Gallian 29th ed.; Barrientos, refs. 519, 540 | chain trees; series-parallel α; lobster chains; triangular trees | **unread** (survey sentences) |
| [Hossain and others 2014](https://doi.org/10.1155/2014/194759) | caterpillars of matched sizes at one node | **unread** (search summary) |
| [arXiv:2605.02303](https://arxiv.org/abs/2605.02303) (2026) | spiders with legs of three edges and leaves at the centre | **unread** (search summary) |
| [arXiv:2603.05662](https://arxiv.org/abs/2603.05662) (2026) | near α-labellings of trees with no α-labelling | **passages** (§3.1–3.2, 30 Dec): the conjecture, checked to 20 nodes (its Remark 3.8); a prime-number construction of such trees |

* Large trees, fixed number of remainders (searched 30 Dec 2026): [`notes/lit_large_trees_30dec.md`](notes/lit_large_trees_30dec.md).

## The anonymous Lean repository on GL(n), 30 December 2026

[constantterm/gln](https://github.com/constantterm/gln) (anonymous, Apache 2.0, first posted 29 Dec 2026; commit 9924a353 looked at here by key words and a few files, nothing compiled). Pointed out by the author. It states computer-checked
proofs of Langlands reciprocity for GL(n) over number fields, the grand Riemann hypothesis and more, in about 18 million lines of Lean. Its status is for others to settle: a search summary (30 Dec) says outside checks are under way at MIT
([page](https://math.mit.edu/~drew/gln/), not reachable from here).

* **On trees and labellings: nothing found.** No file has the words graceful or cordial; the hits for trees are inside anabelian geometry.
* **Nearest tool:** a mean-value bound of Halász type for character sums mod a prime, uniform in the prime (`GaussianModel/AllRanks/SmallDirections/Halasz.lean`). Our k-gracious theorem (README 46) uses character sums of the same kind, so
  it is a possible way to lower the bound 10²⁴k⁴ for prime k. Not tried.
* **Way of working:** see `notes/process_notes.md`, last section.

## The short mod k argument, 30 December 2026

Details and read marks: [`notes/lit_hall_modk_30dec.md`](notes/lit_hall_modk_30dec.md).

| source | what it gives | read |
|---|---|---|
| M. Hall, *A combinatorial problem on abelian groups*, Proc. AMS 3 (1952) 584–587 | any n elements of a group of order n adding to 0 are the differences of two orderings | **not read** (blocked); statement checked against [Sun's survey](https://arxiv.org/abs/math/0411289), Thm 2.1 |
| [Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280), harmonious labellings | large bounded-degree trees; Hovey for k ≫ Δ announced, not proved (§6) | **passages** (§1, §6) |
| [Müyesser, Pokrovskiy](https://arxiv.org/abs/2204.09666), random Hall–Paige | zero-sum partitions of large groups; no tree labelling seen | **passages** (introduction) |
| [Erickson and others](https://arxiv.org/abs/2211.10044), Klein cordial trees | Hovey's leaf lemma for abelian groups; four leaves at once for Z₂×Z₂ | **passages** (§3–5) |
| [Cichacz, Krupińska, Woźniak 2025](https://arxiv.org/abs/2507.15083), rainbow caterpillars in elementary p-groups | says Conjecture 6.3 of Erickson and others is not true; its trees have exactly the size of A, so for each fixed A only finitely many | **read in full by a reading agent**, passages by a referee (30 Dec 2026) |
| Driscoll–Krop–Nguyen [six-cordial](https://arxiv.org/abs/1604.02105), Driscoll [seven-cordial](https://arxiv.org/abs/1909.12351) | Hovey's leaf lemma: mk to mk + ⌊k/2⌋ + 1 nodes | **passages** |

## The bounded-degree theorem n >= C(Δ)k, 30 December 2026

Details and read marks: [`notes/lit_constant_30dec.md`](notes/lit_constant_30dec.md).

| source | what it gives | read |
|---|---|---|
| [Erickson and others](https://arxiv.org/abs/2211.10044), Klein cordial trees | Conjecture 6.3: for every abelian A, all but finitely many trees are A-cordial (open there) | **passages** (introduction, §6, closing remarks) |
| [Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280), harmonious labellings | §6: Hovey for k ≫ Δ and bounded degree, announced without proof | **abstract** (passages earlier) |
| [Gallian, DS6 v26](https://www.combinatorics.org/files/Surveys/ds6/ds6v26-2023.pdf) | state of k-equitable and A-cordial trees | **passages** |
| Barrientos, Dejter, Hevia, *Equitable labelings of forests*, Combin. and Graph Theory 1 (1995) 1–26 | forests, k = 3, 4, bounded degree, Bloom's sense of k-equitable | **not read** (survey only) |
| [Cichacz](https://arxiv.org/abs/2409.09136), E_A-cordial | edge-labelled variant; paths | **abstract** |

## The line: nearly graceful and exact blocks, 31 December 2026

Read marks are reader B's ([`exact_blocks_B`](notes/proofs/exact_blocks_B_31dec.md) §7, [`blurred_B`](notes/proofs/blurred_B_31dec.md)).

| source | what it gives | read |
|---|---|---|
| [Van Bussel 2002](https://doi.org/10.37236/1621), relaxed graceful labellings | level by level numbering: all lengths distinct, numbers up to 2m − diameter | **passages** (introduction, Theorem 1 with proof) |
| [Barrientos, Krop](https://arxiv.org/abs/1402.0196) | the same with an "excess" of the levels: numbers up to m + excess; nearest relative of Theorem A | **passages** (introduction, set-up, Theorem 2.2) |
| [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) | Δ ≤ ηn/ln n: all lengths distinct, numbers up to (1+γ)n | **passages** (statements, §1, §3.1, §5, Definition 19) |
| [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) | every large tree, any degree: at least (1−ε)n distinct lengths with numbers exactly n | **passages** (statements, §1, §3) |
| [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207) | at least 5n/7 distinct lengths on every tree; an error of about 2n/7 in README 47's sense | **not read** (search summary of the abstract) |
| Erdős, Hell, Winkler, *Bandwidth versus bandsize*, Ann. Discrete Math. 41 (1989) 117–129 | bandsize and gracesize introduced | **not opened** (host blocked); as quoted in 2511.11331 |
| [Okechukwu, arXiv:2611.01340](https://arxiv.org/abs/2611.01340) (2026) | relaxed labellings and graceful supertrees with 2m − diam edges | **passages** (introduction, §2) |
| [Ghosh, arXiv:1306.2932](https://arxiv.org/abs/1306.2932), Cor. 4.14 | α-labelling of pairwise trivially balanced lobsters; contains the hubs-in-pairs family of `EVEN_BRANCHES.md` §6 ([`even_branches_B`](notes/proofs/even_branches_B_31dec.md) §5) | **passages** (Definitions 4.7, 4.11, 4.13; Cor. 4.14) |
| [Montgomery, Pokrovskiy, Sudakov](https://arxiv.org/abs/2001.02665), Ringel's conjecture | cyclic lengths; not the line | **passages** (introduction) |
| [Ehard, Glock, Joos, arXiv:1907.09946](https://arxiv.org/abs/1907.09946), Theorem 1.2 | random-like matchings in hypergraphs that respect many weight functions; used in [`SWITCHES.md`](src/blurred/SWITCHES.md) §5 | **statement read** (arXiv HTML), proof not |
| [Kwan, arXiv:1611.02246](https://arxiv.org/abs/1611.02246), Lemma 5.3 | Montgomery's sparse bipartite pattern (his "[37, Lemma 2.8]"); used in [`SWITCHES.md`](src/blurred/SWITCHES.md) §3 | **statement read** in Kwan; Montgomery's own paper not opened |

Whether README 47 is in print: [`notes/lit_nearly_31dec.md`](notes/lit_nearly_31dec.md) (31 Dec 2026): the o(n) form follows from 2511.11331; no rate found.
| [Gnang](https://arxiv.org/abs/2202.03178) v4; [Younso](https://hexagonmath.org/2612.01789v4) | claim: every large tree graceful; no approximate version stated | claim **read** / page; proofs **not checked**; Younso v5 (30 Dec) abstract only |
| J. Dumas, *Almost all trees are graceful*, preprint, 9 Dec 2026 (aiXiv 2612.03218, as listed by Younso); [repository with PDF and Lean](https://github.com/udoj/almost-all-trees-are-graceful) | claim: all but an e^(−cn) share of unlabelled trees take 0 on every node | **read** 31 Dec, 29 pp. ([second read](notes/dumas_second_read_31dec.md)): Lemma 7.2 only outlined in the text; Lean not run |
| [Keevash, Staden](https://arxiv.org/abs/2004.09947), Ringel's tree packing conjecture in quasirandom graphs | decompositions into copies of a tree; no graceful labellings mentioned | **abstract** (31 Dec) |
| [Li, arXiv:2610.34877](https://arxiv.org/abs/2610.34877) | number of graceful labellings over all trees | **passages** (abstract, §1) |
| Steinitz 1913; [Grinberg, Sevastyanov 1980](https://doi.org/10.1007/BF01086559) | ordering vectors with partial sums ≤ d | **not read**; quoted in [2505.09465](https://arxiv.org/abs/2505.09465) |
| [Bárány, Grinberg 1981](https://doi.org/10.1016/0024-3795(81)90085-9) | signs with partial sums ≤ 2d−1 | **not read**; quoted in [1303.2877](https://arxiv.org/abs/1303.2877) |
| [Beck, Fiala 1981](https://doi.org/10.1016/0166-218X(81)90022-6) | discrepancy ≤ 2t−1 | **not read** (search summary) |
| [Tijdeman 1980](https://doi.org/10.1016/0012-365X(80)90269-1) | chairman assignment, discrepancy ≤ 1 − 1/(2d−2) | **not read**; quoted in [2405.08532](https://arxiv.org/abs/2405.08532) |
| [Karp and others 1987](https://doi.org/10.1007/BF01840353) | rounding with row errors < Δ | **not read** (search summary of the abstract) |

Table with what each states, and nearest results to README 47 and 48: [`notes/lit_nearly_31dec.md`](notes/lit_nearly_31dec.md), "The fuller pass".

## Small-power search, 31 December 2026

| source | what it gives | read |
|---|---|---|
| [Montgomery, Pokrovskiy, Sudakov, arXiv:1803.03316](https://arxiv.org/abs/1803.03316), rainbow trees | locally k-bounded colourings; almost-harmonious labelling of all trees; not the line ([note](notes/lit_small_power_31dec.md)) | **abstract** (paraphrased by the fetch tool) |
| [Allen and others, arXiv:2106.11720](https://arxiv.org/abs/2106.11720); [Joos, Kim, Kühn, Osthus, arXiv:1606.03953](https://arxiv.org/abs/1606.03953); [Böttcher and others, arXiv:1404.0697](https://arxiv.org/abs/1404.0697) | tree packing under degree bounds; no error term for the line | **not read** (search summaries) |

## Two leafy nodes, exact (README 49), 31 December 2026

| source | what it gives | read |
|---|---|---|
| Younso, [2612.01813v1](https://hexagonmath.org/2612.01813v1) | two nodes with at least 16000·n new leaves each on any n-node tree: graceful | main statement; unchecked |
| [Allen, Böttcher, Clemens, Taraz, arXiv:1906.11558](https://arxiv.org/abs/1906.11558) | perfect packing with linearly many leaves; not a graceful labelling | **abstract** |
| [Müyesser, Pokrovskiy, arXiv:2509.05280](https://arxiv.org/abs/2509.05280) | all large trees of bounded degree are harmonious: the nearest exact sister result | introduction |
| Numerical matching with target sums (Garey and Johnson, SP16; Hulett, Will, Woeginger) | splitting a set into pairs with given sums is strongly NP-complete | search summary; **unread** |

[Search report](notes/lit_two_stars_31dec.md).

## Bounded degree with many leaves, 31 December 2026

[Lookup](notes/bounded_degree_lookup_31dec.md): no separate graceful theorem for the class was found.

| source | what it gives | read |
|---|---|---|
| [Gnang](https://arxiv.org/abs/2202.03178) v4; [Younso](https://hexagonmath.org/2612.01789v4) | claim: every large tree graceful; would contain the class | abstract / page; proofs **not checked** |
| [Montgomery, Pokrovskiy, Sudakov](https://arxiv.org/abs/2001.02665), Theorem 2.1 | ρ-labelling and cyclic decomposition for every large tree, any degree | **passages** (introduction, statement, concluding remarks) |
| [Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280), Theorem 1.5, Corollary 1.6 | every large bounded-degree tree is harmonious | **passages** (pp. 1–4) |

## Large trees of bounded degree with comparable stretches, 31 December 2026

For README §49, theorem and corollary of that name. Nearest: Burzio, Ferrarese 1998 (equal subdivision of a graceful tree); Kotzig 1973 (one long stretch); Huang, Kotzig, Rosa 1982 (subdividing each edge once can destroy α-labellings); Müyesser, Pokrovskiy [2509.05280](https://arxiv.org/abs/2509.05280) (harmonious, all large trees of bounded degree). Claims, not checked by us: Younso [hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4) (all large trees), Zhang [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1) (few leaves). Two short web searches on 31 Dec found no statement like the corollary; a fuller search is due before any paper.

## Bounded degree, stretches of any proportion, 1 January 2027

For [`unequal_B.md`](notes/proofs/unequal_B.md) §6 (Theorem 15, unrefereed when written). Nearest: the same works as in the two sections around this one. *Short edges inside one row by a Skolem sequence:* D. Morgan, MSc thesis, Memorial University 2001 ([PDF](https://research.library.mun.ca/1278/1/Morgan_David.pdf); search summary only): a Skolem sequence of order n gives a graceful tree on 2n nodes; another use. Three web searches on 1 Jan (subdivided trees of bounded degree; long paths; Skolem sequences and trees) found no statement like Theorem 15 apart from the claims for all large trees.

**F. Folz, *The Graceful Tree Conjecture for Large Trees*, 21 Dec 2026** ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), [Lean](https://github.com/Altifina-Dev/graceful-tree-lean); Altifina Discovery Lab, written with an AI model). Introduction and the top Lean statements read 1 Jan; proof not read. **Lean built and re-checked by us, 1 Jan: no error ([record](notes/folz_lean_check_1jan.md)).** Claims: Theorem 1.1, every large tree is graceful with all but C·(leaves)²/N edges crossing one cut, no cutoff given; Corollary 1.2, at most c√N leaves give an α-labelling, at every size; **Proposition 1.4, N ≥ A₀·m (m stretches, A₀ absolute) gives a graceful labelling whose edges on one side of the cut are a matching with the lengths 1, …, d.** *Against ours:* Proposition 1.4 contains Theorem 15 of `unequal_B.md` and has the same end (the shortest edges, as a matching, on one side); Corollary 1.2 contains Theorem 13 (A), Zhang's theorem and Kotzig's Remark 13; Theorem 1.1 contains gracefulness for every large tree in README §49. Ours were found without it (this page was first read on 1 Jan, after Theorem 15 was written); ours have stated constants in part, and programs that build the trees. A commit of 30 Dec (archive links, attribution) was listed, not read; README still gives no threshold (1 Jan).

## Every edge replaced by a long path, 31 December 2026

For README §49. Nearest: Kotzig 1973, Thm 6 (one edge); Burzio, Ferrarese 1998 (tree already graceful, equal paths); Bahls, Lake, Wertheim 2010 (spiders with nearly equal legs); Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1) (few leaves; statement read, proof not checked); Younso, [hexagon 2612.01478v1](https://hexagonmath.org/2612.01478v1), Thm 2 (bounded central tree and any number of bounded outer trees on nearly equal long paths; passage read). Searched 31 Dec: OpenAlex (five queries, 2024–2026), the web, our notes.

## Kotzig's Remark 13, 31 December 2026

**Correction, 20:10 UTC: a proof is claimed.** Zhang, *A polynomial order bound in the number of leaves for alpha labelings*, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026 (CC BY 4.0): α-labelling for every tree with ℓ leaves and N − 1 ≥ (2ℓ − 3)[2^16(2ℓ − 1)]^50000. This gives Remark 13 in full. Statement and related work read; proof (11 pages) not checked. We had listed it on 25 Dec ([note](notes/literature_inner_25dec.md)) and missed it in this search. Citations of Kotzig 1973 in OpenAlex: 2 (Barrientos 2022, [doi](https://doi.org/10.13069/jacodesmath.1111733); Guyer's thesis 2016, [link](https://dsc.duq.edu/etd/609)); their abstracts do not mention Remark 13. OpenAlex is incomplete for a 1973 paper.

[Lookup](notes/literature_kotzig_remark13_31dec.md): no proof of the conjecture turned up in a short search.

| source | what it gives | read |
|---|---|---|
| Gallian survey, [19th](https://www.combinatorics.org/files/Surveys/ds6/ds6v19-2016.pdf) and [25th](https://www.combinatorics.org/files/Surveys/ds6/ds6v25-2022.pdf) editions | "Kotzig [..] has shown however that almost all trees have α-labelings"; a loose reading of the 1973 paper; pages of the reference printed as 67–73 | **passages**; latest edition (2026) **unread** |
| [Superdock](https://arxiv.org/abs/1403.1564), Thm 2.74 | Kotzig's one-edge theorem, correctly stated | **passages** |
| [Panpa and others 2025](https://doi.org/10.1155/jama/5826777) | spiders with at most five legs, graceful | **unread** (search summary) |
| [arXiv:2511.11331](https://arxiv.org/abs/2511.11331) | gracesize of large trees; not α | **unread** (search summary) |
