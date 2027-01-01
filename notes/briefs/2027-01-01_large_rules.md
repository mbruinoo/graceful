# Brief: large number rules

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Follow-up of [fresh eyes](../fresh_eyes.md) §5, same session, stronger model (its own lead; no known route).

**Where we are.** A rule that accepts every labelling is either a shift, or adds at least about half as many nodes again. The stretch by an odd k is one that works; it needs branches that repeat. **Question:** which trees T have inside them a smaller tree from which a large rule reaches T, whatever its labelling? Is there a supply of large rules rich enough that *every* large class of trees holds one?

**Leads, in this order**
1. **x → ax mod N** (N ≥ 2m − 1). An edge of length D goes to one of two lengths, t or N − t; which one depends on the labelling. So fill both: what new nodes and edges complete it for either outcome? (Compare the odd stretch: it works because the block of lengths is the same read both ways.)
2. **Stretch with unequal blocks.** In Theorem A every node gets k copies. Can some nodes of T′ get more, some fewer, with the lengths still filling up? What must be equal, and what may differ? The aim is to need *less repetition*: a tree where the branches only have to agree roughly, or only in size.
3. **Mix:** a stretch for the part that repeats, free leaves or an α-piece at v for the rest; and the stretch used backwards (T known, T′ wanted).
4. **The wall at 3m/2,** if cheap: a hand proof for s < ⌊(m−1)/2⌋.

**Measure of progress:** the share of all trees to 14 nodes or so, and of random trees at 50, that some step "large rule or shift or leaf on v" takes to a smaller tree with v kept. Write the expected share first. State in one line what the trees *not* reached have in common.

**Ends the attempt if** every large rule found needs branches repeated exactly. **Report** `notes/large_rules.md`, result first, with one real small tree beside its linear diagram.
