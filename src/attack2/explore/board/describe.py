"""Describe (T, v) pairs printed by ext: parse canonical paren strings, print edge lists,
spider notation when the tree is a spider, and where v sits.
Usage: python3 describe.py "<T canon>" "<v-rooted canon>"   (or lines on stdin: T  v-rooted X)"""
import sys

def parse(s):
    # returns adjacency of rooted tree from "(...)" string; root = 0
    adj = {}; stack = []; cnt = 0
    for ch in s:
        if ch == '(':
            v = cnt; cnt += 1; adj[v] = []
            if stack: adj[v].append(stack[-1]); adj[stack[-1]].append(v)
            stack.append(v)
        elif ch == ')':
            stack.pop()
    return adj

def describe(adj):
    deg = {v: len(a) for v, a in adj.items()}
    big = [v for v in adj if deg[v] >= 3]
    n = len(adj)
    if len(big) <= 1:
        c = big[0] if big else min(adj, key=lambda v: deg[v])
        legs = []
        for u in adj[c]:
            L, p, x = 1, c, u
            while deg[x] == 2:
                nx = [y for y in adj[x] if y != p][0]; p, x = x, nx; L += 1
            legs.append(L)
        return "spider S(%s)" % ",".join(map(str, sorted(legs, reverse=True))) if big else "path P%d" % n
    # caterpillar?
    nonleaf = [v for v in adj if deg[v] > 1]
    sub = all(sum(1 for u in adj[v] if deg[u] > 1) <= 2 for v in nonleaf)
    ds = sorted(deg.values(), reverse=True)
    return ("caterpillar " if sub else "") + "n=%d deg seq %s" % (n, "".join(map(str, ds)))

def edges(adj):
    return sorted((a, b) for a in adj for b in adj[a] if a < b)

def one(vr):
    adj = parse(vr)                 # T rooted at v (v = 0)
    adj2 = {k: list(a) for k, a in adj.items()}
    w = len(adj2); adj2[w] = [0]; adj2[0].append(w)   # T + leaf at v
    leg = ""
    return "T = %s ; v has degree %d ; T+leaf(v) = %s ; edges of T (v=0): %s" % (
        describe(adj), len(adj[0]), describe(adj2), edges(adj))

if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(one(sys.argv[2]))
    else:
        for line in sys.stdin:
            if "v-rooted" in line:
                vr = line.split("v-rooted")[1].split()[0]
                print(line.split()[0][:40], "->", one(vr))
