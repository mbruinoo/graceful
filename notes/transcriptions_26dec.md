# Transcriptions of five lobster papers (26 Dec 2026)

All five papers of the brief `notes/briefs/2026-12-26_transcriptions_lobster_papers.md` are transcribed, read a
second time, and in the author's readable Drive folder. Every labelled figure that could be tested by program is
graceful. **The readers are AI models; no person has proofread the text**, and each document says so.

Method: each PDF page was read as an image and typed; a second, fresh reader compared every page with the typed
text; differences were fixed before upload. Figures were entered as edge lists with numbers and tested by program.

| Paper | PDF pages | Figures tested (all graceful) | Differences found on second read |
|---|---|---|---|
| Morgan 2005, lobsters with perfect matchings | 12 | Figs 1, 4 | none |
| Krop 2014, lobsters with an almost perfect matching | 4 | (no figures) | none in the text; our own warning was sharpened |
| Mishra and Panigrahi 2006, component moving | 18 | Figs 8, 9 (the listed tree), 10, 11 | 2, both in our bracketed figure notes |
| Wang, Jin, Lu, Zhang 1994 | 6 | Figs 3b, 4, 5 | 1 (a path called H, typed as Π) |
| Hrnčiar and Haviar 2001, diameter five | 18 | Figs 8, 10–12, 15–17, 23, 27, 28; Figs 2–5, 18–21, 24 at sample values | none |

The second reader of Hrnčiar and Haviar checked the text and figure descriptions; they only spot-checked the
index arithmetic of the proofs and did not simulate the transfer sequences.

## Misprints and errors in the papers

Each document keeps the printed text; the lists are at the start or end of the document, or marked [sic].

**Krop 2014 — a false step.** Proposition 2.5 is false, so the printed proof of Theorem 1.6 is incomplete.
* As printed (every end of every longest path) it fails on 5 nodes: a node c with two leaves a, b and a path c–d–e.
* The weaker form the proof uses (some end of some longest path) fails on 7 nodes, the smallest by program: c with
  two leaves a, b and two paths c–d–e and c–f–g. This is smaller than the 9-node example in
  `notes/literature_inner_25dec.md` §13.
* Two further gaps in the proof of the proposition. The theorem itself is not refuted here; whether the proof can
  be repaired was not checked.

**Mishra and Panigrahi 2006.** Figure 9 as drawn has one unlabelled node too many (the intended tree, without it,
is graceful). Also: a sign slip in the Figure 6 caption; the proof of Theorem 2.6(c) cites the wrong tables; step
numbers in the Table 2.3 reductions do not match the steps they point to; "Havier" for Haviar.

**Wang et al. 1994.** φ_p is defined one off from how it is used; "m = 2(mod 2) / 3(mod 3)" for even / odd; a wrong
list of retained components; "n−1" for n+1 in Figure 2b; a sum starting at 1 instead of 0; a cited formula (5)
that does not exist; notation requiring s > 0 while Lemma 3 uses s = 0; the odd case of the last proof is stated
with an even total number of edges; smaller wording and spelling slips.

**Morgan 2005.** A missing factor 2 in one sum (p. 5); an upper limit that should be one less (p. 8, and p. 9);
the edge-label argument on p. 9 takes the wrong sign; "i1 ≡ i2" covers two cases it should not (p. 7); small wording
and reference slips.

**Hrnčiar and Haviar 2001.** Only cosmetic slips ("m vertices" for m edges, "transfered", "distiguish", the title
of Golomb's paper, a missing full stop).
