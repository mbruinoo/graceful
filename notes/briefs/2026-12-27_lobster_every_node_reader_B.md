# Brief: reader B on inner nodes of lobsters (27 Dec 2026)

**Target.** Option A (`notes/target.md`): the nodes of a lobster usable as joints. **Missing step:** a clean, checked
proof of rows 345 and 348. **Ends** when the file is written and your own check passes, or when a gap is found that
you cannot close (give the smallest case). **Model: Sonnet**: referee A judged the argument not too subtle.

**Read.** `notes/proofs/lobster_every_node_27dec.md` (writer), `tools/meet/referee/lobster_every_node_A.md` (stands
with repairs), Statement D `notes/proofs/lobster_deg3_27dec.md` (**Proved**). **Hits** (our notes): `inner_25dec.md`
§2 (Stacking Lemma), `new_trees_B_26dec.md` Lemma 1 (joining), `notes/literature_inner_25dec.md` §13 (nothing of this
kind for lobsters recorded; Luiz, Campos, Richter 2019 article unread, its 2017 report places no chosen node).

**Task.**
1. Write the clean, corrected proof in one file, `notes/proofs/lobster_every_node_B_27dec.md`, result first, with a
   Words table. Make the two repairs: (a) §5's long pieces X1, Y are proper parts of a side, so say that the Cut
   lemma's *good* picks their outer ends, and in §2 "reaching into the rest" means covering the whole rest; (b) state
   the Cut lemma's hypothesis that M's middle letters include letters h+1, h+2.
2. **Your own check** with one command, in `notes/proofs/check_lobster_every_B/`, tested from the definition. It
   counts only if it passes. Machine first, then by hand: where a computation the proof rests on is small, replace it
   with a written argument; say which computations stay machine-only.
3. **Stiff sides** (not tested by anyone): test enough to say whether the exclusion is needed or is only a limit of
   the method. If needed, give the smallest counterexample.
4. **Your own fifth:** lower 73 and 71 (and 1,200 and 1,800 if you can) as far as the argument honestly gives; the
   writer's sample passed 40 nodes a side and t from 50. The score is the smallest joint piece: state it (for two
   lobsters and for an arbitrary graceful tree B). Say clearly what is new compared with the writer's statements.

Do not edit README. Never write Proved: give the status you can defend and the helm decides. One Sonnet session;
report ONCE to the deputy (session id in the launch message). Branch `claude/youthful-keller-1aenwz` only; pull
before push; nothing to main; no PR; binaries and raw logs not committed. Contact nobody.
