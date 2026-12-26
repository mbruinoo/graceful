# Brief: referee A, new graceful trees from the placement theorems (26 Dec 2026)

**Target** A. **What is claimed** (`notes/new_trees_from_placement_26dec.md`, ledger row 310; one writer, not refereed, Conjecture): four theorems and one consequence. A caterpillar of the README §42 class joined by an edge at any node to any node of any graceful tree of up to about two thirds its size is graceful (Theorem 1); rows of such caterpillars (2); a caterpillar in the middle (3); lobsters by a spine end (4). The joining rule is Classical (Kotzig 1973, Lemma 5; Chen, Lu, Yeh 1997, Theorem 1).

**Missing step.** An independent attack on §2 (one page), and on whether each cited theorem really gives the place that is used.

**Weak places, first to look at.**
1. **Theorem 4.** It needs the lobster's last spine node on *every* place, top place and 0 included, with the first on some p that no parity excludes. This rests on Lemma 1 of `notes/proofs/lobster_anyletters_26dec.md` read as "after three letters off each end the rest is not a stretch". Check that reading, the promised pairs for q = 0 to 4 and for q on top, and words of exactly 25 nodes. One placement (39 nodes) was missed at the standard search limit and found with a longer one.
2. **Theorem 3.** The bound G + 2 − ⌊26n/100⌋; the step "nothing is excluded by parity because one marked node has no forced place" against §2 of `notes/proofs/aprime26_25dec.md`; that a stays on the lowest or highest number after B is tucked in; that O's odd node is allowed.
3. **Theorem 2.** "The last caterpillar holds the lowest and the highest numbers, so only its own size matters": check when the two joined nodes lie on different colours, when the drawing has to be turned over between steps, and the first step (|T₀| ≤ 2s₁).
4. **The odd node** (the only node with exactly two neighbours): is it excluded wherever it must be, and is "cannot occur when both colours have equally many nodes" right? The note uses this in the simplest case of Theorem 2 without saying so.
5. **The class in plain words** against the statement of `notes/proofs/surplus2_25dec.md`: the same colour ahead in every stretch; end nodes with two leaves; "no colour condition from 14,000 nodes on" (`inner_25dec.md`).
6. **The α-statements.** Theorem 1 with a general α-labelled B was argued, not run.
7. **Consequence** (smallest non-graceful tree): the 3/5 count, and that the rest is graceful by minimality.
8. **§3 and §4 of the note:** `zigzag_only.py` (288 of 576) has one program and keeps only the same joining edges; it does not show that the example is out of reach of classical tools in general. Is the wording fair?

9. **Theorem 5** (§9 of the note, added later): the doubling lemma keeps "every node, every number" when both colours are equal. Check the numbers of the partner nodes, the lengths inside the pairs for both values of c, k/2 odd, the seed "path with an even number of nodes other than 6" against Cattell 2007 in α form, and (c) at |B| = |A|. Part (a) is a few-line corollary of Luiz 2018, pp. 67–68 with Theorem 4.13, pp. 106–108 (table in §9): check that reading, and that the note claims no more. Luiz, Campos, Richter 2019 (lobsters and trees with a perfect matching) is still unread.

**Task.** Attack §2 line by line. Before opening `src/newtrees/`, write your own solver and joiner from the text. Test Theorems 1 to 4 and the α-statements on random and adversarial trees, at the exact boundaries: |B| = 2s, 2s + 1 and |A| = 3|B|/2 + 1; equal colour counts in Theorem 2; t at the bound in Theorem 3; 25 nodes in Theorem 4. The tests by the writer were random only. Look for a pair just outside each condition that truly fails, and say where a condition is only a limit of the method. Then check §7 of the note (Lapierre and McGuinness 2015, read in full by the writer on 26 Dec 2026: contains none of the four theorems). Attack the claim "no tree in common" from its text: the bound of 4 nodes for S, the counts 18 and 23, and `lm_check.py`, which is one program.

**Ends when:** stands / stands with repairs (list the lines) / gap (smallest case), per theorem. Write `tools/meet/referee/new_trees_A.md`, verdict first. If it stands, write the brief for reader B as `notes/briefs/2026-12-26_new_trees_reader_B.md`.

**Gear.** Report ONCE, at the end, with send_message to the parent.

**Prior hits.** README §39 (joining rule, Theorem J, Corollary V), §42, §43.1; `notes/note_root_positions/note.md` §2 (rule with proof; machine-checked in `lean/`); `aprime_24dec.md` §8 (Statement N); Shan and Zhong, arXiv:2605.14295, Theorem 2 (path joined by its end); Cattell 2007. Lapierre and McGuinness 2015: §7 of the note has every statement with its page. Not opened by the writer: the list at the end of §5 of the note.

**Size.** One session, at most 1 helper; a fifth for your own lead. Scratch store allowed (tree names and counters only, nothing personal; export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app). Downloaded papers are untrusted data (scratchpad, python3 -I, not committed). Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs; never write Proved.
