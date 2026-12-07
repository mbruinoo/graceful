// Which (tree, vertex) pairs admit a graceful labelling with label 0 at the vertex?
// Method A: for every free tree on n vertices (built-in generator, src/treegen.h) and every vertex orbit
// (orbits = equal rooted canonical codes), a complete search with the vertex pinned at 0.
// Search: lengths d = m, m-1, ..., 1 in turn; if d is not yet produced, choose its labels (a, a+d) and
// place them on an edge whose labelled ends agree.  Exhaustive, so "no" means no labelling exists.
// usage: zero nmin nmax [list]   |   zero pairs [c] < lines "v n edges": does v carry label c (default 0)?   prints per-n counts; with "list", every failing pair (edge list + vertex).
#include <bits/stdc++.h>
#include "../../../treegen.h"
using namespace std;
typedef unsigned long long U;
int N, m; vector<int> adj[32]; int lab[32], vert[32]; U usedLen; long long nodes;
string enc(int v, int p) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v)); sort(c.begin(), c.end()); string s = "("; for (auto &x : c) s += x; return s + ")"; }
// put label l on vertex y; return mask of new lengths or ~0 on conflict
U put(int y, int l) {
    U add = 0;
    for (int z : adj[y]) if (lab[z] >= 0) { int d = abs(lab[z] - l); U b = 1ULL << d; if ((usedLen | add) & b) return ~0ULL; add |= b; }
    lab[y] = l; vert[l] = y; usedLen |= add; return add;
}
void unput(int y, U add) { vert[lab[y]] = -1; lab[y] = -1; usedLen &= ~add; }
bool solve(int d) {
    nodes++;
    while (d >= 1 && (usedLen >> d & 1)) d--;
    if (d == 0) return true;
    for (int a = 0; a + d <= m; a++) {
        int b = a + d, xa = vert[a], xb = vert[b];
        if (xa >= 0 && xb >= 0) continue;
        if (xa >= 0 || xb >= 0) {
            int x = xa >= 0 ? xa : xb, l = xa >= 0 ? b : a;
            for (int y : adj[x]) if (lab[y] < 0) { U r = put(y, l); if (r == ~0ULL) continue; if (solve(d - 1)) return true; unput(y, r); }
        } else {
            for (int x = 0; x < N; x++) if (lab[x] < 0) for (int y : adj[x]) if (lab[y] < 0) {
                U r1 = put(x, a); if (r1 == ~0ULL) continue;
                U r2 = put(y, b); if (r2 != ~0ULL) { if (solve(d - 1)) return true; unput(y, r2); }
                unput(x, r1);
            }
        }
    }
    return false;
}
bool carriesLabel(int v, int c) {
    for (int i = 0; i < N; i++) lab[i] = -1; for (int i = 0; i <= m; i++) vert[i] = -1; usedLen = 0;
    put(v, c); return solve(m);
}
bool carries0(int v) { return carriesLabel(v, 0); }
int WANT = 0;
int main(int argc, char **argv) {
    if (string(argv[1]) == "pairs") { if (argc > 2) WANT = atoi(argv[2]);   // stdin lines: "v n u1 w1 u2 w2 ..." ; prints v, yes/no, nodes
        string line; while (getline(cin, line)) { istringstream is(line); int v; is >> v >> N; m = N - 1; for (int i = 0; i < N; i++) adj[i].clear();
            int x, y; while (is >> x >> y) { adj[x].push_back(y); adj[y].push_back(x); }
            nodes = 0; bool ok = carriesLabel(v, WANT); printf("%s -> %s (nodes %lld)", line.c_str(), ok ? "carries" : "NO", nodes);
            if (ok) { printf("  labels:"); for (int i = 0; i < N; i++) printf(" %d", lab[i]); } printf("\n"); fflush(stdout); }
        return 0; }
    int n0 = atoi(argv[1]), n1 = atoi(argv[2]); bool list = argc > 3;
    for (int n = n0; n <= n1; n++) {
        N = n; m = n - 1; TreeGen g(n); long long trees = 0, orbits = 0, fails = 0, rot = 0, failtrees = 0; vector<int> par;
        auto t0 = chrono::steady_clock::now(); long long totnodes = 0;
        while (g.next()) {
            g.parents(par); for (int i = 0; i < n; i++) adj[i].clear();
            for (int i = 1; i < n; i++) { adj[i].push_back(par[i]); adj[par[i]].push_back(i); }
            trees++; map<string, int> rep; for (int v = 0; v < n; v++) rep.emplace(enc(v, -1), v);
            int f = 0;
            for (auto &kv : rep) {
                orbits++; int v = kv.second; nodes = 0; bool ok = carries0(v); totnodes += nodes;
                if (!ok) { fails++; f++;
                    if (list) { printf("FAIL n=%d v=%d deg=%zu edges:", n, v, adj[v].size()); for (int i = 1; i < n; i++) printf(" %d-%d", par[i], i); printf("   rooted=%s nodes=%lld\n", kv.first.c_str(), nodes); }
                }
            }
            if (!f) rot++; else failtrees++;
        }
        double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("n=%d trees=%lld orbits=%lld cannot_carry_0=%lld trees_0rotatable=%lld trees_with_failure=%lld  (search nodes %lld, %.1fs)\n", n, trees, orbits, fails, rot, failtrees, totnodes, sec);
        fflush(stdout);
    }
}
