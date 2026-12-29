# Brief: referee A on THREE_STEPS (cubic trees within 3 steps of a spine, ten letters) (29 Dec 2026)

**Target.** `src/cubic3/THREE_STEPS.md`: trees with at most 3 edges per node, every node within 3 steps of a leaf-to-leaf path P, no node of P carrying the full two-level fork (letter `k`), have an α-labelling
except the five lobsters `ie je ke adae aiae` and the parity trees. A first infinite class beyond lobsters. **Missing step:** nobody but its author has read it.
**Model: Sonnet**, a new session: known method, the first referee pass looks for a gap or a counterexample by program. About 4 hours. The full fork (open, §5) is not to be refereed.

Write your list of expected weak places before reading the code. You may read the page, `notes/proofs/lobster_deg4_one_file_B.md` and the rows; **write your own programs from the text before opening any program in `src/cubic3/`.**
1. **The words.** Is every tree of the class a word over `eabcdfghij` for some spine? Check by hand, and count the trees of the class for 5 to 20 nodes by a definition of your own against the words up to isomorphism.
   Which spine must have no `k`: "some path" or "every longest path"? Make the statement say exactly what is proved. Check the letter table (leaf counts, node counts) and that the five exceptions are written correctly.
2. **The joins.** Prove the ring join, turning round, the cap stretch and the far end leaf for these letters; test each on 1,000 random instances from the definition.
3. **Dropping larger sets.** Is the state (rows part-way, parity state, node count up to 22) complete, and is the dominance rule as applied safe? How are empty sets treated?
4. **Your own walk** over `eabcdfghij` from the rows: own reader, own join, own order. If memory is the wall, look for a smaller sub-table that still accepts everything and save it (method: `src/lobster/deg4/small/`).
5. **Parity.** By hand: the parity trees of the class are exactly `(eb)^t e e`, t odd; the walk excuses no more.
6. **At most 22 nodes:** your own complete search of every tree of the class; confirm the five lobsters and the parity trees have no α-labelling and nothing else.
7. 1,000 whole trees built by YOUR program, 23 to 1,000 nodes, tested from the definition.
8. **Prior work, one hour**, standard web search and LITERATURE.md: α-labellings or graceful labellings of k-distant trees, 3-distant trees, subcubic trees; Morgan's thesis; Brinkmann, Crevals, Mélot, Rylands, Steffen 2012
   (quote Question 6.2 exactly and say what of it this answers). List hits with links.
Report in `tools/meet/referee/three_steps_onA.md`: verdict first (stands / stands with repairs / gap), then each point with what was checked and what was not; what remains machine-only. Repairs of wording may be made
in the page; a gap is described, not repaired. **Ends if:** a counterexample or an unsafe drop: report at once. Report ONCE to the deputy, under 200 words. Branch `claude/youthful-keller-1aenwz` only; pull before push;
nothing to main; no PR; rows in the scratch store (never print the token). Never write Proved. A fifth is yours.
