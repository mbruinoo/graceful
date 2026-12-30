# Odd ideas: cheap tests first (started 30 Dec 2026, after the author's compression idea)

**Why this page.** The author asked what kept us from trying compression earlier. Our habits: a unit needs a named missing step before it starts; labellings were used to test a rule we already had, never looked at as data on their own; and we begin
from the literature. Each is sound for a unit and bad for a hunch. **The habit added:** an odd idea gets a pilot of at most 15 minutes with no brief, no missing step and no literature search. It must produce a number or a picture. Only a pilot that shows something becomes a unit,
and then the usual rules apply. At least one a day, taken from fields that are not graph theory. Results go here, dead ones too.

| idea | from | pilot | state |
|---|---|---|---|
| Choose one labelling per tree so the pile compresses best (the author) | information theory | 8.62 bits per tree at 10 nodes, random 22.58, floor 6.73 | unit running |
| Count labellings with plus and minus signs so that the total is never zero: then a labelling must exist | physics, algebra | two simplest signs, to 10 nodes ([`odd_ideas.py`](../src/compress/odd_ideas.py)): **Fails.** With directions: zero for all trees at 4, 7, 8 nodes (forced by the mirror), and for 1 of 6, 1 of 47, 5 of 106 at 6, 9, 10 | other weights open; the unsigned total over all trees is in [`tree_function_26dec.md`](tree_function_26dec.md) |
| Breed small programs: thousands of tiny labelling programs, keep and mix the best, score on unseen larger trees | evolution | none yet. Score to beat (corrected 30 Dec, second round of [`rulebook`](../src/rulebook/WRITEUP.md)): longest lengths first with the best cutting order and free ties, 1,248 of 1,301 trees at 13 nodes under rule S, 927 under S+; the 857 written here first was the older S+ count | next unit when a slot is free |
| Melt and freeze: shake a large tree's labelling and cool it many times; which nodes settle first, and always in the same place? | metallurgy | none yet | pilot next |
| The tree with the fewest labellings is the hardest | adversary | star 2, then caterpillars, to 10 nodes: the *easiest* trees have the fewest. Already in the literature we read | dead |
