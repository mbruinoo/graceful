# framereg.py: frame of frame.py + regularity objective over domino runs.
import sys, json
from frame import solve_frame
from view import show as vshow
def mkobj(rules):
    def obj(md, y, J):
        dom = {}
        for (b, l, t), v in y.items():
            if l == b + 1: dom.setdefault(b, {})[t] = v
        zs = []
        for (p, d) in rules:
            for b in dom:
                if b + p not in dom: continue
                for t, v in dom[b].items():
                    if t + d in dom[b + p]:
                        z = md.NewBoolVar(""); md.AddImplication(z, v); md.AddImplication(z, dom[b + p][t + d]); zs.append(z)
        md.Maximize(sum(zs))
    return obj
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]); k = (J - 1) // 2; Q = 3 * k + 4
    rules = [tuple(int(a) for a in s.split(":")) for s in sys.argv[3].split(",")]
    frame = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, Q + 1, -(k - 4))]
    st, prs = solve_frame(J, frame, Q, secs, obj=mkobj(rules))
    print(J, st)
    if prs:
        json.dump(dict(J=J, prs=prs, Q=Q), open(f"freg_{J}.json", "w"))
        for b, l, t in prs: print((b, l, t), "->", b + t)
