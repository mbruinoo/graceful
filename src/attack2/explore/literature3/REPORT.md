<!-- Helper hand-back, saved verbatim by the coordinator. -->

LITERATURE CHECK 3: unequal banana trees, row insertion, one more stem (6 Dec 2026). No commit was made and no existing file was changed. Three new scripts are in /home/user/graceful/src/attack2/explore/literature3/. Downloads are in the scratchpad under l3a to l3f.

## Verdicts for our results

**Theorem 21.5 (unequal hubs, growth placement with the centre at 0): not found in the sources opened.**
- That all banana trees are graceful, unequal sizes included, is **Classical**:
  - Hrnčiar–Monoszová (2007 preprint), via Superdock's restatement;
  - Sethuraman–Jesintha 2009.
- A centre-0 labelling is also in print, for odd apex degree: Hrnčiar–Monoszová, restated as Superdock, arXiv:1402.6570, Thm 1, and arXiv:1403.1564, Thm 2.49.
- That labelling is **not** decreasing from 0. I rebuilt it from Superdock's proof sketch in `hm_banana.py` and `hm_all.py`, using the standard transfers 0→n→1→n−1→… with the Hrnčiar–Haviar leaf-transfer lemma.
  - The apex 0 keeps the mids {1..k} ∪ {n−k..n}, where m = 2k+1. This matches Superdock's printed hub and leaf labels.
  - So the internal mid labelled 1 hangs from 0 by an edge of length 1. Decrease from 0 fails for every apex degree m ≥ 3.
  - Tested: 12 random unequal size vectors at m = 3 and 5, all graceful, none decreasing. Then all 202 transfer-built banana labellings with sizes in {1,2,3}^m, m = 3, 5: none decreasing.
- The even-degree case attaches a caterpillar at 0 (Corollary 2.35 in Superdock's thesis). The odd-degree labelling is kept there with its lengths unchanged, so that case fails too. This is an argument; I did not run it.

**Lemma 21.2 (row insertion at a seam): not found in this form. The underlying move is classical.**
- Inserting a block of labels at a threshold and shifting everything above it is standard when *every* edge crosses the threshold, i.e. at the boundary λ of an α-labelling:
  - Maheo–Thuillier 1982 and Slater 1982 (d-graceful labellings: g = f below λ, f + d − 1 above). Quoted in Barrientos, "Alpha graphs with different pendent paths", EJGTA 8(2) (2020) 301–317, §1 (opened). His Lemma 1.1 fills the gap with a second α-graph whose lengths are [1, n2].
  - Koh–Rogers–Tan, J. Austral. Math. Soc. A 31 (1981) 226–235, Theorem B (opened). φ = φ2 below the interlaced boundary q2 and φ2 + t1 − 1 above it, with T1 put in the gap.
  - Huang–Kotzig–Rosa 1982, as restated in Superdock's thesis Thm 2.33/2.34 (opened).
- What I did not find anywhere:
  - a "seam" where only the edges longer than τ cross, so the inserted lengths land in the middle (τ, τ+k] rather than at the bottom;
  - inserting *new leaves* on existing lower vertices through the bijections σ and π;
  - any statement that the operation preserves decreasing-from-0.
- Hrnčiar–Haviar transfers (as restated by Superdock) are a different operation: they move existing leaves and keep the label set fixed.

**Lemma 22.1 (core lemma for S(J,A,M)): not found in the sources opened.**
- Graceful and centre-0 labellings of these trees are Classical (symmetrical trees: Bermond–Sotteau, Stanton–Zarnke, Rofa; see the earlier reports).
- No source gives a growth or decreasing-from-0 labelling for A ≥ 3. The construction (fixed core at both ends of the label line, then rows of J dealt leaves) has no counterpart in anything read. Jesintha–Sethuraman's extended and generalized banana papers remain unopened.

**Lemma 22.4 (one more stem): the labelling is in print, not as a growth result.**
- Its labelling is exactly the Huang–Kotzig–Rosa amalgamation (Superdock's thesis, arXiv:1403.1564, Thm 2.33/2.34 and Cor. 2.35):
  - T1 is the new stem plus its hub star. Its α-labelling is our walk, with boundary k1 = A/2.
  - Labels of T1 above k1 are shifted by N, and the old tree goes in at k1 + f2.
- `hkr_vs_22_4.py` gives identical labels to Lemma 22.4 for even A on every case tested. For odd A it is the same construction on the reflected old labelling; this was argued, not computed.
- The new part of 22.4 is the growth claim and the forced-opening converse, Proposition 22.5. Neither was found. Suggested README wording: "the labelling is the Huang–Kotzig–Rosa amalgamation; that it preserves growth is ours."

**Other questions**
- Firecrackers, olive trees, regular bamboo trees, k-distant trees: no labelling text opened, so these are not checked.
- Horton is a Bachelor of Computing with Honours thesis, University of Tasmania, 2003 (title page opened). It is not a Bergen MSc as the brief says.
- Fang's deterministic search, arXiv:1003.3045 §2.1 (opened), assigns lengths n−1 down to 1, each to a vertex next to the labelled part, with the root at 0. That is exactly a growth-placement search; README §5 already says this.
- No family-specific longest-first or edge-search result was found beyond the earlier reports.

## Sources opened
- Superdock, arXiv:1403.1564 (thesis), §2.6–2.7: Thm 2.33–2.35, Def. 2.42–2.48, Thm 2.49. This is the source for the Hrnčiar–Monoszová reconstruction.
- Superdock, arXiv:1402.6570, §1.1–1.2.
- Koh–Rogers–Tan 1981, Theorems A–C.
- Barrientos, EJGTA 2020, §1 and Lemma 1.1.
- Fang, arXiv:1003.3045, §2.1.
- Horton 2003, title page and contents.
- Venkatesh–Balasubramanian, IJET 7 (2018) 570–572. Recursive caterpillar attachment; not relevant.
- Perera, JSc EUSL 2025. Topological indices of banana trees; not relevant.
- Crossref and OpenAlex metadata: Bhat-Nayak–Deshmukh is doi:10.1007/BF02837173; Jesintha–Sethuraman 2011 is doi:10.1007/s11786-011-0083-4. Both are closed access.

## Not opened
- Sethuraman–Jesintha 2009, both papers (no full text found).
- Jesintha–Sethuraman 2011 (Springer paywall).
- Bhat-Nayak–Deshmukh 1996. Springer returned a paywall page and ias.ac.in returned 403. A second IAS attempt was blocked by this session's permission check, and I did not retry.
- Deshmukh thesis 1995 on Shodhganga (connection refused).
- Hrnčiar–Monoszová preprint (404 earlier); used Superdock's restatement only.
- Chen–Lü–Yeh 1997 (firecrackers; no copy found).
- Murugan–Arumugam; Vilfred; Sekar 2002; olive-tree papers.
- Barrientos–Minion, Theory Appl. Graphs 4(1) 2017 (403).
- Maheo–Thuillier and Slater originals (cited via Barrientos only).
- Huang–Kotzig–Rosa 1982 original (via Superdock only).
- Aldred–McKay 1998.
- Bermond–Sotteau, Stanton–Zarnke, Poljak–Šura (as before).

So "not found" means not in these sources. The Jesintha–Sethuraman labellings are untested. They use the same apex-rearranging transfer method, so they probably also put a short edge at the apex, but that is an inference, not a check.

## Files in /home/user/graceful/src/attack2/explore/literature3/
- `hm_banana.py`: the Hrnčiar–Monoszová transfer labelling, rebuilt; checks graceful and decreasing from 0.
- `hm_all.py`: all standard-sequence transfer labellings of banana trees for m = 3, 5.
- `hkr_vs_22_4.py`: compares Huang–Kotzig–Rosa with Lemma 22.4.

Run each with `python3 -I`.
