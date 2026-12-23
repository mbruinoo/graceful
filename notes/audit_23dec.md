# Audit of how the project is run, 23 Dec 2026

Independent review at commit `38ffdef3`. Counts marked (msg) sort commits by keywords in their messages, so read them as ±5%. Ledger counts are by hand.

## The three findings that matter most

1. **The project keeps finding statements that imply the conjecture, not steps that prove one.** PD, E, HUB3, W3, R*, "A and B" and "root on 0" are all unproved and lack an induction step; [referee r_B](../tools/meet/referee/r_B.md) looked for a version that carries itself and found none (row 160).
2. **The proofs do not exist in one correct place.** Of 15 refereed write-ups checked, one ([`src/blocks`](../src/blocks/WRITEUP.md)) took in its referees' repairs. [`src/slots`](../src/slots/WRITEUP.md) still opens with a conjecture "on 19 or more nodes" that **Fails** at 19 (rows 183, 185).
3. **Known results are missed even when they are in our own notes.** Kotzig's "depth set" was named in our literature report of 7 Dec (`src/attack2/explore/lit5`) and in README §36 at 17:39 on 22 Dec. At 19:50 [`src/e2e`](../src/e2e/WRITEUP.md) §7 reported finding "nothing on the *set* of slots of a root".

## 1. Where the hours went

**Ledger rows 100–199:**

| Kind | Rows |
|---|---|
| Worker reports, from 28 units | 46 |
| Referee reports | 34 |
| Literature | 15 |
| Lean, OEIS, reproducibility | 5 |

**Commits, 20–23 Dec, 486 without merges (msg):**

| Kind | Commits | Share |
|---|---|---|
| Research | 163 | 34% |
| Ledger only | 108 | 22% |
| Referee | 77 | 16% |
| Wording, glossary, figures, explainer, rules | 54 | 11% |
| README restating | 42 | 9% |
| Literature | 18 | 4% |
| OEIS | 15 | 3% |
| Infrastructure, Lean | 9 | 2% |

Hours cannot be recovered: commits show when work was saved, not started.

**Yield.** 16 of the 28 units led to at least one statement now **Proved**: pdstep, closed, pdtower, loopstep, stairstep, escape, blocks, hub, count, w3, join, tips, ready, e2e, lobster, slots. The other 12 produced Observations, Fails or unrefereed arguments. None of the 16 supplies an induction step for all trees.

**What changed direction:**
* The [zigzag trap](../README.md) (§32, **Proved**, computer-assisted) closed off a whole kind of induction.
* The end-to-end builder (row 171) showed that the §38 plan builds 0 to 17% of random trees at 200 nodes. That led to slot sets. It ran after four units (w3, leg3, join, tips) had refined the plan; it should have run first.

**What did not.** `src/exhaust` covered 1.7 billion pairs at 26 nodes. It changed no next step, though it extends an OEIS entry.

**Overhead that earned its keep:** referees; the ledger; reading the author's scans; the committed spine table.

**Overhead that did not:** restating a result in up to five places (write-up, two reports, ledger, README), and vocabulary churn.

## 2. The rules

| Rule | Buys | Costs, and signs of distortion | Advice |
|---|---|---|---|
| Status words | Honest claims; I found no overclaim of the conjecture | Little. They go stale (§6) | **Keep** |
| Two independent referees for Proved | Real checking | About 3,100 words a report. In the 16 pairs in rows 100–199, no all-sizes theorem was overturned | **Relax**: see §4 |
| Never overclaim | Trust | "Not a claim of novelty" appears 18 times in the README, although the rules say to state status once | **Keep**; say it once per section |
| Write the expected result first | Exposes wrong guesses | Little. No `expected.md` in hub, deg3, pair | **Keep** |
| Link everything, every time | One click for the author | Long absolute links make source files hard to read | **Move** to replies; relative links in files |
| A picture with every statement | Author can follow | 134 files in `figures/`; some show candidates that later died | **Move**: after a statement survives a week or is Proved |
| Glossary entry per term | Way back in | 174 headings, some for dead candidates | **Relax**: only words used in README or replies |
| Words table | Makes write-ups readable | Small | **Keep**; the best of the wording rules |
| Preferred words ("nodes", "under", "limb") | Author comfort | 11 "vocabulary" commits on 22 Dec. "Gap" was redefined at 18:32 and undone at 18:34. "Hub" is banned but still on 220 README lines | **Freeze** the list; author interface only |
| "Explain to Emily" | Plain statement | None seen | **Keep** |
| Plain-word openings | Fast reading | Openings often go false (§4) | **Keep**; correct after refereeing |
| Hunt the induction hypothesis; fewer, longer attempts | Right aim | Not followed: 28 units in about 38 hours | **Enforce** |

The author moved wording rules to the interface at 18:35 on 22 Dec, rightly. About 40 of that day's wording commits fell between 17:00 and 19:00 while workers kept committing research, so the cost fell on the helm and the author.

I found no proof that workers pick questions because they are easy to draw. There is a pull toward what is easy to *referee*: families and finite tables close, induction steps do not.

## 3. Is the search well aimed?

**Rediscoveries.** At least 12 since row 113, each found by a referee or a later literature pass:

* the simplest no-search class, and the two-stack machine as a transfer chain (row 115)
* two combs (145)
* the depth law (146)
* "enough leaves at v" (154)
* path ends (162)
* gracefulness of the short-leg families (166) and of the small shapes (167)
* depth sets, and the full joining rule (172; the write-up credited Kotzig for the basic join, but not Koh–Tan–Rogers, whose theorem is in [`papers_read_5.md`](papers_read_5.md))
* the balance rule mod 2 (184)
* diameter 4 (186, 190)
* the non-crossing count (197)

Most were by-products, so few whole units were wasted. The loss is in framing: slot sets should have started from Kotzig and Koh–Tan–Rogers.

**One wall, several approaches.** STATE.md says three lines on 22 Dec stopped at the same place (tracking one node needs two), and asks for a decision before another worker goes out. The next unit, `src/pair`, studied two nodes and stalled too (row 198).

**Use of negative results.** Single candidates are dropped fast and well: C5, TE, CP(5), "home". Lessons about a *kind* of approach are used slowly.

**Self-imposed constraints:**

* **α-labellings.** Gluing needs a gap under every arc in every piece except the innermost. Some branches have none (6% at 12 nodes, 1.5% at 16), so an α-only induction cannot reach all trees. The shell lemma allows one gapless piece, at the root only.
* **At most 3 edges per node.** The slots Conjecture would answer yes, from some size on, to an open question of Brinkmann et al. (§41). So this "easier" case is at least as hard as a published open problem. I found no written route from it to all trees. It may be a good target, but should be declared as one.
* **Root on 0.** Gluing at the root needs it. But the zigzag trap assumes it, and §32 lists "steps that move v" as not ruled out. HUB3 is the main live candidate that pins no node, and it has had no follow-up.

**Promising and left behind:**

| Item | State |
|---|---|
| Shell lemma, keep and swap ([`src/two`](../src/two/WRITEUP.md)) | By hand, all sizes, unrefereed, not in README. Referee first |
| HUB3 (rows 121, 126) | Observation, all trees to 16 nodes; the clone lemma reduces it to at most 4 leaves per node. Not in README |
| Root-end lemma, cut rule with sets ([`src/skel`](../src/skel/WRITEUP.md)) | Unrefereed, not in README |
| "Home" limits, Theorems 1 and 2 ([`src/home`](../src/home/WRITEUP.md)) | Negative, argued for all sizes, not in README |
| Bare-path lemma ([`src/pair`](../src/pair/WRITEUP.md)) | One writer; Shiue–Lu overlap unchecked |

## 4. Worker design

**Length.** For 18 of the 27 units with a pushed folder, first to last commit spans under 40 minutes. That understates the work, since many commit once at the end. Still, 28 units in about 38 hours is breadth.

**Briefs.** I could not assess them. Only two referee briefs are in the repository; worker briefs are not. **Commit worker briefs.**

**Claims overturned.** In rows 100–199, referees overturned 0 all-sizes theorems in 16 pairs. They killed three candidate conjectures: C5, TE, and "slots from 19". They also found false side sentences in most packets, usually in summaries or remarks.

**What the second referee adds.** Sometimes something real: closed_B killed TE, which closed_A did not cover, and e2e_A found three false sentences e2e_B did not list. But for lobster, join, ready and slots both referees found the same main errors. The second read would do more as a rewrite (§7, change 1).

**Fewer or more?** Parallel short units suit killing candidates; they have not produced a step. Use one long unit on one target, with short ones only to attack its claims.

**Compute.** The best value came from cheap, large, random tests (200 nodes, 30 trees per kind). Before an exhaustive run, name the decision it could change.

## 5. The author's hypothesis

*"Not spending enough time writing the proofs up for human publication is holding us back."*

**Partly right.** It is not the main reason there is no induction step, but it does cause three problems:

* **Errors survive.** Six write-ups (e2e, tips, ready, lobster, slots, hub) still carry pre-referee status lines or summaries, though README calls their main results Proved.
* **A proof is a write-up plus patches** in two referee reports. README says "with their repairs".
* **Nobody outside reads it.** Volume makes this worse. Markdown outside `src/attack*` went from about 134,000 words before 20 Dec to 633,000 now. No person can review that.

**What a write-up of §35–41 would buy.** Error-finding: high. Outside feedback: high. A clearer induction hypothesis: moderate, mainly by forcing the choice between α-labellings and general ones. Do not write up all seven sections.

**The smallest version worth sending: 4 to 6 pages, "Which positions can the root of a tree take in an α-labelling?"**

1. Depth sets, credited to Kotzig; the joining rule, credited to Koh–Tan–Rogers.
2. Theorem J and Corollary V, with proofs (half a page each).
3. The balance rule and the wide-node rule, with proofs.
4. The 19-node counterexample, the counts at 20 and 21 nodes, and the slots Conjecture.
5. One question: is this known, and is Theorem J in Huang–Kotzig–Rosa 1982?

Every proof there is by hand, both referees found no gap, and it bears on a published question.

**Who.** First, the authors of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012: it is their Question 6.2.1. Second, Van Bussel, for the root-on-0 data (his Conjecture 6, checked here to 25 nodes). The author decides and sends.

**The project's own gate.** On 8 Dec it was agreed to post nothing until a hypothesis survives or a family not in Gallian's survey is proved graceful ([draft](mathoverflow_draft.md)). §35 and §36 may meet the second condition: no covering result was found for some of their trees, in searches described as moderate. Nobody has revisited the gate.

**What is lost without an outside reader.** A specialist would probably have recognised depth sets and interlaced trees at once. Every referee here is an AI session, so shared blind spots go unseen.

## 6. Structure and debt

**A visitor finds nothing.** The repository is public, but its default branch `main` holds one commit and a two-word README. All 1,485 later commits are on `claude/youthful-keller-1aenwz`. There is no description and no licence.

**README.** 6,310 lines, 74,600 words, 41 sections, no contents list. Sections 12–23 alone are about 50,000 words on earlier family work.

**Stale or conflicting:**

| Where | Problem |
|---|---|
| [`STATE.md`](../STATE.md) | Opens as 18 Dec with candidate H5; the current state starts at line 76 |
| README §41 | Says the 19-node argument is "not refereed"; row 195 has one referee. Same for "balance = parity" there and the scarcest shape in §38 |
| [`LITERATURE.md`](../LITERATURE.md) | Rosa 1967 "not opened" and Kotzig 1984 "not reached"; both were read (rows 190, 197). No rows for Brinkmann, Shiue–Lu, Rosa–Širáň or Chen–Lu–Yeh |
| [`notes/INDEX.md`](INDEX.md) | Covers only `src/attack2`; none of the newer units |
| [`EXPLAINER.md`](../EXPLAINER.md), `web/evidence.json` | Last changed 8 Dec and 23 Nov, although the rules tie `evidence.json` to each extended bound |

**Ledger and README.** I found no result the ledger calls Proved that README lacks. The gap is unrefereed work: `home`, `leg3`, `skel`, `two` and `pair` have no README mention.

**Lean.** Two pieces of §38 are covered (the nest, the order lemma). Nothing from §39–41 is. Theorem J and the balance rule are short, so good targets.

## 7. What to change

**1. Most valuable: write the short note of §5, and make the write-up the second referee's job.**
* *Do:* from now on, referee A attacks; reader B then writes the clean, corrected proof in one file, and it counts as **Proved** only if B's own check passes. Computer-assisted results keep two separate programs. This changes the Proved rule, so the author must agree.
* *Who:* one worker drafts, the helm checks, the author reads and decides on sending.
* *Cost:* two worker units and an evening of the author's time, with no new units meanwhile.
* *In a week:* the rewrite has found at least one error or simplification, and the note is with one specialist or there is a stated reason why not.

**2. Choose one target and require a step.**
* *Do:* before any new unit, the helm writes half a page: the hypothesis, the step, the exact missing lemma, and what result would end the attempt. No new statement that merely implies the conjecture. Choose between (a) maximum degree 3 as a declared goal, and (b) all trees, with shells and slot sets and no α requirement on the inner piece. I would take (b), scored by the builder's rate at 200 nodes.
* *Who:* helm proposes, author picks. *Cost:* one hour.
* *In a week:* at most three units launched, and either the 200-node rate moved by rule rather than search, or one lemma settled.

**3. A 20-minute check before launch.**
* *Do:* search our own notes, LITERATURE and README for the idea under its literature names; put the hits in the brief. First bring LITERATURE and INDEX up to date.
* *Who:* a worker. *Cost:* one unit, then 20 minutes each.
* *In a week:* no referee reports a Classical result that was already in our notes.

**4. Make it findable.**
* *Do:* put the work on `main`; add a description and licence; cut README to two pages plus a contents list; move §7–23 to an archive file; replace STATE's old half; correct the six stale write-ups.
* *Who:* author approves, worker does it. *Cost:* one unit.
* *In a week:* a newcomer finds the proof of Theorem J within five minutes.

## 8. Working conditions for the agents

Worker briefs are not committed, so I infer them from write-ups.

**Friction**

* **Reading load.** STATE opens on 18 December; the current state starts at line 76. The README has no contents list, and ledger rows run to paragraphs. This was my largest cost.
* **Lost material.** A referee had to regenerate the spine table (row 144); the `blocks` hard shapes came from throwaway commands; the Lean setup exited 0 having done nothing (170).
* **Stale clone.** Mine was shallow, two days old, and refused to pull until unshallowed.
* **Closed sources.** The same blocked hosts recur across the literature rows.
* **Conflicting rules.** "Fewer, longer attempts" sits beside 28 units in about 38 hours.
* **Avoidable corrections.** Most hit summary sentences, not the mathematics.

**What goes well.** An exact target, a small counterexample as a legitimate result, the expected answer written first, and a separate checker. The referee brief does this best: fixed verdicts, a time limit, own code.

**Own leads.** Partly. `escape` found its ring rule in its own data, and referees strengthened theorems. But units end at the report; I could not tell whether finders get to follow up.

**Small changes**

1. A one-page start file: current target, live candidates, what is dead, which files to read, blocked hosts, and `git fetch --unshallow`.
2. Commit every brief beside its write-up.
3. No report without its tables, seeds and commands.
4. Reserve about a fifth of each unit for the worker's own lead, and offer the follow-up to the same session.
5. Tell workers what became of their result. The [dry-run brief](../tools/meet/brief_dryrun.md) promised its seats this.
6. End each brief with "what slowed you down?" The dry run asked about its process, and [the answers changed the design](../tools/meet/MEET.md).

For engagement, 4 and 5 matter most.

## What I could not assess

* Actual hours, token cost, or helm messages and worker briefs: not in the repository.
* Whether the proofs are right: I read several arguments but re-derived and re-ran nothing.
* Novelty of anything: I made no literature search.
* `src/rehang`: not pushed when I read (row 199 only).
* I read the ledger in full and README §3–4 and §35–41 closely. The rest of README, the write-ups, most referee reports and the glossary I sampled or searched.
