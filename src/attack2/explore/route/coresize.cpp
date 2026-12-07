// Core size.  By the Core theorem every placement reduces, by removing removable leaves in any order, to one core.
// For each n: placements by core size, and for each tree the SMALLEST core over its placements (2 = buildable).
// Then: which cores (as placements) occur as the smallest core of some tree.
// usage: ./coresize NMAX
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned char u8;
u64 WL[20][20]; vector<u8> lev[20]; vector<u64> coreid[20];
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
    int NMAX = atoi(argv[1]);
    for (int nn = 2; nn <= NMAX; nn++) { int mm = nn - 1; WL[nn][1] = 1; for (int d = 1; d < mm; d++) WL[nn][d + 1] = WL[nn][d] * (mm - d + 1); }
    map<pair<int, u64>, int> coreuse;                      // (core size, core index) -> number of trees whose smallest core it is
    for (int n = 2; n <= NMAX; n++) {
        int m = n - 1; u64 tot = WL[n][m]; lev[n].assign(tot, 255); map<u64, u64> cid; int a[20]; map<int, u64> byc; unordered_map<string, pair<int, u64>> shape; u64 ntree = 0;
        for (u64 x = 0; x < tot; x++) { decode(n, x, a); if (!istree(m, a)) continue; ntree++; int deg[20] = {0}; for (int d = 1; d <= m; d++) { deg[a[d]]++; deg[a[d] + d]++; }
            u8 val = n; u64 id = x; bool done = false;
            for (int d = 1; d <= m && !done; d++) for (int e = 0; e < 2 && !done; e++) { int v = e ? a[d] + d : a[d]; if (deg[v] != 1 || n == 2) continue; bool ok = true;
                for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((a[f] < v && v < a[f] + f) == (f > d));
                if (!ok) continue; u64 y = 0; for (int f = 1; f <= m; f++) if (f != d) { int lo = a[f] - (a[f] > v), hi = a[f] + f - (a[f] + f > v); y += (u64)lo * WL[n - 1][hi - lo]; }
                val = lev[n - 1][y]; id = val == n - 1 ? y : coreid[n - 1].empty() ? y : 0; done = true;
                // carry the core's identity: stored below
                extern map<u64, u64> *prevcid; }
            lev[n][x] = val; byc[val]++; string s = canon(n, a); auto it = shape.find(s); if (it == shape.end() || val < it->second.first) shape[s] = {val, x};
        }
        map<int, int> sc; for (auto &kv : shape) sc[kv.second.first]++;
        printf("n=%d: placements %llu; by core size:", n, ntree); for (auto &kv : byc) printf(" %d:%llu", kv.first, kv.second);
        printf("; trees %zu; smallest core per tree:", shape.size()); for (auto &kv : sc) printf(" %d:%d", kv.first, kv.second); printf("\n"); fflush(stdout);
    }
}
map<u64, u64> *prevcid;
