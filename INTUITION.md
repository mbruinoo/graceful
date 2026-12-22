# The original intuition

This file records the idea this repository started from, in the author's own
words, so that it stays distinguishable from everything built on top of it.
**Nothing below the quotations was part of the original idea.**

## In the author's words

From the message that opened the project (22 November 2026), unedited:

> I have toyed with the Graceful Tree Conjecture in undergrad, and came to the
> insight that the problem can be represented as a horizontal line of nodes
> listed 1 through n, with "brackets" of each edge length 1 through (n-1) that
> can be slid between each. "Starfish" graphs and other trivial configurations
> are the starting point while establishing basic sliding rules seem like the
> key to unlock this. Yet I am not able to fit the full context of the problem
> in my mind to finish see the proof through.

And on how the reasoning should be done:

> The best solutions are ones that can be shown logically to humans; thinking
> of your reasoning as a many-dimensional graph, the parts that flow through
> human cognition and intuition tend to produce the best results. Working
> through this visually has helped enormously.

Later, on the growth conjecture's leaf-by-leaf form: *"Worth trying?"* — the
question that led to section 7 of the README.

On 22 Dec 2026, after seeing the loop move of `src/pdstep`, the author added a piece that "connects to an
intuition I had when I was studying this in undergrad, though obviously underexplored: remapping edges as nodes
and vice versa", and wrote it down as:

> This will likely be solved by a series of clever maneuvers. One example, rewriting the graph in the form of
> edges as nodes, mapping the two together. Though I'm not sure how to use that to piece together to solve the
> final puzzle.

## The five pieces of the intuition

1. **The line.** Vertices are the numbers `1..n` laid out left to right.
2. **The brackets.** One bracket for each length `1..n−1`; an edge *is* a
   bracket.
3. **Sliding.** Brackets move; the right "basic sliding rules" are the key.
4. **Start from the trivial shapes.** Stars / starfish first, then slide away
   from them.

5. **Edges as nodes.** (Added by the author, 22 Dec 2026.) Rewrite the graph with edges as nodes and map the
   two together.

Plus a method: keep it visual, and keep to arguments a person can follow.

## What each piece became

| Original piece | What was built on it | Who |
|---|---|---|
| The line and the brackets | The exact model: placement `(p_1..p_{n−1})`, one rail per length, `(n−1)!` placements, each one a graceful labeling (README §1) | formalised by Claude; known in print as Sheppard's sequences / graceful chessboards |
| "Basic sliding rules" | The slide rule (Lemma 1); the slide graph; its islands; right slides (README §2, §4) | Claude |
| "Starfish and other trivial configurations are the starting point" | The star as the origin of every route; the right-slide conjecture (Conjecture A) | idea: author; statement and evidence: Claude |
| Sliding from trivial shapes | Staircases = caterpillars, and right slides reach all of them (Theorems 2–3). The labeling itself is Rosa's, 1967 | Claude, restating a classical result |
| "Shown logically to humans… visually" | The interactive bench in `web/`; proofs written to be watched | Claude, to the author's brief |
| Sliding from trivial shapes | Theorem 9: growth plus "all brackets jump one point" forces a staircase (grid proof) | Claude |
| — (not in the original idea) | Growth placements and the growth conjecture (Conjecture B); anchors; the gluing lemma; the interval variant; the root form (Theorem 7); clean cuts and gap splits (Lemma 8, §10); the three-run conjecture B3 (§11); the offset rule for skips (§14); fattening and the spider rules (§15, found by a multi-agent run and refereed) | Claude |
| "Starfish and other trivial configurations are the starting point" | Stems ending in hubs (§20): tile the cells `1..2J` with one bracket of each length, then each hub deals every `J`-th label; one tiling builds every hub size (Theorems 20.1, 20.3, Lemma 20.4); the hub-set rule gives every number of stems `J ≥ 3` and every hub size `M ≥ 2` (Theorems 20.6–20.8); hub size 1, the spiders with legs of length 3, for every number of legs (Lemma 20.10, Theorem 20.11); inserting a row at a seam gives hubs of unequal size (§21, Theorem 21.5); for longer stems a finite core at the two ends gives every hub size (§22, Lemma 22.1), with an explicit rule for stems of length 4 and every odd number of stems (Theorem 22.8) and, with Theorems 22.13–22.15, for every number of stems (Theorem 22.16); on stems of length 4 the extra leaves can be dealt to any hubs whose shifts are the jumps of one permutation, which gives hubs of unequal size (Lemma 22.17, Theorems 22.19, 22.20), and the same free dealing on stems of length 2 gives further patterns (Theorems 21.8–21.10) | question and direction (hand-followable builds for these trees): author; rules found by helper agents coordinated by Claude; refereed by independent referee agents (two per theorem); write-up: Claude |
| "Starfish and other trivial configurations are the starting point" | Stacking (§15, Theorem 15.1): any starfish with a build on `m` edges, plus any `k ≥ 2m+1` legs of length 2, has a build, so it is graceful; fewer than `2m+1` can never be stacked. Same for any odd number `k ≥ 2m+1` of legs of length 3 (Theorem 15.2). For legs of any lengths the coin bound says how few legs can stack; mixes of 2s and 3s go below `2m+1`; one long leg among short ones does not stack once it passes an explicit bound (Long-Leg Theorem; Conjecture TB fails at every offset). One long leg plus an odd number `k` of legs of length 2 has a build whenever `L + k ≡ 1 (mod 3)` (Theorem 15.3) | idea of starting from starfish: author; idea (7 Dec 2026) of building on the grid and carrying what is missing forward to be settled by later legs, which led to Theorem 15.3: author; statement, constructions and proofs: Claude with helper and referee sessions (7 Dec 2026) |
| "Rewriting the graph in the form of edges as nodes, mapping the two together" | With a node v on slot 0, each other node owns the bracket towards v; node number ↦ bracket length is a permutation π of `1..n−1`. Re-hanging the nodes of one cycle of π on v keeps the line graceful, and repeating ends at the star (`src/pdstep/WRITEUP.md` §1; argued, referees pending). Candidate C5, cycles of length at most 5 suffice: true for all trees on n ≤ 18, **fails** at 149 nodes on the path (referee cycle_B, ledger row 104); the author predicted on 22 Dec 2026 that no fixed bound would hold | idea of mapping edges to nodes: author; π itself is Gnang and Wass's "permutation basis" (arXiv:1808.05551, arXiv:2202.03178), found independently by the PD-step worker (Claude); the cycle move and C5: the worker; not found in a literature pass (ledger row 103) |

## A later way of presenting it: draw the edges to scale

Added 22 Dec 2026. The author's explainer ([`tools/relay/explain.html`](tools/relay/explain.html)) opens with a
shortest-path question: with distances written on the edges the answer is hard to see; with the edges drawn to
scale it can be seen at a glance. The same move is then applied to graceful labelling: put the nodes on a line,
so that an edge's label is the distance between its two nodes. The author's words, as relayed by the session
that built the explainer:

> becomes a lot easier if you assign distances to things

And the author's caveat on where this belongs in the story, in their own words (22 Dec 2026):

> Dijkstra (sp?) isnt how i initially was inspired to do this, but the geometric piece is

So the shortest-path example is a way of presenting the idea, not its origin; the geometric step (a label drawn
as a length) is part of the original inspiration.

## A note on the name "starfish"

In the literature a star with its arms lengthened is a **spider**. Spiders are
not known to be graceful in general, so the author's starting shapes are an
open problem in their own right, not a trivial case.

## What turned out to be known already

A literature pass after the first rounds (README §5) found that two pieces
exist in print under other names. The author arrived at the first
independently; Claude re-derived the second without knowing of it.

* The line-and-brackets picture is the "labelling sequence" of Sheppard
  (1976) and the "graceful chessboard" of Haviar and Ivaška (2015).
* Placing edge labels longest first, each on a vertex whose parent is already
  labelled, is the backtracking order of Horton (2003) and Fang (2010).
* A later literature pass (README §19) found more: the conjecture that every
  tree can be built this way (README Conjecture B) is Horton's "edge search
  conjecture" (2003), which Horton checked for all trees on up to 29
  vertices. An earlier version of this file and of the README said it had
  not been found in print; that was wrong.

Sliding as a move between placements was not found. Of README §7–11, the
growth conjecture itself is Horton's; the other items marked proved or
conjectured there were not found (by a web search only).

## Attribution in short

* The representation (line, brackets, sliding, start at the star) and the
  insistence on visual, human-followable reasoning are the author's.
* The formalisation, the proofs, the searches, the two conjectures and the
  write-up were produced by Claude (Anthropic's AI model) in one
  extended session directed by the author.
* The classical results used belong to their authors (Rosa; Hrnčiar and
  Haviar; the α-labeling composition), as cited in the README.
