# Draft: more terms for OEIS A373721

Not submitted. The author submits it under their own OEIS account (Edit on https://oeis.org/A373721).

**Sequence.** A373721: number of trees with n nodes which have nodes that cannot be gracefully labeled 0
(M. Arnold, June 2024). Offset 0. Published data, a(0) to a(14):

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14

**Proposed new terms, a(15) to a(22):**

    16, 19, 19, 26, 26, 34, 34, 39

Full data line after the edit:

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14, 16, 19, 19, 26, 26, 34, 34, 39

**Extensions line.**

    a(15)-a(22) from [name], Dec 22 2026

**Comment to propose** (plain statements of what the search found; nothing here is claimed as a theorem):

    For n <= 22 every such tree is a path u-v-w with a >= 1 leaves attached at u and b >= 1 leaves at w, possibly
    with a pendant path attached at v, and the node that cannot be labeled 0 is v or the end of that path
    (exhaustive search; compare Conjecture 6 of Van Bussel). For n <= 24 every node of degree >= 3 of every tree
    can be labeled 0 (exhaustive search).

**How the numbers were obtained.** `src/exhaust` in this repository (see `src/exhaust/WRITEUP.md` §1–2 for the
commands and run times): an exhaustive search over all trees for a graceful labelling with a chosen node on 0,
every labelling found re-checked from the definition by separate code. The count per size is the last column
of the table in §2. The terms a(6) to a(14) from the same program equal the published ones.

**Before submitting, check:**

1. The worker's final summary is in and the numbers above still match `src/exhaust/WRITEUP.md`.
2. **Done** (22 Dec 2026, [recount](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/oeis_recount.md)): own program, all trees and nodes of every degree, full search to
   n = 24. a(15) to a(22) all agree; it also gives a(23) = 43, a(24) = 53. Every "no labelling" confirmed by a second method.
3. The count is of *trees*; the program counts failing (tree, node-kind) pairs. They agree because each failing
   tree found has exactly one failing kind of node. **Done:** the recount confirms this directly for n = 6 to 24, and
   the shape stated in the comment for every failing tree.
4. Whether Arnold and Vitor (2026) already give these terms. Per the notebook's earlier reading of that paper
   (`src/attack2/explore/lit5/REPORT.md`): they tested all 7,741 trees with 15 nodes and found every failing root on
   a "scorpion" (Van Bussel's D, D′); the notes record no count per size and nothing past 15 nodes for general
   trees. So a(15) may be implicit there; a(16) on were not found. Cite the paper in the submission
   by title and journal: M. Arnold, Vitor, "A Flexible Edge Search Algorithm for Graceful Tree Labeling",
   IJCSMT 12(3) (2026) 295–333. Not re-opened on 22 Dec 2026; the DOI recorded in older notes did not lead to
   the paper when the author tried it, so give no DOI.

## What Arnold and Vitor (2026) contain (read in full from the author's copy, 22 Dec 2026)

M. Arnold and F. Vitor, "A Flexible Edge Search Algorithm for Graceful Tree Labeling", IJCSMT 12(3) (2026) 295–333.

* The sequence is not printed and A373721 is not mentioned.
* All trees: tested at n = 15 only (all 7,741 trees, every root); no count of failing trees is printed. "Trees
  with impossible roots were all of the same class" (scorpions = Van Bussel's D, D′); "these are empirical
  results only".
* Tailless scorpions only, 3 ≤ n ≤ 50 (their Tables 6–7): number with a failing centre for n = 6..26:
  1, 0, 2, 0, 1, 1, 4, 0, 5, 2, 3, 0, 7, 0, 8, 0, 5, 4, 10, 0, 8.
* Their Theorem 4.2 (a root is graceful iff a new leaf on it is) carries a failing node down a tail, so **if**
  every failing tree is a scorpion, a(n) is the running sum of that column: 1, 1, 3, 3, 4, 5, 9, 9, 14 for
  n = 6..14 and 16, 19, 19, 26, 26, 34, 34, 39, 43, 53 for n = 15..24. This sum is our inference, not a
  statement of the paper. It equals the proposed terms exactly.
* So: their paper gives the scorpion counts (to n = 50); what `src/exhaust` adds is the check over **all** trees
  that nothing outside the family fails, for n = 16..24. The submission should say this and cite them; the
  running sum to n = 30 (53, 61, 66, 73, 73, 86 for n = 25..30) is conditional and must not be submitted as terms.

## Ready-to-paste text (after the recount of 22 Dec 2026)

Independent recount: [`tools/meet/referee/oeis_recount.md`](../tools/meet/referee/oeis_recount.md). Full search, all
trees and nodes of every degree, to n = 24; every "no labelling" answer confirmed by a second program, and for
n ≤ 17 by a SAT solver. All ten terms agree.

DATA (replace the whole line):

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14, 16, 19, 19, 26, 26, 34, 34, 39, 43, 53

COMMENTS (add):

    For n <= 24, exhaustive search over all trees and all nodes finds that every such tree consists of a path
    u-v-w with a >= 1 pendant edges at u and b >= 1 pendant edges at w, optionally with a pendant path attached
    at v; the node that cannot be labeled 0 is v if there is no such path, and otherwise the far end of that
    path, up to automorphism (v itself can then be labeled 0). These trees are exactly the members of the class D' of Van Bussel
    (2004) (D is the case with no pendant path; membership is decided by his Theorem 3), called "scorpions" by
    Arnold and Vitor (2026). This agrees with Van Bussel's Conjecture 6, which he verified for n <= 14; a(n) is
    the partial sum of his Table 1 (trees with no 0-centred graceful labeling), given for n <= 18. In
    particular, for n <= 24 every node of degree >= 3 can be labeled 0.
    The first differences of a(n) for n = 6..24 agree with the number of tailless scorpions with a failing
    centre tabulated by Arnold and Vitor (2026).

REFERENCES (add):

    M. Arnold and F. Vitor, A Flexible Edge Search Algorithm for Graceful Tree Labeling, International Journal
    of Computer Science and Mathematical Theory 12(3) (2026), 295-333.

EXTENSIONS (add; put your name where shown):

    a(15)-a(24) from [your name], Dec 22 2026

KEYWORD: keep "nonn,more".

Notes for the submitter. (i) By the notebook's reading of Anick (all trees to 17 nodes) and of Arnold and Vitor
(all trees at 15 nodes), a(15) to a(17) may be derivable from published work; say so if an editor asks. (ii) Do
not add terms past a(24): the running sum of the Arnold–Vitor table goes further but assumes no other tree fails.

## Van Bussel 2004, read in full (22 Dec 2026)

Discrete Mathematics 277 (2004) 193–218, doi:10.1016/S0012-365X(03)00152-3 (author's copy; read by a helper
agent from the text layer; primes lost in the text layer, D and D′ told apart from context; figures not seen).
Table 2: trees that are not 0-ubiquitously graceful, n = 3..14: 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14 ("the tests
only went up to order 14"). Table 1: trees of order n ≤ 18 with no 0-centred graceful labelling, n = 3..18:
0, 0, 0, 1, 0, 2, 0, 1, 1, 4, 0, 5, 2, 3, 0, 7; its running sum gives 16, 19, 19, 26 at n = 15..18, equal to our
a(15)..a(18). So a(15)–a(18) follow from his Table 1 if his Conjecture 6 holds; our search makes them
unconditional and adds a(19)–a(24). Conjecture 4: "The class D contains all trees which are not 0-centred
graceful." Conjecture 6: "The class D′ contains all trees which are not 0-ubiquitously graceful." Theorem 7:
for diameter ≤ 4 both are proved. If the entry does not already list this paper, add it to REFERENCES.
The remark on p. 199 ("neither endpoint can be labelled 0") is the case where the pendant path is isomorphic
to one of the two branches: two nodes fail, and an automorphism swaps them. It does not change the count of
trees; the comment now says "up to automorphism", as his Theorem 7 does.

## a(25) (22 Dec 2026, later)

`src/exhaust` finished degree 2 at 25 nodes: a(25) = 53. It has one count only (the worker's); the independent
recount in `tools/meet/referee/oeis_recount.md` covers n ≤ 24. Submit to a(24) as drafted, or recount 25 first
and then replace "24" by "25" throughout and append ", 53" to DATA.

**Second count, 23 Dec 2026: a(25) = 53 again**, by the separate program in
[`oeis/A373721`](../oeis/A373721/README.md), which searched every node of all 104,636,890 trees. That folder holds the
entry text to a(25), the list of trees for upload and the cross-checks; use it in place of the text above.

## House style, from entries read on oeis.org (22 Dec 2026)

Read in the plain-text format: A373721 itself, A033472 (graceful labellings of trees; Knuth and Elkies),
A006967 (graceful permutations), A337274, A283299.

* The entry already links Van Bussel 2004 under LINKS ("See Section 2"). Do not add it again.
* Extension credit is one short line: `a(15)-a(24) from _Name_, Dec 22 2026` (A337274: "a(18)-a(19) from
  _Bert Dobbelaere_, Sep 06 2020"). The underscores make the name a link to the contributor's OEIS page.
* A comment by someone other than the entry's author is signed and dated at its end: `... - _Name_, Dec 22 2026`;
  a comment of several lines is wrapped as `From _Name_, Dec 22 2026: (Start)` ... `(End)` (A006967).
* How a computation is reported: plain statement, no "proof". A033472: "_Noam D. Elkies_ and I have independently
  verified the existing terms and computed more, up to a(31)." A283299: "We have verified a(n) > 0 for all
  n = 0..10^6." So ours: "Verified by exhaustive search over all trees and all nodes for n <= 24 (two independent
  programs)."
* Supporting data goes under LINKS as an uploaded text file: `Name, <a href="/A373721/a373721.txt">Trees counted
  by a(n) for n = 6..24</a>` (A006967: "Solutions for n=5", "MiniZinc model for generating solutions").
  External program links are also normal (A006967 links Knuth's own programs on his site).
* A short program goes in PROG with the language in parentheses and a signature in a trailing comment
  (A006967: `(Python)` ... `# _Chaz Reid_, Nov 26 2026`). It need only be correct, not fast.
* Papers without a working URL go under REFERENCES, not LINKS (Arnold and Vitor 2026).
* Keyword: keep `nonn,more` (more terms are still wanted); `hard` could be suggested, as on A006967.
* Editors may shorten comments. Keep ours to the facts: shape of the trees for n <= 24, the degree statement,
  and that a(n) agrees with the partial sums of Van Bussel's Table 1 for n <= 18.

## OEIS policy on AI (read 23 Dec 2026): https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions (page last edited 5 Dec 2026)

Applies to updates of existing sequences. In its words: every sequence "must have a human author"; "That author is
responsible for the correctness of any content produced by a large language model (LLM) or any other AI source";
the submitter must verify that the terms are correct, that "All programs are correct and produce the terms of the
sequence", and that "All comments are accurate, free of unnecessary jargon, and comprehensible".
**Not permitted:** "Pasting AI-generated text into the Pink Boxes as responses to editorial queries"; "Claiming an
AI-tool or other program as an author or co-author"; "Using AI to generate the full text of comments"; "Submitting
any AI-generated program that you do not understand how it works or its operational limits"; bulk submissions.
It quotes Tao (2026): authors should be able to "give a clear, expert-level talk on their results".
Warning there: erroneous AI-assisted contributions risk all of a contributor's edits being reverted.

**What this means for this submission.**
* Every draft COMMENT in this file and in `oeis/A373721/README.md` was written by an AI. **Do not paste them.**
  The author writes the comment himself after the walk-through; they serve as a fact sheet only.
* The author answers editors' questions himself, in his own words.
* The extension line names the author only. The AI's part is stated where it belongs: in the linked repository
  (a sentence in `oeis/A373721/README.md`), not as authorship in the entry.
* PROG: include a program only if the author can explain how it works and where it stops (`prog.py` reaches
  a(11) in minutes). Otherwise leave PROG out and give one link to the folder.
* Keep the edit minimal: DATA, a short comment, the linked list of trees, the extension line.
* The terms themselves: three programs, every node of every tree, to n = 25 (`oeis/A373721/a373721_summary.txt`).
