// Core size and seeds.  By the Core theorem every placement reduces, by removing removable leaves in any order, to
// one core.  For each n: placements by core size; for each tree the SMALLEST core over its placements (2 = buildable
// from a single edge); and, for trees whose smallest core is not 2, which of the small seeds (the stuck placements
// on 5 and 6 vertices, numbered in order of appearance) their placements grow from.
// usage: ./coresize NMAX      memory: (NMAX-1)! bytes
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned char u8;
u64 WL[20][20]; vector<u8> prv, cur;       // byte = core size | seed id << 4
static inline void decode(int nn, u64 x, int *a) { int mm = nn - 1; for (int d = 1; d <= mm; d++) { int r = mm - d + 1; a[d] = x % r; x /= r; } }
int uf[20]; int fnd(int x) { while (uf[x] != x) x = uf[x] = uf[uf[x]]; return x; }
static inline bool istree(int mm, const int *a) { for (int i = 0; i <= mm; i++) uf[i] = i; for (int d = 1; d <= mm; d++) { int x = fnd(a[d]), y = fnd(a[d] + d); if (x == y) return false; uf[x] = y; } return true; }
string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canon(int nn, const int *a) {
    int mm = nn - 1; vector<int> adj[20]; int deg[20] = {0};
    for (int d = 1; d <= mm; d++) { adj[a[d]].push_back(a[d] + d); adj[a[d] + d].push_back(a[d]); }
    vector<int> layer; int left = nn; bool gone[20] = {0};
    for (int i = 0; i < nn; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    string best; for (int c : layer) { string s = enc(c, -1, adj); if (best.empty() || s < best) best = s; } return best;
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]), nseed = 0;
    for (int nn = 2; nn <= NMAX; nn++) { int mm = nn - 1; WL[nn][1] = 1; for (int d = 1; d < mm; d++) WL[nn][d + 1] = WL[nn][d] * (mm - d + 1); }
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1; u64 tot = WL[n][m]; cur.assign(tot, 255); int a[20]; map<int, u64> byc; u64 ntree = 0;
        struct Info { int best; unsigned seeds; u64 wit; }; unordered_map<string, Info> shape;
        for (u64 x = 0; x < tot; x++) { decode(n, x, a); if (!istree(m, a)) continue; ntree++; int deg[20] = {0}; for (int d = 1; d <= m; d++) { deg[a[d]]++; deg[a[d] + d]++; }
            u8 val = 0;
            if (n == 2) val = 2;
            for (int d = 1; d <= m && !val; d++) for (int e = 0; e < 2 && !val; e++) { int v = e ? a[d] + d : a[d]; if (deg[v] != 1) continue; bool ok = true;
                for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((a[f] < v && v < a[f] + f) == (f > d));
                if (!ok) continue; u64 y = 0; for (int f = 1; f <= m; f++) if (f != d) { int lo = a[f] - (a[f] > v), hi = a[f] + f - (a[f] + f > v); y += (u64)lo * WL[n - 1][hi - lo]; }
                val = prv[y]; }
            if (!val) { val = n; if (n == 5 || n == 6) { val |= (++nseed) << 4; printf("   seed %d (n=%d):", nseed, n); for (int d = 1; d <= m; d++) printf(" %d-%d", a[d], a[d] + d); printf("\n"); } }
            cur[x] = val; int sz = val & 15, sd = val >> 4; byc[sz]++; string s = canon(n, a); auto it = shape.find(s);
            if (it == shape.end()) shape[s] = {sz, sz != 2 && sd ? 1u << sd : 0, x};
            else { if (sz < it->second.best) { it->second.best = sz; it->second.seeds = 0; it->second.wit = x; } if (sz == it->second.best && sz != 2 && sd) it->second.seeds |= 1u << sd; }
        }
        map<int, int> sc; map<unsigned, int> ss; for (auto &kv : shape) { sc[kv.second.best]++; if (kv.second.best != 2) ss[kv.second.seeds]++; }
        printf("n=%d: placements %llu; by core size:", n, ntree); for (auto &kv : byc) printf(" %d:%llu", kv.first, kv.second);
        printf("; trees %zu; smallest core per tree:", shape.size()); for (auto &kv : sc) printf(" %d:%d", kv.first, kv.second);
        if (!ss.empty()) { printf("; seed sets of the non-buildable trees:"); for (auto &kv : ss) { printf(" {"); for (int i = 1; i < 16; i++) if (kv.first >> i & 1) printf("%d,", i); printf("}x%d", kv.second); } }
        printf("\n");
        // trees whose smallest core has 7 or more vertices: one placement, and its core by greedy removal
        for (auto &kv : shape) if (kv.second.best >= 7 && kv.second.best < n) { decode(n, kv.second.wit, a); printf("   big-core tree (core %d): placement", kv.second.best); for (int d = 1; d <= m; d++) printf(" %d-%d", a[d], a[d] + d);
            vector<pair<int,int>> E; for (int d = 1; d <= m; d++) E.push_back({a[d], a[d] + d}); bool ch = true;
            while (ch && E.size() > 1) { ch = false; int M = E.size(); for (int i = 0; i < M && !ch; i++) for (int e = 0; e < 2 && !ch; e++) { int v = e ? E[i].second : E[i].first, dg = 0; for (auto &p : E) dg += (p.first == v) + (p.second == v); if (dg != 1) continue; int r = E[i].second - E[i].first; bool ok = true;
                    for (int j = 0; j < M && ok; j++) if (j != i) ok = ((E[j].first < v && v < E[j].second) == (E[j].second - E[j].first > r));
                    if (!ok) continue; E.erase(E.begin() + i); for (auto &p : E) { p.first -= p.first > v; p.second -= p.second > v; } ch = true; } }
            sort(E.begin(), E.end(), [](pair<int,int> p, pair<int,int> q) { return p.second - p.first < q.second - q.first; }); printf("; core:"); for (auto &p : E) printf(" %d-%d", p.first, p.second); printf("\n"); }
        fflush(stdout); prv.swap(cur);
    }
}
