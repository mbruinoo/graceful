# Brief: check our open claims against the whole readable library at once

Launched by the helm, 23 Dec 2026, at the author's suggestion: now that every paper in his folder has a readable
copy, load them all and check each of our claims against all of them, instead of "one paper checked". Serves
target A (`notes/target.md`): before a result is offered to a specialist, we must know who has it already.

**Missing step.** Credit and prior-work checks so far were made one paper at a time, by whoever had that paper open.

**Job.** Load every readable copy from the author's private Drive folder `readable` (ids in the helm's launch
message; never write a Drive id, link or paper text into the repository). All copies except the two surveys fit
in one context together (about 1.8 MB of text); read them whole, not by search. For the 2025 survey (2.4 MB) read
the chapter on graceful and α-labellings whole and search the rest.

For each claim below, report: (a) every place in the library that states it, a special case, a generalisation,
or a tool it is built from, with paper, statement number and page; (b) every paper the library CITES that looks
relevant and that we do not hold (author, title, year, where cited), so the author can fetch it; (c) a verdict
in exactly one of: *printed in X* / *special case printed in X* / *built from X, not printed in the library* /
*no trace in the library*.

Claims:
1. Insertion in a tail (`src/catpos/TAIL.md`, ledger row 231).
2. Same-side caterpillar theorem and its two corollaries (`src/catpos/THEOREM.md`, row 230).
3. Evenly leafed caterpillar theorem, Theorems A and B (`notes/proofs/catpos_23dec.md`, row 228).
4. Theorem J and Corollary V, wider forms (README §39, row 222).
5. Balance rule and wide-node rule (README §41); the end lemma.
6. Each statement of the short note `notes/note_root_positions/note.md`.
7. The two missing exceptions in Cattell 2007 (rows 227, 229).

**Limits to state plainly.** The library is 22 works; the survey's reference list has several thousand. A verdict
of "no trace in the library" is NOT "new". Part (b) is what turns this into a real search: rank the unheld
papers by how likely they are to contain each claim.

**A fifth for your own lead.** Contradictions between two papers of the library, or between a paper and how the
survey reports it (as with Cattell on p. 10).

Write `notes/library_check_23dec.md` (statement numbers, pages and your own words only; short quotations of a
sentence where the wording matters). Push to `claude/youthful-keller-1aenwz` (pull first, no rebase, no force).
Report to the helm by message.
