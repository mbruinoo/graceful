// Restricted forward generation of buildable placements (insertion catalogue, Lemma IC), to see which
// build orders reach every leafy tree (every non-leaf vertex has a leaf neighbour).
// Placement: a_1..a_m in 4-bit digits (bracket of length d joins a_d and a_d + d), m <= 15.
// Modes (argv[2]):
//   F0  every insertion (= leafy/grow.cpp)
//   F1  every intermediate tree is leafy
//   F2  only end insertions (gap 0 or m+1) and adjacent-sibling insertions (new leaf next to a leaf of
//       the same parent: this contains every twin-lemma insertion)
//   F3  every insertion hangs on a guaranteed receiver (old label 0 or m, or a vertex with a removable leaf)
//   F4  F1 and F3 together
// Output: per n, number of placements kept, shapes kept, leafy shapes kept / leafy shapes in F0 data
// (read from ../leafy/g<n>_shapes.txt), and the missing leafy shapes (first few) to stdout.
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
bool leafy(u64 x, int m) {
    int deg[20] = {0}, n = m + 1; bool hasleaf[20] = {0};
    for (int d = 1; d <= m; d++) { deg[dig(x, d)]++; deg[dig(x, d) + d]++; }
    for (int d = 1; d <= m; d++) { int a = dig(x, d), b = a + d; if (deg[a] == 1) hasleaf[b] = 1; if (deg[b] == 1) hasleaf[a] = 1; }
    for (int v = 0; v < n; v++) if (deg[v] > 1 && !hasleaf[v]) return false;
    return true;
}
// removable leaf test: leaf v with bracket length r: bracket d passes strictly over v iff d > r
bool removable(u64 x, int m, int v) {
    int deg = 0, r = 0;
    for (int d = 1; d <= m; d++) { int a = dig(x, d); if (a == v || a + d == v) { deg++; r = d; } }
    if (deg != 1) return false;
    for (int d = 1; d <= m; d++) { int a = dig(x, d); bool over = a < v && v < a + d; if (over != (d > r)) return false; }
    return true;
}
bool guaranteed(u64 x, int m, int t) {
    if (t == 0 || t == m) return true;
    for (int d = 1; d <= m; d++) { int a = dig(x, d), b = a + d, w = -1; if (a == t) w = b; else if (b == t) w = a; if (w >= 0 && removable(x, m, w)) return true; }
    return false;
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
            int tn = t >= g ? t + 1 : t; int a = min(tn, g); y = setd(y, r, a);
            f(y, g, r, t, tn);
        }
    }
}
bool adjsib(u64 y, int m1, int g, int tn) {  // new leaf at label g of y, parent tn; is g-1 or g+1 a leaf of tn?
    int deg[20] = {0}; for (int d = 1; d <= m1; d++) { deg[dig(y, d)]++; deg[dig(y, d) + d]++; }
    for (int d = 1; d <= m1; d++) { int a = dig(y, d), b = a + d;
        int w = a == tn ? b : (b == tn ? a : -1); if (w < 0 || w == g) continue;
        if ((w == g - 1 || w == g + 1) && deg[w] == 1) return true; }
    return false;
}

// Anchored buildable placements (no gap-0 insertion) of the corona of the star K_{1,k} (centre at 0):
// centre with one leaf and k pendant 2-paths. Usage: ./starcorona KMAX
int main(int argc, char **argv) {
    int K = atoi(argv[1]); int NMAX = 2 * K + 2;
    vector<u64> cur = {0};
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1;
        if (n % 2 == 0 && n >= 8) {
            int k = (n - 2) / 2; long cnt = 0;
            for (u64 x : cur) {
                int deg[20] = {0}; vector<int> adj[20];
                for (int d = 1; d <= m; d++) { int a = dig(x, d); adj[a].push_back(a + d); adj[a + d].push_back(a); deg[a]++; deg[a + d]++; }
                if (deg[0] != k + 1) continue; bool ok = true; int lf = 0;
                for (int w : adj[0]) { if (deg[w] == 1) lf++; else if (deg[w] != 2) ok = false; else for (int y : adj[w]) if (y && deg[y] != 1) ok = false; }
                if (!ok || lf != 1) continue;
                if (cnt++ < 6) { printf("k=%d ", k); for (int d = 1; d <= m; d++) printf("%d-%d ", dig(x, d), dig(x, d) + d); printf("\n"); }
            }
            printf("k=%d n=%d anchored placements with centre at 0: %ld\n", k, n, cnt); fflush(stdout);
        }
        if (n == NMAX) break;
        unordered_set<u64> nxt;
        for (u64 x : cur) insertions(x, m, [&](u64 y, int g, int, int, int) { if (g) nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
