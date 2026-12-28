# Brief: referee on reader B, inner nodes of lobsters (28 Dec 2026)

**Target.** Option A (`notes/target.md`), thread 1: nodes of a lobster usable as joints. **Missing step.**
`notes/proofs/lobster_every_node_B_27dec.md` (row 349) passes reader B's own check, but holds new material nobody else
has read; by the rule in CLAUDE.md nothing is **Proved** until it is read. **Model: Sonnet**: an argument along a known
route, with statements that a program can attack; an earlier Sonnet referee found the gaps in the first version.
**Hits** (our notes): writer `lobster_every_node_27dec.md` (row 345), referee A `tools/meet/referee/lobster_every_node_A.md`
(row 348), Statement D `lobster_deg3_27dec.md` (**Proved**; use it, do not re-check it), Stacking Lemma `inner_25dec.md` §2.

**Attack, in this order, own programs from the text before opening B's or the writer's:**
1. §2 and §3, the Cut lemma in its new form (at most two bad cuts of one parity; no condition u at least 4). By hand,
   every case: (U); the step k at most K − 3; the last paragraph (K − 2 and k′ not both bad), also when K = e or
   K = h + 2; that the two bad cuts depend on neither M's start nor the places asked. By program: hunt three bad cuts,
   with u from 0 to 4 taken on purpose, and with M starting inside a short piece B.
2. §4, Theorem 1 (50 nodes a side, t from 59): the claim that at least three cuts lie in the 12 integers, and every size
   at its tightest (smallest parts, t = 59, v's letter a 3).
3. §6, Theorem 2 (920 and 1,455): all three rows, at the row limits N = 90, 91 and X̂_O = N + 222, N + 223; the
   selection of three good left cuts and distinct right cuts. **Row a in particular:** B says the writer's version did not
   always meet u at least 4. Say whether that is so (smallest case), and so whether the writer's numbers rest on B's lemma.
4. §7, Proposition 3 (hand count; test by complete search on small words) and §8, the joint sizes 356 and 533.
5. Whole labellings from the definition: at least 1,000 for Theorem 1, and at least 200 for Theorem 2 with 40 or more in
   each of rows b and G (B has 4 and 1).

**Ends when** each item has a verdict: stands / stands with repairs / gap (smallest case), in
`tools/meet/referee/lobster_every_node_onB.md`, verdict first, one command for your programs. Make wording repairs in B's
file yourself and list them (known: §3 says about 170,000 long sides, the run gives about 111,000); touch no number or
statement. Never write Proved: the helm decides. A fifth is yours: one stiff side (B left it open), or a smaller joint.

One Sonnet session, no helpers; report ONCE to the deputy (session id in the launch message). Branch
`claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; no binaries or raw logs. Contact nobody.
