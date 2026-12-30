# Brief: the surviving star-slicing rule (30 Dec 2026)

**Target.** The induction hypothesis (CLAUDE.md, "Hunt the induction hypothesis"). The author's idea, "partial grace"; first pass by the helm in [`src/stardebt/WRITEUP.md`](../../src/stardebt/WRITEUP.md).
**Rule S.** Every tree has a graceful labelling and an order of slicing end stars off longest paths such that each star's leaves have consecutive numbers and the rest's lengths always
form at most two blocks. No exception to 15 nodes.

**Rule S+ (added 30 Dec, sharper; [`RECEIPTS.md`](../../src/stardebt/RECEIPTS.md)).** Rule S, and each star is one-way: its leaves and the node it hangs on are all above its centre, or all below. No exception
to 14 nodes. Attack S+ first; if it falls, S. One-way at every node is the near α-labelling conjecture (El-Zanati, Kenig, Vanden Eynden 2000; checked to 21 nodes by Grannell, Griggs, Holroyd 2001), so a NO on "one-way" alone would be news in itself.

**Missing step.** (1) Kill it or trust it: an exact solver (constraint or SAT) that can answer NO, on awkward trees at 20 to 60 nodes: many legs of 2, legs of 3, binary trees, combs with long teeth, stars joined at a
node. Coarse first; stop at the first NO and shrink it. (2) If it lives: does it hold for every choice of end? With the next length block always growing at a predictable side? Which sharper sentence still has no exception? (3) What must
be remembered between slices (used numbers, open joints), and does it stay bounded in some description? That decides whether there is an induction.

**Ends the attempt:** a NO on S; or S alive but no sharper sentence that fixes where the next star goes survives 15 nodes.
**Hits.** README §23 (another "debt"), §32 (zigzag trap), §38 (which nodes carry 0); ledger row 36; [`reserve_scan_27dec.md`](../reserve_scan_27dec.md). Literature: two searches, nothing under this name; spend twenty minutes more (transfers, range-relaxed,
arXiv:2611.01340).

**Model: Sonnet** (search and measurement). About a fifth for your own lead. Do not run more than 4 threads. Write to `src/stardebt/SLICE2.md` with a Words table and one picture (a real tree and its linear diagram, same colours).
Report ONCE to the deputy, under 120 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR.
