# Brief: a GIF that tells a layperson what the paper provides (27 Dec 2026)

The author asked: "is a gif available for a layperson explanation of what our paper provides?" None is.
`figures/lobsters_who_proved_what.gif` (script `src/figs/lobsters_who_proved_what.js`) is the nearest, but it
uses "graceful" and "α-labelling" without saying what they are. Target served: the short note
`notes/note_placement/note.md` ("α-labellings of subcubic lobsters"), Option A in `notes/target.md`. Missing step:
a picture of the main theorem that needs no vocabulary. Ends when the GIF is committed and looked at frame by frame.

Reader: a middle school mathematics teacher ("explain this to Emily" in CLAUDE.md). Plain words, one small
example, no word used before it is drawn. Say "nodes", "edges", "arc", "length", "linear diagram".

## Storyboard (about 30 s, loops; reuse the style and helpers of `lobsters_who_proved_what.js` and `front_gifs.js`)

1. A small tree, drawn as a tree: one lobster with at most 3 edges per node, 9 to 11 nodes, that HAS an
   α-labelling (take a real one: find it by program, do not make it up). "A tree: nodes joined by edges, no loops."
2. Number the nodes 0, 1, 2, …; write on each edge the difference of its two numbers. "The puzzle: number the
   nodes so that the differences are 1, 2, 3, …, each exactly once." Tick the differences off one by one.
3. The nodes move onto the number line at their numbers; edges become arcs. "On the number line the difference
   is the length of the arc." (As `front_tree_to_line.gif`.)
4. "Since 1967 nobody knows whether every tree can be numbered this way."
5. Back to shapes: "A lobster: a path, with short branches of at most two edges." "Ours have at most 3 edges at
   every node."
6. The result: "Every such lobster can be numbered, and in a stronger way: one gap between two neighbouring nodes
   has every arc above it." Highlight the gap in the linear diagram of the example. Then: "Except five small trees
   and one family, which cannot." Show the five (from `figures/subcubic_alpha_exceptions.png`, script in `src/figs/`).
7. "And the two ends of the path can be put on numbers we choose, so pieces join into larger trees." One joining
   frame (as frames A, B of the existing GIF). Add in small type "under the conditions in the paper".
8. Credit frame, small: the puzzle, Rosa 1967; these lobsters can be numbered, Younso 2026 (preprint); the
   stronger numbering with the exact exceptions and the chosen ends, this notebook 2026 (computer-assisted).

Statements must match the note's Theorem 1 and Theorems 4, 5 and README 43.3, 43.1, 43.2, 43.4, 44; overclaim
nothing (the general puzzle is open; the placement of ends has conditions). Every number and labelling shown is
produced by the script and checked in it (differences distinct; the gap under every arc).

## Deliver

`figures/paper_for_everyone.gif` (1000 px wide, under 3 MB), script `src/figs/paper_for_everyone.js`, a still
PNG of the result frame, and a GLOSSARY.md pointer if a fitting heading exists. Look at every frame yourself
before committing. About a fifth of the unit is yours: if a better order or picture occurs to you, make that
version too and say which you prefer.

One Sonnet session; report ONCE to the parent (the new helm). Branch `claude/youthful-keller-1aenwz` only; pull
(`git pull --no-rebase --no-edit -q origin claude/youthful-keller-1aenwz`) before push; nothing to main; no PR.
Do not edit `FRONT_PAGE.draft.md`.
