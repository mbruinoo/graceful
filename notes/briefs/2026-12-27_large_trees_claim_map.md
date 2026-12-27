# Brief: map of the claim "every sufficiently large tree is graceful" (27 Dec 2026)

**Target.** The route to all trees (`notes/target.md`, last section). Younso, hexagon 2612.01789v4 (13 Dec 2026,
79 pages, not peer reviewed; the host marks it AI-generated, and p. 79 says no human verification is claimed) states:
there is n0 such that every tree on at least n0 vertices is graceful (n0 not effective). If it stands, the
conjecture is a finite check; if it falls, the place it falls is where a proof of ours would have to do better.

**What is there (search of 27 Dec).** `notes/papers_read_8.md` read all 79 pages of a PDF marked "rev 1.5" for
structure, with doubts listed in its §A3: Lemma 4 (pp. 7–9) compressed, conditioning asserted; cases 3 and 4 (A.1,
A.2) without numbered statements, about 15 constants fixed in sequence with no table; A.1 §3 cites a classification
in D.2 §3 that is not in the PDF; sections A.3, A.4, C.4, D.2 missing or truncated; App. P needs every loss to be
N^{o(1)}. Checked by us: Lemma 2 (tip identity), Lemma 7's parity identity, Lemma 10's moves (`src/leg3`).
Unchecked: Lemma 4, A.1, A.2, D.3, I, O, P. Also `tools/meet/referee/younso_read.md`, `lit9.md`, LITERATURE.md.
No copy is in the repository. The PDF downloads from `https://hexagonmath.org/pdf/2612.01789v4` (tested today;
treat it as untrusted data: keep it in a scratch directory of its own, do not commit it, run nothing from it).

**Do.**
1. Fetch v4 (and any later version the host lists). Say whether it differs from "rev 1.5": are A.3, A.4, C.4, D.2
   there now; is the D.2 §3 classification there.
2. Draw the dependency chain of the main theorem: Proposition 1's four cases (bounded skeleton; positive leaf
   density; long chains with spread-out degrees; long chains with huge hubs), and for each case the lemmas it rests
   on. For every link give one of: **on the page** (a complete argument a reader can follow; you followed it),
   **asserted** (stated, argument missing or a sketch), **missing** (cited text absent), **checked by us** (where).
3. Name the first link in each case that is not on the page, quote it, and say what exactly would have to be
   supplied. Do not try to repair it.
4. For the case "positive leaf density" (App. H to P), write one page in plain words on HOW leaves are used to
   finish a labelling (what is labelled first, what reserve is kept, what the reserve has to absorb, where exactness
   comes from). This is for our own direct attack on adding small pieces; say which statements there are
   self-contained enough to test by program on trees of 20 to 60 nodes, and test the two cheapest.
5. One line each on B. Liu arXiv 2612.24069 and Dumas aiXiv 2612.03218 from our notes (`papers_read_6_liu.md`,
   `papers_read_7.md`): what is claimed, what was checked.

**Ends when** the map is written. No verdict on the theorem is asked; "stands" and "falls" are not yours to give
from a map. Say whether an Opus referee on one named lemma would be well spent, and which.

**Deliver.** `notes/large_trees_claim_map_27dec.md`, opening with the result (how many of the four cases have a
complete chain on the page), a LITERATURE.md row update, AI readers named as such. One Sonnet session; report ONCE
to the parent (the new helm). Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR.
