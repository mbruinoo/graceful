// Cost of a placement = least number of "unguaranteed" insertions in a build from one edge, where an insertion
// is guaranteed if the vertex receiving the leaf is label 0 or m, or has a removable leaf as neighbour.
// Per shape: least cost over its buildable placements. Output: prefix<n>_cost.txt: canon cost edges.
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
void guaranteed(u64 x, int m, bool *gt) {
    int deg[20] = {0}; for (int d = 1; d <= m; d++) { deg[dig(x, d)]++; deg[dig(x, d) + d]++; }
    for (int v = 0; v <= m; v++) gt[v] = (v == 0 || v == m);
    for (int d = 1; d <= m; d++) for (int e = 0; e < 2; e++) {
        int v = dig(x, d) + e * d, u = dig(x, d) + (1 - e) * d; if (deg[v] != 1) continue; bool ok = true;
        for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((dig(x, f) < v && v < dig(x, f) + f) == (f > d));
        if (ok) gt[u] = true;
    }
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); string pre = argc > 2 ? argv[2] : "c";
    unordered_map<u64, int> cur; cur[0] = 0;
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        map<string, pair<int, u64>> sh;
        for (auto &kv : cur) { string s = canon(kv.first, m); auto it = sh.find(s); if (it == sh.end() || kv.second < it->second.first) sh[s] = {kv.second, kv.first}; }
        map<int, int> hist; for (auto &kv : sh) hist[kv.second.first]++;
        printf("n=%d shapes %zu by least cost:", n, sh.size()); for (auto &h : hist) printf(" %d:%d", h.first, h.second); printf("\n"); fflush(stdout);
        FILE *fo = fopen((pre + to_string(n) + "_cost.txt").c_str(), "w");
        for (auto &kv : sh) { fprintf(fo, "%s %d", kv.first.c_str(), kv.second.first); for (int d = 1; d <= m; d++) fprintf(fo, " %d-%d", dig(kv.second.second, d), dig(kv.second.second, d) + d); fprintf(fo, "\n"); }
        fclose(fo);
        if (n == NMAX) break;
        unordered_map<u64, int> nxt;
        for (auto &kv : cur) {
            bool gt[20]; guaranteed(kv.first, m, gt);
            insertions(kv.first, m, [&](u64 y, int, int, int t) { int c = kv.second + !gt[t]; auto it = nxt.find(y); if (it == nxt.end() || c < it->second) nxt[y] = c; });
        }
        cur.swap(nxt);
    }
}
