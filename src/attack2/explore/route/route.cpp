// Jumps along the whole route.  cost(p) = least total number of bracket jumps in any way of building the tree
// placement p from a single edge by leaf insertions (Lemma LR, any time) and single-bracket jumps (through tree
// placements of any shape, at any size).  cost 0 = buildable by insertions alone.
// For each n: placements by cost, and for each tree shape the least cost over its placements.
// usage: ./route NMAX        memory: (NMAX-1)! bytes for the last level.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned char u8;
int n, m; u64 W[20];
static inline void decode(u64 x, int *a) { for (int d = 1; d <= m; d++) { int r = m - d + 1; a[d] = x % r; x /= r; } }
int uf[20]; int fnd(int x) { while (uf[x] != x) x = uf[x] = uf[uf[x]]; return x; }
static inline bool istree(const int *a) { for (int i = 0; i <= m; i++) uf[i] = i; for (int d = 1; d <= m; d++) { int x = fnd(a[d]), y = fnd(a[d] + d); if (x == y) return false; uf[x] = y; } return true; }
string enc(int v, int p, vector<int> *adj) { vector<string> c; for (int w : adj[v]) if (w != p) c.push_back(enc(w, v, adj)); sort(c.begin(), c.end()); string s = "("; for (auto &t : c) s += t; return s + ")"; }
string canon(const int *a) {
    vector<int> adj[20]; int deg[20] = {0};
    for (int d = 1; d <= m; d++) { adj[a[d]].push_back(a[d] + d); adj[a[d] + d].push_back(a[d]); }
    vector<int> layer; int left = n; bool gone[20] = {0};
    for (int i = 0; i < n; i++) { deg[i] = adj[i].size(); if (deg[i] <= 1) layer.push_back(i); }
    while (left > 2) { vector<int> nx; left -= layer.size(); for (int v : layer) { gone[v] = 1; for (int w : adj[v]) if (!gone[w] && --deg[w] == 1) nx.push_back(w); } layer = nx; }
    string best; for (int c : layer) { string s = enc(c, -1, adj); if (best.empty() || s < best) best = s; } return best;
}
int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]); vector<u8> prev, cur; u64 Wp[20] = {0};
    for (n = 2; n <= NMAX; n++) {
        m = n - 1; W[1] = 1; for (int d = 1; d < m; d++) W[d + 1] = W[d] * (m - d + 1); u64 tot = W[m] * 1;   // radix of d=m is 1
        cur.assign(tot, 255); u64 ntree = 0; int a[20];
        for (u64 x = 0; x < tot; x++) {
            decode(x, a); if (!istree(a)) continue; ntree++; u8 best = 254;
            if (n == 2) best = 0;
            else {
                int deg[20] = {0}, len[20]; for (int d = 1; d <= m; d++) { deg[a[d]]++; deg[a[d] + d]++; }
                for (int d = 1; d <= m; d++) for (int e = 0; e < 2; e++) {
                    int v = e ? a[d] + d : a[d]; if (deg[v] != 1) continue; bool ok = true;
                    for (int f = 1; f <= m && ok; f++) if (f != d) ok = ((a[f] < v && v < a[f] + f) == (f > d));
                    if (!ok) continue; u64 y = 0;
                    for (int f = 1; f <= m; f++) if (f != d) { int lo = a[f] - (a[f] > v), hi = a[f] + f - (a[f] + f > v); y += (u64)lo * Wp[hi - lo]; }
                    if (prev[y] < best) best = prev[y];
                }
            }
            cur[x] = best;
        }
        for (int c = 0; c < 200; c++) {            // relax by jumps, one cost level at a time
            u64 changed = 0, have = 0;
            for (u64 x = 0; x < tot; x++) if (cur[x] == c) { have++; decode(x, a);
                for (int d = 1; d < m; d++) for (int q = 0; q <= m - d; q++) if (q != a[d]) { u64 y = x + (u64)(q - a[d]) * W[d] - 0; if (q < a[d]) y = x - (u64)(a[d] - q) * W[d]; if (cur[y] != 255 && cur[y] > c + 1) { cur[y] = c + 1; changed++; } } }
            bool more = false; if (!changed) { for (u64 x = 0; x < tot && !more; x++) if (cur[x] > c && cur[x] < 254) more = true; if (!more) break; }
        }
        map<int, u64> byc; unordered_map<string, int> shape;
        for (u64 x = 0; x < tot; x++) if (cur[x] != 255) { byc[cur[x]]++; decode(x, a); string s = canon(a); auto it = shape.find(s); if (it == shape.end()) shape[s] = cur[x]; else if (cur[x] < it->second) it->second = cur[x]; }
        map<int, int> sc; for (auto &kv : shape) sc[kv.second]++;
        printf("n=%d: placements %llu; by total jumps:", n, ntree); for (auto &kv : byc) printf(" %d:%llu", kv.first, kv.second);
        printf("; trees %zu; least total jumps per tree:", shape.size()); for (auto &kv : sc) printf(" %d:%d", kv.first, kv.second); printf("\n"); fflush(stdout);
        prev.swap(cur); memcpy(Wp, W, sizeof W);
    }
}
