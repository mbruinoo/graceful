// Exact test for ONE tree: is there a graceful labelling of it that can be taken apart down to a single edge by
// removing a leaf (close one cell) or a pendant leg of length 2 (close two cells), every intermediate graceful?
// Reversed, that is a build by leaf and leg additions.  stdin: one tree "u v u v ...".  argv[1]: 1 = legs allowed, 0 = leaves only.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
struct St { int n; signed char a[26], b[26]; bool operator<(const St &o) const { if (n != o.n) return n < o.n; int c = memcmp(a, o.a, n + 1); return c < 0; } };
int LEGS; set<St> dead; long long nlab = 0, nstates = 0; vector<St> chain;
St norm(St s) { s.a[0] = 0; return s; }
bool down(const St &s) {
    if (s.n == 1) return true;
    St key = norm(s); if (dead.count(key)) return false; nstates++;
    int n = s.n, deg[26] = {0}, nb[26], el[26];
    for (int d = 1; d <= n; d++) { deg[s.a[d]]++; deg[s.b[d]]++; }
    for (int d = 1; d <= n; d++) { if (deg[s.a[d]] == 1) { nb[s.a[d]] = s.b[d]; el[s.a[d]] = d; } if (deg[s.b[d]] == 1) { nb[s.b[d]] = s.a[d]; el[s.b[d]] = d; } }
    auto sq = [&](int c1, int c2, int e1, int e2, St &t) {
        t.n = n - (c2 >= 0 ? 2 : 1); U D = 0;
        for (int d = 1; d <= n; d++) if (d != e1 && d != e2) { int a = s.a[d] - (s.a[d] > c1) - (c2 >= 0 && s.a[d] > c2), b = s.b[d] - (s.b[d] > c1) - (c2 >= 0 && s.b[d] > c2); int L = b - a; if (D >> L & 1) return false; D |= 1ULL << L; t.a[L] = a; t.b[L] = b; }
        return true; };
    for (int v = 0; v <= n; v++) if (deg[v] == 1) {
        St t; if (sq(v, -1, el[v], -1, t) && down(t)) { chain.push_back(t); return true; }
        if (LEGS && n >= 3 && deg[nb[v]] == 2) { int a = nb[v], e2 = -1; for (int d = 1; d <= n; d++) if (d != el[v] && (s.a[d] == a || s.b[d] == a)) e2 = d;
            if (sq(v, a, el[v], e2, t) && down(t)) { chain.push_back(t); return true; } }
    }
    dead.insert(key); return false;
}
int N, m, ord_[26], par_[26], lab[26]; vector<pair<int,int>> E; vector<vector<int>> adj;
bool rec(int i, U usedL, U usedD) {
    if (i == N) { nlab++; St s; s.n = m; for (auto &e : E) { int x = lab[e.first], y = lab[e.second]; int L = abs(x - y); s.a[L] = min(x, y); s.b[L] = max(x, y); }
        if (down(s)) { chain.push_back(s); return true; } return false; }
    int v = ord_[i];
    for (int l = 0; l <= m; l++) if (!(usedL >> l & 1)) { U d = 0; if (i) { int dd = abs(l - lab[par_[v]]); if (usedD >> dd & 1) continue; d = 1ULL << dd; }
        lab[v] = l; if (rec(i + 1, usedL | 1ULL << l, usedD | d)) return true; }
    return false;
}
int main(int argc, char **argv) {
    LEGS = atoi(argv[1]); string line; getline(cin, line); istringstream is(line); int a, b; N = 0;
    while (is >> a >> b) { E.push_back({a, b}); N = max(N, max(a, b) + 1); } m = N - 1; adj.assign(N, {});
    for (auto &e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
    int c = 0; vector<bool> seen(N, false); ord_[c++] = 0; seen[0] = true; par_[0] = -1;
    for (int i = 0; i < c; i++) for (int y : adj[ord_[i]]) if (!seen[y]) { seen[y] = true; par_[y] = ord_[i]; ord_[c++] = y; }
    bool ok = rec(0, 0, 0);
    printf("%s: labellings tried %lld, positions examined %lld\n", ok ? "BUILDABLE" : "NOT buildable (exhaustive)", nlab, nstates);
    if (ok) for (auto &s : chain) { printf("  %2d vertices:", s.n + 1); for (int d = 1; d <= s.n; d++) printf(" %d-%d", s.a[d], s.b[d]); printf("\n"); }
}
