"""Sanity: the checker must reject wrong walks, and the sweep must hit every plan class."""
import walk, collections
from walk import simulate, Fail, multisets, plan
# 1. beta = 0 must fail exactly when the text's cost is 1
cls = collections.Counter()
for k in range(1, 8):
    for ms in multisets(k, 5):
        s = list(ms); O = sum(x % 2 for x in s); E = k - O
        turns, gad = plan(s, 1)
        try:
            simulate(s, 0); c = 0
        except Fail as e:
            c = 1
        cls[(("O0" if O == 0 else "O>=1"), "E%%4=%d" % (E % 4), "gadget" if gad else "-", "cost%d" % c)] += 1
for kv in sorted(cls.items()): print(kv)
# 2. mutation: flip the gap choice of one H+ step -> checker must complain
orig = walk.Placement.insert
cnt = {"n": 0, "caught": 0}
for ms in [(1, 2, 3), (2, 2, 2), (3, 3, 3, 3), (2, 4, 1, 5, 2)]:
    for bad_at in range(1, 12):
        calls = {"i": 0}
        def ins(self, g, recv, _o=orig, bad_at=bad_at, calls=calls):
            calls["i"] += 1
            if calls["i"] == bad_at:
                return _o(self, g + 1 if g + 1 <= len(self.lab) else g - 1, recv)
            return _o(self, g, recv)
        walk.Placement.insert = ins
        try:
            simulate(list(ms), 1)
            r = "passed"
        except (Fail, AssertionError) as e:
            r = "caught"
        except Exception as e:
            r = "caught(" + type(e).__name__ + ")"
        cnt["n"] += 1; cnt["caught"] += r.startswith("caught")
walk.Placement.insert = orig
print("mutations", cnt)
