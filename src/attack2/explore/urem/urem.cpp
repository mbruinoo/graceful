// Conjecture U test: given a tree S and a leaf v, is there a graceful labelling of S in which v is removable
// (Lemma LR: the edges passing strictly over v are exactly the edges longer than v's own edge)?
// stdin lines: "v n u1 w1 u2 w2 ..."   output per line: v n yes|no|timeout nodes [witness labels]
// usage: ./urem [node limit per line, default 2e8]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int n, m, v, w, X, R; vector<int> adj[64]; int ord[64], par[64], lab[64], cnt; u64 usedL, usedD, nodes, LIM = 200000000ULL; bool tout;
bool rec(int i) {
    if (i == cnt) return true;
    if (++nodes > LIM) { tout = true; return false; }
    int u = ord[i], pl = lab[par[u]];
    for (int l = 0; l <= m; l++) { if (usedL >> l & 1) continue; int d = abs(l - pl); if (usedD >> d & 1) continue;
        int lo = min(l, pl), hi = max(l, pl); if ((lo < X && X < hi) != (d > R)) continue;
        lab[u] = l; usedL |= 1ULL << l; usedD |= 1ULL << d; if (rec(i + 1)) return true; if (tout) return false; usedL &= ~(1ULL << l); usedD &= ~(1ULL << d); }
    return false;
}
int main(int argc, char **argv) {
    if (argc > 1) LIM = strtoull(argv[1], 0, 10); string line;
    while (getline(cin, line)) { istringstream is(line); if (!(is >> v >> n)) continue; m = n - 1; for (int i = 0; i < n; i++) adj[i].clear(); int a, b; while (is >> a >> b) { adj[a].push_back(b); adj[b].push_back(a); }
        w = adj[v][0]; cnt = 0; vector<int> q = {w}; par[w] = -1; vector<bool> seen(n, false); seen[w] = seen[v] = true;
        for (size_t h = 0; h < q.size(); h++) { int u = q[h]; if (u != w) ord[cnt++] = u; for (int t : adj[u]) if (!seen[t]) { seen[t] = true; par[t] = u; q.push_back(t); } }
        nodes = 0; tout = false; bool ok = false;
        // try v's edge length R from long to short and both sides; X = label of v, Y = label of w
        int RHI = getenv("RHI") ? atoi(getenv("RHI")) : m, RLO = getenv("RLO") ? atoi(getenv("RLO")) : 1; for (int r = min(m, RHI); r >= RLO && !ok && !tout; r--) for (int x = 0; x <= m && !ok && !tout; x++) for (int s = -1; s <= 1 && !ok && !tout; s += 2) { int y = x + s * r; if (y < 0 || y > m) continue;
            // quick necessary count: exactly m - r other edges must pass over x, so x needs room: labels on both sides
            X = x; R = r; lab[v] = x; lab[w] = y; usedL = (1ULL << x) | (1ULL << y); usedD = 1ULL << r; if (rec(0)) ok = true; }
        printf("%d %d %s %llu", v, n, ok ? "yes" : tout ? "timeout" : "no", nodes); if (ok) { printf(" labels"); for (int i = 0; i < n; i++) printf(" %d", lab[i]); } printf("\n"); fflush(stdout); }
}
