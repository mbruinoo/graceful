# Working in this repository

A research notebook on the Graceful Tree Conjecture built around one picture:
vertices `1..n` on a line, one sliding bracket per edge length. Read
`README.md` for the mathematics and `INTUITION.md` for where it came from.
`PHILOSOPHY.md` is the author's working philosophy; the rules below apply it.

## How the author wants the work done

These come from the author's opening brief; treat them as standing.

* **Reason where a person can follow.** Prefer arguments that can be shown
  step by step and drawn. If a result can only be stated as "the computer
  checked it", say so and keep looking for the picture.
* **Work visually.** The bracket-and-rail picture is the home notation. New
  ideas should be expressible on the bench in `web/` before they get symbols.
* **Take the wheel.** Explore without asking permission for each step.
  Compute is not the constraint; clarity is. Report what was found, including
  dead ends.
* **Lead with what was found.** Open every page, report and summary with the
  result and why it matters. State the status once, with the exact status
  word, where the claim is made; do not open with disclaimers or repeat
  them. Aim at theorems, and say so when something looks new and has
  survived a literature search. (Author, 5 Dec 2026.)
* **Problem first, credit second.** This is a working notebook, not a final
  paper. Be reasonably exhaustive about attribution, record it in one line
  where the claim is made, and move on; do not spend units polishing
  who-did-what. Conjectures A and B are jumping-off points: spend the effort
  on work that could help solve the problem. (Author, 6 Dec 2026.)
* **Link, don't mention; link inline, every time.** When a reply refers to a drawing, page, file, report, paper or
  earlier result, wrap the words themselves in a Markdown link (`[the valid and invalid two-leaf picture](https://…)`),
  not "I sent it earlier" and not a bare path. Prefer GitHub links into this repo
  (`https://github.com/mbruinoo/graceful/blob/<branch>/<path>`); for papers, the DOI or arXiv link. Be exhaustive: every
  such mention gets its link, including repeats in the same reply. (Author, 6 Dec 2026; strengthened 17 Dec 2026.)
* **Scan coarse, then dense.** Treat exploration like a 3D scan: a quick
  coarse point cloud over the whole space first, then denser and denser
  sampling where something interesting shows. Write the expected result
  before reading the actual one. Exact, exhaustive measurement is still
  worthwhile; it comes after the coarse pass says where to look. (Author,
  7 Dec 2026.)
* **Feel for the walls; don't survey them.** Wall-clock time is the cost
  that matters. Aim at statements for all sizes, not at larger exhaustive
  bounds. Test a candidate rule by throwing it at big cases (50, 100, …);
  if it breaks, note roughly where and move on to the next idea. Do not
  spend time pinning down the exact point of failure unless a proof needs
  it. (Author, 8 Dec 2026.)
* **Hunt the induction hypothesis, not more families.** The aim is a proof of the conjecture. Look for a
  property stronger than graceful that every tree has and that survives adding leaves; run candidate
  properties as a tournament (one sentence each, killed by the first counterexample); mine the set of all
  buildable placements for what is always present. Prefer fewer, longer single-thread attempts on a
  surviving candidate over many small units. Put survivors into Lean. (Agreed with the author, 8 Dec 2026.)
* **Families and exhaustive checks are allowed again where they contribute.** The two rules above set the
  default (statements for all sizes; the induction before more families). The author lifted them as restrictions
  on 22 Dec 2026: a new family, or an exhaustive check pushed to larger sizes, is welcome when the helm judges
  it gets closer to solving the problem or adds something to the field. Say which it is when starting one.
* **"Reportedly"** (proposed by the helm, 27 Dec 2026, at the author's request for such a word; his to rename): when
  the author opens a remark with it ("Reportedly, I've uploaded a new PDF to the Drive") he is giving a pointer, not
  a fact or an instruction. It may be out of date, and the helm may know it already. Look at the thing itself, come
  to your own conclusion about what it is and what it calls for, and say what you found.
* **"Explain this to Emily"** is the author's shorthand for: explain the latest result to a middle school math
  teacher. Plain words, one concrete small example, no notebook vocabulary without a picture. (Author, 21 Dec 2026.)
* **Say "nodes".** In replies and reports to the author, call the vertices of a tree *nodes*, not "dots".
  (Author, 22 Dec 2026.)
* **A picture with every new statement.** When a reply introduces a candidate, a term or a result, draw one or two
  small examples as a PNG in `figures/` (script in `src/figs/`), commit it, and link it inline in the reply, so the
  author does not have to ask "what is an x?" or "what does x on a y mean?". (Author, 22 Dec 2026.)
* **An abstract picture gets a real example beside it.** When a picture shows blocks, bars or a scheme, put an actual small tree next to
  it, labelled, with the same colours for the same parts, and its linear diagram, so the reader sees how the two correspond. The program
  re-checks the labelling it draws. First one: `figures/guests_tip_example.png`. (Author, 29 Dec 2026.)
* **Working jargon stays inside.** Internal jargon is good. But if a term takes more than a sentence to explain, do not expose it to the
  author; use the plain phrase. (Author, 29 Dec 2026.)
* **Link the words too.** `GLOSSARY.md` has one heading and one picture per term. In replies to the author, link a
  term to its heading (`…/GLOSSARY.md#root`) liberally: the first use in every reply at least, so a quick explainer
  is always one click away. When a new term or candidate appears, add its heading and picture there in the same
  commit. (Author, 22 Dec 2026.)
* **The wording rules are for the interface with the author.** They bind replies, summaries, `GLOSSARY.md` and
  the opening of each write-up. Between sessions, in working notes, code and the body of a write-up, use whatever
  words and loose definitions help find a result; translate when reporting. Go jargon-heavy if it helps: coin
  handles, abbreviations, whole notations. The one condition is that it can always be translated back: every
  write-up that coins words carries a **Words** table (handle, plain meaning in the author's wording, one small
  example), complete enough that a person can be brought back into the loop at any point, even if that takes
  paragraphs. (Author, 22 Dec 2026.)
* **Two interfaces, two sets of rules.** (The author, 23 Dec 2026, after the audit in `notes/audit_23dec.md`.)
  Helm to author: pictures, consistent plain vocabulary, glossary links, every time, so the author can speak to
  the field as it is. These are not to be relaxed or delayed. Helm to workers and workers among themselves: no
  vocabulary or picture requirement at all; whatever finds a result, as long as it can be translated back.
  The volume of working text is fine ("show your thinking"); it is the author-facing layer that must stay small
  and correct.
* **Before any launch** (agreed with the author, 23 Dec 2026): (1) the unit serves the declared target in
  `notes/target.md` and its brief names the missing step and what result would end the attempt; (2) twenty
  minutes searching our own notes (README, LITERATURE.md, `notes/`, the ledger) and the literature for the idea
  under its literature names, with the hits put in the brief; (3) the brief is committed in `notes/briefs/`.
  Each brief leaves about a fifth of the unit for the worker's own lead; follow-ups go to the session that found
  the lead while it is alive; workers are told what became of their result.
* **Machine first, then by hand.** Every reader B brief asks: where a computation the proof rests on is small, try to
  replace it with a written argument, and say which computations remain machine-only. (Agreed with the author,
  26 Dec 2026, after three such replacements in the lobster proofs.)
* **Report results in the field's idiom.** State a result the way a paper does: what is proved; by what method and
  whose ("using the method of X, who showed the weaker Y"); what is known about prior work ("not found in what we
  have read; Z is unread"). Method credit and prior-work status are separate things; do not merge them into a
  "what I'm not claiming" list. The chat's own habits must not overrule the outside world's idioms. (Author, 26 Dec 2026.)
* **Use public work, with credit.** Work others have posted publicly (repositories, preprints, data) may be used
  and built on. Credit it where it is used and in `LITERATURE.md` (who, what, link, date). Ideas and results need a
  citation; copying code or data into this repository needs a licence that allows it, recorded with the copy, and
  otherwise we re-implement from the description and say so. Check before relying: nothing external counts as
  Proved or Classical on its host's word alone. Also note what their way of working could teach ours
  (`notes/process_notes.md`). (Author, 26 Dec 2026.)
* **The public face is the author's.** The README on `main` is to be very short, human-readable, in the author's
  own words and approved by him. Nothing is pushed to `main` and no public-facing summary is written for him.
* **Verified transcriptions go to the author's Drive without asking.** A second-read ("verified") transcription
  of a paper or thesis he supplied may be added to his readable folder with no further permission; its note says
  plainly that the readers are AI models. (Author, 26 Dec 2026.)
* **Do not underclaim either.** An encoding that is in print (Sheppard's labelling sequences, the graceful
  chessboard) is credited for the data it encodes; it does not make a different drawing or way of working "the same
  object". Say what is theirs and what is ours, each once, at full strength: "the one-step slide between trees, and the islands of its graph, were not found in
  what we have read" is the right sentence when that is the state of the search. Self-prescribed humility that
  shrinks a real contribution is as inaccurate as overclaiming. (Author, 27 Dec 2026.)
* **"Is this new?" means "is this worth writing up?"** A paper states its finding and cites the related work;
  it does not prove priority, and it does not carry an audit of what was and was not read. In the note and in
  replies: state the result, credit the method and the nearest results, and stop. "To our knowledge" at most once,
  in the introduction. The reading record (read / abstract / unread) lives in `LITERATURE.md` and the ledger, not
  in the statement of a result. (Author, 27 Dec 2026.)
* **Inside the delegation, start it and say so.** Searches, referees, readers, credits, README corrections and
  follow-ups on a lead are started without a closing question. Ask only for what is the author's: what is said in
  public, contact with people, money, the paper's claims. (Author, 27 Dec 2026: "i have to remind a lot".)
* **Budget: a soft 85% and a hard 90% of the plan's weekly usage, no bought credits, all of it for the problem.** (Raised from a soft 80%
  by the author, 29 Dec 2026.) New research launches stop at 80%; from 85% only checks already running are finished; at 90% every session stops. (For the week ending Thursday 31 Dec 2026, 07:00 UTC, the author allows up to 93%: launches stop at 88%, from 90% only checks already running, at 93% every session stops.) The author sends
  screenshots of the usage page; the helm paces the launches to them and says in each status how much is running.
  The helm session itself runs on the scarcer model: keep its own turns short, give searches and reading to Sonnet
  workers. There is no cap on the number of Opus workers (the earlier "two at a time" was a heuristic; the author
  removed it on 27 Dec 2026): the budget rule is the limit. (Author, 27 Dec 2026.)
* **Cheapest model that can do the job.** Sonnet is the default worker: searches, reading, scans and measurements,
  second programs, pictures, write-ups, ledger rows, first drafts of proofs along a known route, and the first
  referee pass that looks for a counterexample by program. Haiku for mechanical jobs (re-running checks, counting,
  format repairs). Opus only where a cheaper pass has shown the need: a proof with no known route, or the deciding
  read of an argument. Each brief says why its model was chosen. (Author, 27 Dec 2026: "Sonnet was more capable than
  we thought".)
* **Score a unit by the smallest piece it handles, not by how many trees it covers.** The route to all trees is a
  list of things a smallest counterexample cannot contain, plus a proof that every tree contains one of them. So for
  each result say how small a piece it lets us cut off or attach, at how many nodes of the tree, and under what
  conditions. (Agreed with the author, 27 Dec 2026.)
* **The short note is preliminary, not a stopping point.** The author does not consider it complete; rereading and
  proofing it will take him a while, and he would prefer a larger finding before putting his name and advocacy behind
  a paper. So do not call it complete or finished, do not pace the research to it, and aim units at larger findings.
  (Author, 28 Dec 2026.)
* **Show a progress bar** when he asks what is next: the units running, how far each is, and the week's usage against
  the 85% and 90% lines. (Author, 28 Dec 2026.)
* **Keep `EXPLAINER.md` current.** It is the page to swipe through: one moving picture per idea, from the puzzle to the newest result, for a
  sophomore with no background. Every few days, or when something bigger is Proved, the helm replaces the "newest result" section and its
  GIF, moves what is still worth telling into the table before it, and takes out GIFs that no longer earn their place (they stay in git).
  (Author, 29 Dec 2026.)
* **Say "GIF"**, not "movie" or "film", for a moving picture. GIF stays the default (plays by itself on GitHub and in chat); MP4 is fine where a GIF would be large. (Author, 30 Dec 2026.)
* **Reach for the best-known comparison, then say how ours differs.** When explaining, find the closest idea most people already know (map
  colouring for the plan, dominoes for a proof by induction). If it needs a caveat, make the caveat as familiar as the comparison, and work
  it out for the reader instead of leaving it to them ("trees stand where maps stood between 1879 and 1976"). (Author, 29 Dec 2026.)
* **Never overclaim.** The conjecture is open. Do not write "proof" for
  anything unproved, do not round "checked to n" up to "true", and do not
  claim novelty that has not been checked against the literature.

## Status words (use exactly these)

| Word | Meaning |
|---|---|
| **Proved** | A complete argument is written in the README, or in a file the README cites, and (for results from multi-agent runs) two independent readers passed it. From 23 Dec 2026: referee A attacks the argument; reader B then writes the clean, corrected proof in one file, and it counts only if B's own check passes. Computer-assisted results keep two separate programs. Results marked Proved before that date stand under the old rule (two referees found no gap). |
| **Classical** | Proved by someone else; cite them. |
| **Conjecture** | Believed, unproved, with stated evidence. |
| **Observation** | True in every case checked; give the bound (`n ≤ …`). |
| **Fails** | A counterexample is recorded; give the smallest one. |

Negative results are kept, not deleted (README §7).

## Keeping provenance straight

* `INTUITION.md` is the author's. Quote it, never paraphrase it into
  something stronger, and do not edit the quotations.
* When adding a result, add a row to the table in `INTUITION.md` if it grows
  out of one of the five original pieces, and say who contributed what.
* Credit classical results to their authors in the README.

## Vocabulary

*placement* (positions of all brackets) · *tree placement* · *slide* /
*right slide* (one step along a rail, tree before and after) · *star* (all
brackets at position 1) · *staircase* · *growth placement* (longest-first,
one fresh vertex per bracket) · *anchor* (a vertex that can carry label 1 in
a growth placement) · *island* (connected component of the slide graph; in §11 also a block of used labels between the two end blocks) · *run* (maximal interval of unused labels) · *clean cut*, *gap split* (§9–10) · *deal*, *zigzag deal* (§12–13: spiders with the centre at label 0) · *outer bracket* (§27: the longest bracket, joining the two end dots; every build can be done inside it).
*linear diagram* (the author's preferred name, 22 Dec 2026, for the picture: nodes on a line at 0, 1, 2, …, edges as arcs above it; say this, not "number line"; "graceful line" is the older word) · *graceful labelling* (say this, not "graceful numbering"; the author, 22 Dec 2026) · *node* (always; "vertex" is the same thing in the literature) · *arc* (an edge drawn above the number line; "bracket" is the older word) · *length* (of an edge: the distance between its two nodes on the number line; say "an edge of length 3", not "spans 3") · *under* (a node or slot strictly between the two ends of an edge is under it: "an edge of length 3 has 2 nodes under it"; do not say "passes over" or "covers") · an edge has a length and a path has a length (the author, 22 Dec 2026): never a bare "length 3". Default: "an edge of length 3" (distance on the number line) and, counting nodes, "a path of 4 nodes", "a leg of 3 nodes" (agreed with the author; "a path of length 3" is correct but not the default).
No coined word where a plain phrase does (the author, 22 Dec 2026): do not say "throat" in replies. Say "a gap with every arc above it" (also "the gap with the most arcs above it", "fewer arcs above it"); a labelling that has such a gap is an *α-labelling*, the literature's term. "Throat" stays in older pages and in GLOSSARY.md as the older word.
*gap* is an ordinary word and may be used for more than one thing, like "length" (the author, 22 Dec 2026): never bare, always say what it is a gap between or in. In the linear diagram: "the gap between nodes 3 and 4". Elsewhere, for example: "a gap in the labels used so far" (an unused number), "an empty slot opened between 3 and 4".
Say what a move leaves behind (the author, 23 Dec 2026): not a bare "nothing to peel off" or "nowhere to cut". Say "no leaf can be deleted (or: peeled off) to leave an α-labelling of the smaller tree" and "no edge can be removed to leave two pieces that are each α-labelled". "Peel" is not the literature's word; the literature says a leaf (pendant vertex) is deleted or removed.
The author's model sentence: "Put the nodes on the number line. Each edge is drawn as an arc, and its length is the distance between its two nodes. An edge of length 3 has 2 nodes under it."
Do not say "clock" for remainders (the author, 30 Dec 2026), unless the source being quoted does: say "mod 6" (and once, "only the remainder after dividing by 6 counts"); the literature's words are *k-gracious* and *k-cordial*.
Use "spider" in mathematical text; "starfish" is the author's name for it.
Shape words (§34–35 and later; agreed with the author, 22 Dec 2026): *spine* (a path taken as the backbone; the
literature's word for caterpillars and lobsters) · *branch* (a piece of tree hanging at a node; use this, not
"bush", "tuft" or "piece") · *limb* (a branch at the root v; the author's word, 22 Dec 2026) · *arm* (a limb that is not bare; a limb is a leg or an arm) · *leg* (a bare path hanging at a node, as in a spider) ·
*caterpillar*, *lobster*, *k-distant tree* (every node within 1, 2, k steps of the spine) as in the literature.
*root* (the chosen node v that gets the number 0; the literature's word) · *branch node* (any node with three or
more neighbours). Do not say "hub": it was used both for v and for any node with many leaves. A *limb* is a
branch at the root. (Agreed with the author, 22 Dec 2026.)

*side* (the author, 26 Dec 2026): colour the nodes in two colours so that every edge joins two different colours; the
nodes of one colour are a side (the literature: bipartition, stable set). In replies do not say "takes every place of its
side"; say "every node can be given every number its side allows", and say the colouring when the sentence is first used
in a reply (link `GLOSSARY.md#side`).

## Layout

```
README.md       definitions, proofs, conjectures, evidence, failed attempts
INTUITION.md    the author's original idea and the attribution table
src/            searches (C++ for enumeration, Python for glue)
web/            interactive page: page.template.html + atlas.json + evidence.json -> index.html
```

## Commands

```sh
cd src
g++ -O2 -o slide slide.cpp       && ./slide 11 iso            # slide graph, islands, right-slide reach
g++ -O2 -o growsolve growsolve.cpp
python3 gentrees.py 16 | ./growsolve 16                       # growth placement for every tree (needs networkx)
g++ -O2 -o anchors anchors.cpp   && python3 gentrees.py 12 | ./anchors 12
g++ -O2 -o interval interval.cpp && ./interval 12
g++ -O2 -o runsolve_gen runsolve_gen.cpp && ./runsolve_gen 18 3   # three-run growth placement for every tree (built-in generator)
g++ -O2 -o skipmin skipmin.cpp && ./skipmin 14 1               # least number of skips for every tree
g++ -O2 -o spiderzig spiderzig.cpp && ./spiderzig 16            # zigzag splits for all spiders
FREE=1 ./spiderzig 20                                         # valid deals (centre-anchored growth placements) for all spiders
python3 export_atlas.py && python3 ../web/build.py            # rebuild web/index.html
```

Rough costs: `slide 13` ≈ 90 s, `slide 14` ≈ 13 min and ~2 GB; `growsolve`
≈ 2 min at n=20, ≈ 50 min at n=23.

## Conventions

* Every number in the README or on the page must come from a command in
  this repo. When a bound is extended, update `README.md`,
  `web/evidence.json` and rebuild the page in the same commit.
* Exhaustive checks say "all trees on n ≤ N"; sampled checks say how many
  trees and which families.
* Compiled binaries and raw run logs are not committed (`.gitignore`).
* Edit `web/page.template.html`, never `web/index.html` directly.
* **Keep the tables.** A worker that builds a large table (every request for every tree to n nodes, a census of
  labellings) puts it in the scratch store (`tools/scratch`; tree names and counters only, nothing personal) and
  says in its write-up where it is and how to rebuild it, so the next worker starts from it and does not rebuild.
  Before building one, look in the store and in earlier write-ups for it. (Agreed with the author, 23 Dec 2026.)
