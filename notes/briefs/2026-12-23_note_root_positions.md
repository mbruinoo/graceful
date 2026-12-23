# Brief: draft the short note "Which positions can the root of a tree take in an α-labelling?"

Target served: the audit's change 1 (`notes/audit_23dec.md` §5, §7), agreed by the author 23 Dec 2026.
Ends when: a 4 to 6 page draft exists with every proof written clean in one place and checked by the writer.

You are reader B under the new Proved rule in CLAUDE.md: you do not referee, you WRITE the clean, corrected
proofs, folding in every repair from the referee reports, and you check each one yourself as you write.

Read: CLAUDE.md; README §36, §39, §40, §41; `src/e2e/WRITEUP.md`, `src/slots/WRITEUP.md`; referee reports
`tools/meet/referee/e2e_A.md`, `e2e_B.md`, `slots_A.md`, `slots_B.md`, `three_C.md`; ledger rows 171 to 202;
LITERATURE.md and `notes/papers_read_*.md` for what each cited paper actually states.

Write `notes/note_root_positions/note.md` (plain Markdown with LaTeX-style maths; literature vocabulary:
vertex, α-labelling, depth set; no notebook words), 4 to 6 pages:
1. Definitions. Depth sets, credited to Kotzig; the joining rule, credited to Koh–Tan–Rogers 1979 Thm 8 and
   Chen–Lu–Yeh 1997 Thm 1.
2. Theorem J and Corollary V with full proofs.
3. The balance identity and the wide-node bound with full proofs; relation to Brinkmann et al. Thm 1.1,
   Shiue–Lu Lemma 2.3 eq. (3), Rosa 1967.
4. The 19-node example, the counts at 16 to 21 nodes, the conjecture, and its relation to Brinkmann et al.
   Question 6.2.1.
5. What we do not know: whether Theorem J is in Huang–Kotzig–Rosa 1982 (not yet read).
Every number from a command in the repo, named in a footnote. Status words as in CLAUDE.md.

Also write `notes/note_root_positions/CHANGES.md`: every place where the clean proof differs from the old
write-up or README (errors, gaps, simplifications), so the README can be corrected. If a proof does not go
through, say so plainly; that is the most valuable outcome.

Do not address it to anyone, do not write a covering letter, and send nothing outside: the author decides
whether and to whom it goes, and writes that himself. Do not edit README or INTUITION.md.

About a fifth of your time is yours: if writing the proofs shows a sharper statement or a shorter argument,
follow it and report it separately.

Report with send_message to "@parent": what changed in the proofs first, then what you could not verify.
