// For every buildable placement, record which vertex orbits of the tree sit at label 0 (or m, same by complement).
// Per tree: number of vertex orbits, number that sit at label 0 in some buildable placement.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static inline int dig(u64 x, int d) { return (x >> (4 * (d - 1))) & 15; }
static inline u64 setd(u64 x, int d, int v) { x &= ~(15ULL << (4 * (d - 1))); return x | ((u64)v << (4 * (d - 1))); }
template <class F> void insertions(u64 x, int m, F f) {
    int lo[20], hi[20];
    for (int d = 1; d <= m; d++) { lo[d] = dig(x, d); hi[d] = lo[d] + d; }
    for (int g = 0; g <= m + 1; g++) {
        int k = 0, mn = 99;
        for (int d = 1; d <= m; d++) if (lo[d] <= g - 1 && hi[d] >= g) { k++; mn = min(mn, d); }
        int r = m + 1 - k; if (k > 0 && mn != r) continue;
        for (int side = 0; side < 2; side++) {
            int t = side ? g + r - 1 : g - r; if (t < 0 || t > m) continue;
            u64 y = 0;
            for (int d = 1; d <= m; d++) { int L = d >= r ? d + 1 : d; int a = lo[d] >= g ? lo[d] + 1 : lo[d]; y = setd(y, L, a); }
            int tn = t >= g ? t + 1 : t; y = setd(y, r, min(tn, g)); f(y, g, r, t);
        }
    }
}
// rooted canonical string of tree rooted at v; tree canonical string = min over centres
string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canonT(int n, vector<int> *adj) {
    if (n == 2) return "(())";
    int deg[20]; vector<int> layer; int left = n; bool gone[20] = {0};
    for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    if (layer.size() == 1) return enc(layer[0], -1, adj);
    string a = enc(layer[0], layer[1], adj), b = enc(layer[1], layer[0], adj); return min(a + b, b + a);
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); vector<u64> cur = {0};
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        map<string, pair<set<string>, set<string>>> T;   // tree -> (all rooted orbits, orbits seen at label 0)
        for (u64 x : cur) {
            vector<int> adj[20]; for (int d = 1; d <= m; d++) { int a = dig(x, d); adj[a].push_back(a + d); adj[a + d].push_back(a); }
            string c = canonT(n, adj); auto &e = T[c];
            if (e.first.empty()) for (int v = 0; v < n; v++) e.first.insert(enc(v, -1, adj));
            e.second.insert(enc(0, -1, adj)); e.second.insert(enc(m, -1, adj));
        }
        long orb = 0, hit = 0, full = 0;
        for (auto &kv : T) { orb += kv.second.first.size(); hit += kv.second.second.size(); full += kv.second.first.size() == kv.second.second.size(); }
        printf("n=%d buildable trees %zu: vertex orbits %ld, orbits at an end label in some buildable placement %ld, trees with every orbit %ld\n", n, T.size(), orb, hit, full);
        fflush(stdout);
        if (n == NMAX) break;
        unordered_set<u64> nxt; for (u64 x : cur) insertions(x, m, [&](u64 y, int, int, int) { nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
