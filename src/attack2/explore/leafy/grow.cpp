// Forward generation of all buildable placements (single edge + leaf insertions, Lemma LR read backwards).
// Insertion catalogue: new point at gap g (between old labels g-1 and g, g = 0..m+1); valid iff the brackets
// crossing the gap are exactly {r..m} for some r (r = m+1 when none cross); new bracket has length r and joins
// the new point to old label g-r (if >= 0) or to old label g+r-1 (if <= m).
// Placement packed as a_1..a_m in 4-bit digits (m <= 15).
// Usage: ./grow NMAX [prefix]  -> prefix<n>_shapes.txt: canon count edges ; and stats on stdout.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static inline int dig(u64 x, int d) { return (x >> (4 * (d - 1))) & 15; }
static inline u64 setd(u64 x, int d, int v) { x &= ~(15ULL << (4 * (d - 1))); return x | ((u64)v << (4 * (d - 1))); }

string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canon(u64 x, int m) {
    int n = m + 1; vector<int> adj[20]; int deg[20] = {0};
    for (int d = 1; d <= m; d++) { int a = dig(x, d); adj[a].push_back(a + d); adj[a + d].push_back(a); }
    if (n == 2) return "(())";
    vector<int> layer; int left = n; bool gone[20] = {0};
    for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    if (layer.size() == 1) return enc(layer[0], -1, adj);
    string a = enc(layer[0], layer[1], adj), b = enc(layer[1], layer[0], adj); return min(a + b, b + a);
}
// all insertions of placement x with m brackets; callback(newx, g, r, target_old_label)
template <class F> void insertions(u64 x, int m, F f) {
    int lo[20], hi[20];
    for (int d = 1; d <= m; d++) { lo[d] = dig(x, d); hi[d] = lo[d] + d; }
    for (int g = 0; g <= m + 1; g++) {
        int k = 0, mn = 99;
        for (int d = 1; d <= m; d++) if (lo[d] <= g - 1 && hi[d] >= g) { k++; mn = min(mn, d); }
        int r = m + 1 - k;
        if (k > 0 && mn != r) continue;           // crossing set is not {r..m}
        for (int side = 0; side < 2; side++) {
            int t = side ? g + r - 1 : g - r;        // old label of the neighbour
            if (t < 0 || t > m) continue;
            u64 y = 0;                                // new placement, m+1 brackets
            for (int d = 1; d <= m; d++) { int L = d >= r ? d + 1 : d; int a = lo[d] >= g ? lo[d] + 1 : lo[d]; y = setd(y, L, a); }
            int tn = t >= g ? t + 1 : t; int a = min(tn, g); y = setd(y, r, a);
            f(y, g, r, t);
        }
    }
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); string pre = argc > 2 ? argv[2] : "g";
    vector<u64> cur = {0};  // n=2: a_1 = 0
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        map<string, pair<long, u64>> shapes;
        long recv = 0, tot = 0;
        for (u64 x : cur) { string s = canon(x, m); auto &e = shapes[s]; if (e.first++ == 0) e.second = x; }
        FILE *fo = fopen((pre + to_string(n) + "_shapes.txt").c_str(), "w");
        for (auto &kv : shapes) { fprintf(fo, "%s %ld", kv.first.c_str(), kv.second.first); for (int d = 1; d <= m; d++) fprintf(fo, " %d-%d", dig(kv.second.second, d), dig(kv.second.second, d) + d); fprintf(fo, "\n"); }
        fclose(fo);
        printf("n=%d buildable placements %zu shapes %zu\n", n, cur.size(), shapes.size()); fflush(stdout);
        if (n == NMAX) break;
        unordered_set<u64> nxt; nxt.reserve(cur.size() * 4);
        for (u64 x : cur) insertions(x, m, [&](u64 y, int, int, int) { nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
