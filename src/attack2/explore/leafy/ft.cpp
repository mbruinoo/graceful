// FT ("fully twinnable") placements: buildable placements in which every vertex that has a leaf neighbour has a
// REMOVABLE leaf neighbour.  Per shape: number of buildable placements and of FT placements, n <= NMAX.
// Also checks the twin lemma on every buildable placement: for each removable leaf l (parent u), the insertion at
// the gap next to l on u's side, with length r(l), is in the catalogue, hangs the new leaf on u, and afterwards
// the new leaf, l, and every previously removable leaf are removable.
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
// rem[v]=1 if v is a removable leaf; par[v] its neighbour; len[v] its bracket length
void rems(u64 x, int m, bool *rem, int *par, int *len, int *deg) {
    for (int v = 0; v <= m; v++) { deg[v] = 0; rem[v] = 0; }
    for (int d = 1; d <= m; d++) { deg[dig(x, d)]++; deg[dig(x, d) + d]++; }
    for (int d = 1; d <= m; d++) for (int e = 0; e < 2; e++) {
        int v = dig(x, d) + e * d; if (deg[v] != 1) continue; par[v] = dig(x, d) + (1 - e) * d; len[v] = d;
        bool ok = true; for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((dig(x, f) < v && v < dig(x, f) + f) == (f > d));
        rem[v] = ok;
    }
}
bool isFT(u64 x, int m) {
    bool rem[20]; int par[20], len[20], deg[20]; rems(x, m, rem, par, len, deg);
    bool hasleaf[20] = {0}, hasrem[20] = {0};
    for (int v = 0; v <= m; v++) if (deg[v] == 1) { hasleaf[par[v]] = 1; if (rem[v]) hasrem[par[v]] = 1; }
    if (m == 1) return true;
    for (int v = 0; v <= m; v++) if (deg[v] > 1 && hasleaf[v] && !hasrem[v]) return false;
    return true;
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); string pre = argc > 2 ? argv[2] : "ft";
    vector<u64> cur = {0};
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1; long twinchecks = 0, twinfail = 0, nft = 0;
        map<string, array<long, 3>> sh;
        for (u64 x : cur) {
            bool f = isFT(x, m); nft += f;
            auto &e = sh[canon(x, m)]; e[0]++; e[1] += f; if (f && !e[2]) e[2] = (long)x;
            if (m >= 2) {   // twin lemma check
                bool rem[20]; int par[20], len[20], deg[20]; rems(x, m, rem, par, len, deg);
                for (int l = 0; l <= m; l++) if (rem[l]) {
                    twinchecks++; int u = par[l], r = len[l]; int g = u < l ? l : l + 1;   // gap next to l on u's side
                    bool found = false;
                    insertions(x, m, [&](u64 y, int gg, int rr, int t) {
                        if (gg != g || t != u) return;
                        if (rr != r) return;
                        found = true;
                        bool rem2[20]; int p2[20], l2[20], d2[20]; rems(y, m + 1, rem2, p2, l2, d2);
                        auto img = [&](int v) { return v >= g ? v + 1 : v; };
                        bool ok = rem2[g] && rem2[img(l)];
                        for (int v = 0; v <= m; v++) if (rem[v] && !rem2[img(v)]) ok = false;
                        if (!ok) twinfail++;
                    });
                    if (!found) twinfail++;
                }
            }
        }
        long shapesFT = 0; for (auto &kv : sh) shapesFT += kv.second[1] > 0;
        printf("n=%d buildable %zu FT %ld shapes %zu shapes-with-FT %ld | twin lemma checks %ld failures %ld\n", n, cur.size(), nft, sh.size(), shapesFT, twinchecks, twinfail); fflush(stdout);
        FILE *fo = fopen((pre + to_string(n) + ".txt").c_str(), "w");
        for (auto &kv : sh) { fprintf(fo, "%s %ld %ld", kv.first.c_str(), kv.second[0], kv.second[1]); u64 x = kv.second[2]; if (kv.second[1]) for (int d = 1; d <= m; d++) fprintf(fo, " %d-%d", dig(x, d), dig(x, d) + d); fprintf(fo, "\n"); }
        fclose(fo);
        if (n == NMAX) break;
        unordered_set<u64> nxt; for (u64 x : cur) insertions(x, m, [&](u64 y, int, int, int) { nxt.insert(y); });
        cur.assign(nxt.begin(), nxt.end());
    }
}
