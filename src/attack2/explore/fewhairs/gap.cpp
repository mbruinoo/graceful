// Legs of length 2 hung from any vertex u of a graceful tree, inside ONE gap.
// stdin: trees, one per line "u v u v ..." (0-based).  argv: K (max number of legs).
// For each tree: enumerate graceful labellings g (labels 0..m); for each gap position p (1..m) and k = 1..K:
// old labels >= p move up w = 2k; R = lengths 1..m+w not used by the stretched old edges; for each vertex u:
// can k legs u-a-b with a, b in the gap [p, p+w-1] use exactly R?  Report (tree, vertex, k) never solved.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
int m, N, K; vector<pair<int,int>> E; vector<vector<int>> adj; int ord[40], par[40], lab[40];
bool solved[40][8]; int remaining; long long nlab; long long LIMIT;
bool legs(int x, U H, U R) {
    if (!H) return true;
    int h = __builtin_ctzll(H); U rest = H & (H-1);
    for (U t = rest; t; t &= t-1) {
        int o = __builtin_ctzll(t); int d = o - h;
        if (!(R >> d & 1)) continue;
        int d1 = abs(h - x);            // h is the near vertex
        if (d1 != d && (R >> d1 & 1) && legs(x, rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
        d1 = abs(o - x);                // o is the near vertex
        if (d1 != d && (R >> d1 & 1) && legs(x, rest & ~(1ULL << o), R & ~(1ULL << d) & ~(1ULL << d1))) return true;
    }
    return false;
}
void test() {
    nlab++;
    for (int k = 1; k <= K; k++) {
        bool any = false; for (int u = 0; u < N; u++) if (!solved[u][k]) any = true;
        if (!any) continue;
        int w = 2*k, n = m + w;
        for (int p = 1; p <= m; p++) {
            U D = 0; bool ok = true;
            for (auto &e : E) { int a = lab[e.first], b = lab[e.second]; if (a >= p) a += w; if (b >= p) b += w; int d = abs(a-b); if (D >> d & 1) { ok = false; break; } D |= 1ULL << d; }
            if (!ok) continue;
            U R = ((1ULL << (n+1)) - 2) & ~D; U H = ((1ULL << w) - 1) << p;
            for (int u = 0; u < N; u++) if (!solved[u][k]) {
                int x = lab[u]; if (x >= p) x += w;
                if (legs(x, H, R)) { solved[u][k] = true; remaining--; }
            }
        }
    }
}
bool rec(int i, U usedL, U usedD) {
    if (i == N) { test(); return remaining == 0 || nlab >= LIMIT; }
    int v = ord[i];
    for (int l = 0; l <= m; l++) if (!(usedL >> l & 1)) {
        U d = 0; if (i) { int dd = abs(l - lab[par[v]]); if (usedD >> dd & 1) continue; d = 1ULL << dd; }
        lab[v] = l; if (rec(i+1, usedL | 1ULL << l, usedD | d)) return true;
    }
    return false;
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); LIMIT = argc > 2 ? atoll(argv[2]) : (1LL << 60);
    string line; long long trees = 0, pairs = 0; vector<long long> fail(K+1, 0); long long capped = 0;
    while (getline(cin, line)) {
        istringstream is(line); E.clear(); int a, b; N = 0;
        while (is >> a >> b) { E.push_back({a, b}); N = max(N, max(a, b)+1); }
        m = N - 1; adj.assign(N, {}); for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
        int c = 0; vector<bool> seen(N, false); ord[c++] = 0; seen[0] = true; par[0] = -1;
        for (int i = 0; i < c; i++) for (int y : adj[ord[i]]) if (!seen[y]) { seen[y] = true; par[y] = ord[i]; ord[c++] = y; }
        memset(solved, 0, sizeof solved); remaining = N * K; nlab = 0;
        rec(0, 0, 0); trees++; pairs += N; if (remaining && nlab >= LIMIT) capped++;
        for (int k = 1; k <= K; k++) for (int u = 0; u < N; u++) if (!solved[u][k]) { fail[k]++; if (fail[k] <= 3) printf("  unsolved k=%d vertex %d tree %s (labellings tried %lld)\n", k, u, line.c_str(), nlab); }
    }
    printf("n=%d vertices: trees %lld, (tree,vertex) pairs %lld; unsolved per k:", N, trees, pairs);
    for (int k = 1; k <= K; k++) printf(" k=%d:%lld", k, fail[k]);
    printf("  (trees stopped by the labelling cap: %lld)\n", capped);
}
