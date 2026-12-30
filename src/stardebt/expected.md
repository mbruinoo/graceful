# Star debts: expected results, written before the run (30 Dec 2026)

Idea: the author's handoff "partial grace". Slice the star at an end of a longest path off a graceful labelling; the rest owes k + 1
numbers and k + 1 lengths, and the number a of the node where the star hangs matters too.

1. No single debt (numbers, centre, joint) is one every rest can owe, except at tiny sizes.
2. The least number of debts such that every rest can owe one of them grows with the size of the rest, slowly.
3. "The rest is graceful on its own" (all debts are the longest lengths and a block of numbers) fails early as a rule for the whole slicing.
4. Rules on lengths alone survive longer than rules on numbers alone; rules on both die by 10 nodes.
5. "The star's centre has the smallest or largest number left" survives one slice, fails for the whole slicing.
